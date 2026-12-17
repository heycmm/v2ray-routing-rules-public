#!/usr/bin/env python3
import argparse
import json
import re
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent
TAG = 'antigravity-routing-rules'
RULE_TYPES = {'DOMAIN': 'full:', 'DOMAIN-SUFFIX': 'domain:'}
HOST = re.compile(r'(?=.{1,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z][a-z0-9-]{1,62}')
DomainRule = tuple[str, str]


def parse_rules(source: str) -> list[DomainRule]:
    rules: dict[str, str] = {}
    for number, line in enumerate(source.splitlines(), 1):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        kind, separator, host = line.partition(',')
        if not separator or kind not in RULE_TYPES or not HOST.fullmatch(host):
            raise ValueError(f'Invalid domain rule on line {number}')
        if host in rules:
            raise ValueError(f'Duplicate host {host} on line {number}')
        rules[host] = kind
    if not rules or len(rules) > 100:
        raise ValueError('Expected 1 to 100 domain rules')
    return [(kind, host) for host, kind in rules.items()]


def v2ray_rule(rules: list[DomainRule], target: str) -> dict[str, Any]:
    return {'type': 'field', 'ruleTag': TAG, 'domain': [RULE_TYPES[kind] + host for kind, host in rules],
            'outboundTag': target}


def update_v2ray(config: dict[str, Any], rule: dict[str, Any]) -> dict[str, Any]:
    if rule['outboundTag'] not in {item.get('tag') for item in config.get('outbounds', [])}:
        raise ValueError('Target must be a configured outbound tag')
    routing = config.get('routing', {})
    existing = [item for item in routing.get('rules', []) if item.get('ruleTag') != TAG]
    return {**config, 'routing': {**routing, 'rules': [rule, *existing]}}


def main() -> None:
    parser = argparse.ArgumentParser(description='Render Antigravity routing rules')
    parser.add_argument('format', choices=['mihomo', 'v2ray'])
    parser.add_argument('--target', required=True, help='Existing group or outbound tag')
    parser.add_argument('--config', type=Path, help='Existing Xray or V2Ray JSON config to merge')
    parser.add_argument('--enterprise', action='store_true')
    args = parser.parse_args()
    if not args.target.strip() or any(char in args.target for char in ',\r\n'):
        parser.error('Invalid target')
    if args.config and args.format != 'v2ray':
        parser.error('--config requires v2ray format')
    try:
        source = (ROOT / 'core.list').read_text(encoding='utf-8')
        if args.enterprise:
            source += '\n' + (ROOT / 'enterprise.list').read_text(encoding='utf-8')
        rules = parse_rules(source)
        if args.format == 'mihomo':
            for kind, host in rules:
                print(f'{kind},{host},{args.target}')
            return
        rule = v2ray_rule(rules, args.target)
        result = {'routing': {'rules': [rule]}}
        if args.config:
            result = update_v2ray(json.loads(args.config.read_text(encoding='utf-8')), rule)
        print(json.dumps(result, indent=2, ensure_ascii=False))
    except (ValueError, OSError) as error:
        parser.exit(1, f'{error}\n')


if __name__ == '__main__':
    main()
