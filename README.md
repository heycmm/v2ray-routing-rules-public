# V2Ray / Mihomo 分流规则

## 相关仓库索引

| 仓库 | 用途 |
| --- | --- |
| [baseport](https://github.com/heycmm/baseport) | 后端、管理 API、V2Proxy 控制面与发布流水线 |
| [baseport-admin](https://github.com/heycmm/baseport-admin) | 管理端前端（构建后嵌入后端镜像） |
| [baseport-node-agent](https://github.com/heycmm/baseport-node-agent) | 新版节点 Agent（当前 v0.1 只读 shadow） |
| [v2ray-routing-rules](https://github.com/heycmm/v2ray-routing-rules) | Halo/V2Proxy 私有规则维护库 |
| [v2ray-routing-rules-public](https://github.com/heycmm/v2ray-routing-rules-public) | 社区公开规则源 |


- [`rules.md`](rules.md)（[纯文本](https://raw.githubusercontent.com/heycmm/v2ray-routing-rules-public/main/rules.md)）：社区维护的 Mihomo / OpenClash 规则，包括 GitHub、Copilot、Actions、Packages 和 Google 远程服务，含可选 PlayStation 前置组。
- [`core.list`](core.list) 和 [`enterprise.list`](enterprise.list)：独立的 Google Antigravity、Chrome 远程桌面及 WebRTC 域名规则，支持 Mihomo、V2Ray 和 Xray。
- [`SOURCES.md`](SOURCES.md)：来源和上游数据入口。不提供代理节点、凭据和完整订阅。

## Mihomo / OpenClash

需要 Python 3.10 或更新版本。

```sh
git clone https://github.com/heycmm/v2ray-routing-rules-public.git
cd v2ray-routing-rules-public
python3 export_mihomo.py > rules.generated.yaml
# 自己的配置已有 PlayStation 策略组时可用：
python3 export_mihomo.py --playstation > rules-ps.generated.yaml
```

把片段的 `rules:` 合到候选配置，保留已有的 `proxies`、`proxy-groups` 和 DNS。它不是 `rule-providers` 文件，也不能直接导入 V2Ray/Xray。导出会略过停用行，并去掉基础规则的稳定 ID 和排序注释。规则从上往下取首个匹配，末尾的 `MATCH` 是兜底。

| 用途 | 配置中需要同名或映射的策略组 |
| --- | --- |
| 直连与拦截 | `🎯 全球直连`、`🛑 全球拦截` |
| 默认代理与兜底 | `🔰 节点选择`、`🐟 漏网之鱼` |
| 媒体、平台与应用 | `🌍 国外媒体`、`🌏 国内媒体`、`🎥 NETFLIX`、`📲 电报信息`、`📲 Steam`、`Ⓜ️ 微软服务`、`🍎 苹果服务` |
| PlayStation 可选 | `PlayStation`（下载域使用内置 `DIRECT`） |

`GEOIP,CN` 需要可用的 GeoIP 数据。可按需从 [Loyalsoldier 发布页](https://github.com/Loyalsoldier/v2ray-rules-dat/releases) 独立获取 GeoIP/GeoSite；本仓库不打包这些文件。切换前运行 `mihomo -t -f candidate.yaml` 检查合并后的完整配置，并用新连接核对命中规则。

## Google Antigravity 与远程桌面

普通客户端用 `core.list`。企业区域与 mTLS 端点通过 `--enterprise` 加入。把示例中的 `PROXY` 或 `proxy` 换成已有策略组名或出站标签。脚本只读取原配置。

```sh
python3 rules.py mihomo --target PROXY
python3 rules.py v2ray --target proxy
python3 rules.py v2ray --target proxy --enterprise --config config.json > candidate.json
xray run -test -c candidate.json
# 使用 V2Fly 时：v2ray test -c candidate.json
```

域名规则只对内核能识别出主机名的连接生效。WebRTC 可能直接连接对端 IP，实际通话或桌面连接还取决于客户端是否接管 UDP 和网络是否允许转发。

## 一起维护

直接修改 [`rules.md`](rules.md)，按[贡献说明](CONTRIBUTING.md)验证后[提 PR](https://github.com/heycmm/v2ray-routing-rules-public/compare)。基础规则末尾的 `# halo:ID:排序值` 为同步工具所用；修改时保留原 ID，停用用 `# -`，不要删行。排序值相同按 ID 升序。PlayStation 区块不使用该注释。不要将个人环境配置、内部规则或凭据提交到公开仓库。

项目自有规则和代码由 heycmm 以 [MIT](LICENSE) 发布。第三方数据及来源适用各自许可。
