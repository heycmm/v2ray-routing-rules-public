# 贡献规则

1. Fork 后直接编辑 [rules.md](rules.md) 的对应规则块。需要局部例外时，把它放在会覆盖它的宽泛规则前面；保留无关规则的次序，最后一行保留唯一的 `MATCH`。
2. PR 里写明修改目的、官方来源或可重复的观测，以及至少一条变更后的首条命中示例。不要提交私有域名、内部子网、代理节点、凭据或账号信息。厂商技术事实可引用链接；未经许可的第三方名单只给出处。
3. 运行 `python3 export_mihomo.py > rules.yaml`。如改 PlayStation，同时运行 `python3 export_mihomo.py --playstation > rules-ps.yaml`。把片段放进测试配置，用 `mihomo -t -f candidate.yaml` 检查，并验证一个应命中、一个不应命中的例子。
4. 提交时请确认你有权按本仓库的 [MIT 许可](LICENSE) 发布新规则。
