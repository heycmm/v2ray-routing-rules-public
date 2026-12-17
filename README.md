# V2Ray routing rules

社区分流规则和独立的 Google Antigravity 规则。仓库不提供代理服务器、登录信息或完整订阅。

## Antigravity 专项

以下轻量用法仍支持 Mihomo 和 V2Ray/Xray，只导出 Antigravity 专项规则。

- `core.list`: the ordinary client endpoints.
- `enterprise.list`: opt-in additional endpoints for enterprise installations.
- `rules.py`: export rules without modifying your existing configuration.

```sh
python3 rules.py mihomo --target PROXY
python3 rules.py v2ray --target proxy
python3 rules.py v2ray --target proxy --enterprise --config config.json > candidate.json
```

Use an existing policy group or outbound tag. Check the generated configuration with your client before applying it. Existing configuration is read only; write the result to a separate file.

## Mihomo / OpenClash

- 直接查看 [rules.md](rules.md)，也可打开 [纯文本版](https://raw.githubusercontent.com/heycmm/v2ray-routing-rules-public/main/rules.md)。
- 用 Python 3.10+ 导出片段：`python3 export_mihomo.py > rules.yaml`。加 `--playstation` 可将可选规则放在最前面。导出会略过停用的规则，并去掉供 Halo 同步使用的 ID 和排序注释。
- 将片段里的 `rules:` 合进自己的候选配置；不要覆盖 `proxies`、`proxy-groups` 或 DNS，也不要把它配置为 `rule-providers`。全量片段不能直接导入 V2Ray/Xray。
- 规则引用的策略组见下表。同名组可直接用；其他组名请先映射。两条 `GEOIP,CN` 规则需要 Mihomo 能读取 GeoIP 数据。

| 用途 | 此文件引用的目标 |
| --- | --- |
| 直连与拦截 | `🎯 全球直连`、`🛑 全球拦截` |
| 默认代理与兜底 | `🔰 节点选择`、`🐟 漏网之鱼` |
| 媒体、平台与应用 | `🌍 国外媒体`、`🌏 国内媒体`、`🎥 NETFLIX`、`📲 电报信息`、`📲 Steam`、`Ⓜ️ 微软服务`、`🍎 苹果服务` |
| PlayStation 可选 | `PlayStation`（下载域使用内置 `DIRECT`） |

切换前运行 `mihomo -t -f candidate.yaml`（这里用合并后的完整候选配置）。保留旧配置，以便对比命中结果。

欢迎 [开 PR](https://github.com/heycmm/v2ray-routing-rules-public/compare)；先读 [贡献说明](CONTRIBUTING.md)。本仓库的自有规则及代码由 heycmm 以 [MIT](LICENSE) 发布。上游数据单独获取，见 [SOURCES.md](SOURCES.md)。

## Optional base datasets

Use [Loyalsoldier v2ray-rules-dat releases](https://github.com/Loyalsoldier/v2ray-rules-dat/releases) separately for GeoIP/GeoSite. No upstream files are bundled. Keep the application-specific rules ahead of broader matching rules, and keep your existing local-network exceptions.
