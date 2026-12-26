# Sources and release scope

The domain names are routing facts from the service's publicly documented network requirements. Rules are independently formatted for this project. This package does not reproduce upstream article text or upstream code samples.

- [Google Antigravity enterprise networking](https://antigravity.google/docs/enterprise/#network-allowlists-and-mtls-endpoints): the separately selectable enterprise endpoints and client networking context.
- [Google Cloud Antigravity deployment guidance](https://docs.cloud.google.com/docs/security/compliance/deploy-antigravity-us-public-sector): client behavior and optional auto-updater host.
- [Google Antigravity extension listing](https://marketplace.visualstudio.com/items?itemName=google.google-antigravity): editor integration context.
- The signed-out [Antigravity web app](https://antigravity.google.com/) loads JavaScript from `www.gstatic.com` and references `fonts.googleapis.com` and `fonts.gstatic.com`. These are shared Google hosts. Matching exact names leaves unrelated subdomains and the `csi.gstatic.com` block unchanged.
- [Antigravity Remote Control](https://antigravity.google/docs/remote-control/) uses WebRTC for paired hosts. The desktop app (2.42.0) references `stun.l.google.com`, Google sign-in and token services, `clientaicode.googleapis.com` and the Hub and IDE update hosts. The numbered STUN hosts are Google WebRTC alternatives. A specific session may use only a subset.
- [Chrome Remote Desktop](https://support.google.com/chrome/a/answer/16364503?hl=en) has separate signaling endpoints. Its [web client](https://remotedesktop.google.com/) and sign-in flow also reference `instantmessaging-pa.clients6.google.com` and `ssl.gstatic.com`. Only the exact shared hosts are selected.

## 全量规则与外部数据

- [rules.md](rules.md) 收录由 heycmm 授权 MIT 的自有规则。分流动作、书写方式和优先级由本项目维护。规则中使用厂商公开的接口或主机名不代表本项目包含其文档或规则集。
- 补充主机名的来源包括 [OpenAI 官方网络说明](https://help.openai.com/en/articles/9247338-network-recommendations-for-chatgpt-errors-on-web-and-apps)、[Cursor 登录说明](https://cursor.com/help/troubleshooting/sign-in-domains)、[Tripo 开发文档](https://developers.tripo3d.ai/en/docs/introduction)、[Google Registry RDAP](https://pubapi.registry.google/rdap/domain/c.gle) 和 [Google Forms 分享说明](https://support.google.com/docs/answer/2839588)。
- 外部规则集单独使用：[V2Fly 的 TikTok 数据](https://github.com/v2fly/domain-list-community/blob/master/data/tiktok)（[MIT 许可](https://github.com/v2fly/domain-list-community/blob/master/LICENSE)）和 [MetaCubeX 的 Anthropic 数据](https://github.com/MetaCubeX/meta-rules-dat/blob/meta/geo/geosite/anthropic.list)（[仓库许可](https://github.com/MetaCubeX/meta-rules-dat/blob/master/LICENSE)）均未随本仓库发布。
- GeoIP / GeoSite 数据可按客户端要求另取 [Loyalsoldier 发版](https://github.com/Loyalsoldier/v2ray-rules-dat/releases) 或 [MetaCubeX 发版](https://github.com/MetaCubeX/meta-rules-dat/releases)。本仓库不包含或自动下载这些文件。

### Meta 服务

覆盖账号登录、Facebook 开发接口及媒体、Instagram、Messenger、WhatsApp、Threads、Meta AI / Muse 和 Quest / Oculus 的常用入口。域名归属参考 [V2Fly 的 Meta 分类及子分类（固定版本）](https://github.com/v2fly/domain-list-community/blob/2bf8665122405d576138a21d3c7d98858850b3ef/data/meta)，产品交叉核对参考 [Threads 官方迁移公告](https://about.fb.com/news/2025/04/new-features-threads-web-experience/)、[Graph API](https://developers.facebook.com/docs/graph-api/overview/) 和 [WhatsApp 官方短链接说明](https://faq.whatsapp.com/5913398998672934/)。不导入整个第三方域名库；共享 CDN 只匹配已识别的 Meta 主机。已有广告拦截和其他服务的 CDN 规则保持优先。

### GitHub 与 Copilot

根据 [GitHub Meta 接口](https://api.github.com/meta) 的 `domains` 字段、[Copilot 网络要求](https://docs.github.com/en/copilot/reference/copilot-allowlist-reference)和 [GitHub Status](https://www.githubstatus.com/) 核对主机名。2026-12-26 核对时，Copilot 列出 7 个 Azure Web PubSub 主机，Packages 有 4 个 Blob 主机，Actions 有 140 个结果存储主机。共享云服务只匹配列表中的完整主机名。更新时以接口当次返回为准，保留未列出的编号空档。

GitHub Packages 的两个 Docker 主机优先于 `docker` 关键词。保留 `collector.githubapp.com` 的拦截优先级，再匹配 `githubapp.com` 的其余主机。
