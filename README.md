# V2Ray routing rules

A small, standalone set of Google Antigravity routing rules and a Python 3.10+ renderer for Mihomo and V2Ray/Xray.

- `core.list`: the ordinary client endpoints.
- `enterprise.list`: opt-in additional endpoints for enterprise installations.
- `rules.py`: export rules without modifying your existing configuration.

```sh
python3 rules.py mihomo --target PROXY
python3 rules.py v2ray --target proxy
python3 rules.py v2ray --target proxy --enterprise --config config.json > candidate.json
```

Use an existing policy group or outbound tag. Check the generated configuration with your client before applying it. Existing configuration is read only; write the result to a separate file.

See [SOURCES.md](SOURCES.md) for provenance. Original code and rule organization are licensed under [MIT](LICENSE). Linked upstream projects remain under their own terms.

## Optional base datasets

Use [Loyalsoldier v2ray-rules-dat releases](https://github.com/Loyalsoldier/v2ray-rules-dat/releases) separately for GeoIP/GeoSite. No upstream files are bundled. Keep the application-specific rules ahead of broader matching rules, and keep your existing local-network exceptions.
