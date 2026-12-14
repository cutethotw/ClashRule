# 来源和快照

本版对[原始配置](https://github.com/cutethotw/ClashRule/blob/d927f478d603c760f3e957f741b7def961033d8a/GeneralClashRule.ini)引用的 37 份文件进行核查。移除上游混合动作、过宽条件和不适合跨设备的类型，并按业务归属筛选、去重、增补。各列表头部保留对应的来源和改编说明。表中的第三方文件仅作维护参考，转换时不直接下载。

| 来源 | 审查版本 |
| --- | --- |
| [cutethotw/ClashRule](https://github.com/cutethotw/ClashRule) | [`d927f478d603`](https://github.com/cutethotw/ClashRule/tree/d927f478d603c760f3e957f741b7def961033d8a) |
| [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) | [`0b6897dc17e0`](https://github.com/blackmatrix7/ios_rule_script/tree/0b6897dc17e0c513d25449c935a9694818e32f0c) |
| [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR) | [`ecd741b702ad`](https://github.com/ACL4SSR/ACL4SSR/tree/ecd741b702ad91225cd83303f6854cc1a43dc696) |

另核对 [IP 归属地列表 v0.3.1](https://raw.githubusercontent.com/lwd-temp/anti-ip-attribution/main/generated/rule-provider.yaml)。文件头标为 `e11f23aa957cfe911ce0885c1e2fc31102247742`。该列表只作问题分析，社区规则独立整理。Telegram 地址按 [官方 CIDR](https://core.telegram.org/resources/cidr.txt) 整理。

- 标注 blackmatrix7/ios_rule_script 的独立列表沿用 [GPL-2.0](LICENSES/GPL-2.0.txt)。
- 标注 ACL4SSR/ACL4SSR 的独立列表沿用 [CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt)。[许可页面](https://creativecommons.org/licenses/by-sa/4.0/)。
- 原 AI 汇总表还标注了 [VPSDance/ai-proxy-rules](https://github.com/VPSDance/ai-proxy-rules)。自有规则的既有来源和许可继续适用。

## 兼容性核查

- [Magic Catling2 发布频道](https://t.me/s/merlinclashcat)和[订阅设置](https://mcreadme.gitbook.io/mc/base/subscribe)
- [Mihomo 规则文档](https://wiki.metacubex.one/config/rules/)、[v1.19.35 的 ASN 规则初始化](https://github.com/MetaCubeX/mihomo/blob/v1.19.35/rules/common/ipasn.go)和[数据库初始化](https://github.com/MetaCubeX/mihomo/blob/v1.19.35/component/geodata/init.go)
- [Stash 规则类型](https://stash.wiki/rules/rule-types)和[策略组](https://stash.wiki/proxy-protocols/proxy-groups)
- [Clash Mi](https://github.com/KaringX/clashmi)、[Clash Verge Rev](https://github.com/clash-verge-rev/clash-verge-rev)、[OpenClash](https://github.com/vernesong/OpenClash)
- [Subconverter 规则转换](https://github.com/tindy2013/subconverter/blob/master/src/generator/config/ruleconvert.cpp)、[INI 解析](https://github.com/tindy2013/subconverter/blob/master/src/config/binding.h)及[参数处理](https://github.com/tindy2013/subconverter/blob/master/src/handler/interfaces.cpp)

## 启用的列表

| 文件 | 目标组 | 条数 |
| --- | --- | ---: |
| [LAN.list](LAN.list) | DIRECT | 38 |
| [Security.list](Security.list) | 🛑 隐私拦截 | 4 |
| [Custom_Direct.list](Custom_Direct.list) | 🎯 国内流量 | 27 |
| [Custom_Proxy.list](Custom_Proxy.list) | 🚀 国外流量 | 16 |
| [SteamCN.list](SteamCN.list) | 🎯 国内流量 | 14 |
| [AI.list](AI.list) | 🤖 AI | 215 |
| [GoogleFCM.list](GoogleFCM.list) | 📢 谷歌 FCM | 49 |
| [GitHub.list](GitHub.list) | 🐙 GitHub | 26 |
| [Telegram.list](Telegram.list) | 📲 Telegram | 29 |
| [Discord.list](Discord.list) | 💬 Discord | 29 |
| [OneDrive.list](OneDrive.list) | ☁️ OneDrive | 15 |
| [Bilibili.list](Bilibili.list) | 📺 Bilibili | 38 |
| [YouTube.list](YouTube.list) | 📹 YouTube | 176 |
| [Netflix.list](Netflix.list) | 🎥 Netflix | 29 |
| [DisneyPlus.list](DisneyPlus.list) | 🏰 Disney+ | 20 |
| [PrimeVideo.list](PrimeVideo.list) | 🎞️ Prime Video | 28 |
| [HBO.list](HBO.list) | 🎦 HBO Max | 36 |
| [AppleTV.list](AppleTV.list) | 📺 Apple TV | 8 |
| [Emby.list](Emby.list) | 🎬 Emby | 46 |
| [Bahamut.list](Bahamut.list) | 🐉 巴哈姆特 | 3 |
| [Spotify.list](Spotify.list) | 🎵 Spotify | 26 |
| [TikTok.list](TikTok.list) | 🎶 TikTok | 16 |
| [Community.list](Community.list) | 📍 社区出口 | 21 |
| [Game.list](Game.list) | 🎮 游戏平台 | 543 |
| [Microsoft.list](Microsoft.list) | 🪟 微软服务 | 604 |
| [Apple.list](Apple.list) | 🍎 苹果服务 | 1,555 |
| [ChinaMedia.list](ChinaMedia.list) | 🌏 国内媒体 | 83 |
| [GlobalMedia.list](GlobalMedia.list) | 🌍 国外媒体 | 182 |
| [Google.list](Google.list) | 🚀 国外流量 | 17 |
| [ChinaServices.list](ChinaServices.list) | 🎯 国内流量 | 28 |
| [Proxy.list](Proxy.list) | 🚀 国外流量 | 6,870 |
| [ChinaDomain.list](ChinaDomain.list) | 🎯 国内流量 | 496 |

共 11,287 条列表规则，另有 17 条 INI 内联规则。
