# 分流回归样例

用 151 个域名和 IP 检查应用归组与负例，另查 14 个 Telegram 网段的 28 个边界地址、国家匹配与默认兜底。结果均符合本版预期。6 组模拟节点分别覆盖混合节点、单节点、仅运营商标签、单一地区、连写地区码和多语言名称。完整版和精简版均完成策略组引用和循环检查。

本地采用 Subconverter 的 `rulesetToClashStr` 及 `transformRuleToCommon` 两段源码展开规则。用本地文件替代网络取数，使用 PCRE2 测试节点正则，并将生成的 YAML 与本地 INI 独立展开结果逐条比对。未运行完整订阅服务，未连接真实节点，未做五端实机测试。

表格模拟规则自上而下首次命中的结果。旧版按取到的有效域名和 CIDR 顺序计算，忽略进程、ASN、DNS 副作用及上游自带动作的解析差别。新旧两版均假定测试中的未识别目标没有可用的中国地区判断，因此表中的漏网之鱼在真实网络中也可能命中国内流量。前后是策略组标签，实际访问出口还取决于该组当前选择。

| 测试目标 | 原规则推演 | 兼容版预期 | 兼容版命中条件 |
| --- | --- | --- | --- |
| `router.asus.com` | 🎯 国内流量 | DIRECT | `DOMAIN,router.asus.com` |
| `www.asusrouter.com` | 🎯 国内流量 | DIRECT | `DOMAIN-SUFFIX,asusrouter.com` |
| `printer.lan` | 🐟 漏网之鱼 | DIRECT | `DOMAIN-SUFFIX,lan` |
| `nas.local` | 🐟 漏网之鱼 | DIRECT | `DOMAIN-SUFFIX,local` |
| `localhost` | 🐟 漏网之鱼 | DIRECT | `DOMAIN-SUFFIX,localhost` |
| `10.1.1.1` | 🎯 国内流量 | DIRECT | `IP-CIDR,10.0.0.0/8` |
| `192.168.50.1` | 🎯 国内流量 | DIRECT | `IP-CIDR,192.168.0.0/16` |
| `172.20.0.1` | 🎯 国内流量 | DIRECT | `IP-CIDR,172.16.0.0/12` |
| `100.75.0.1` | 🎯 国内流量 | DIRECT | `IP-CIDR,100.64.0.0/10` |
| `::1` | 🎯 国内流量 | DIRECT | `IP-CIDR6,::1/128` |
| `fe80::9` | 🎯 国内流量 | DIRECT | `IP-CIDR6,fe80::/10` |
| `fd00::5` | 🎯 国内流量 | DIRECT | `IP-CIDR6,fc00::/7` |
| `dm.wo.com.cn` | 🛑 隐私拦截 | 🛑 隐私拦截 | `DOMAIN,dm.wo.com.cn` |
| `zzhc.vnet.cn` | 🛑 隐私拦截 | 🛑 隐私拦截 | `DOMAIN,zzhc.vnet.cn` |
| `typdm.tydevice.com` | 🛑 隐私拦截 | 🛑 隐私拦截 | `DOMAIN,typdm.tydevice.com` |
| `a.fxltsbl.com` | 🛑 隐私拦截 | 🛑 隐私拦截 | `DOMAIN-SUFFIX,fxltsbl.com` |
| `noak.me` | 🎯 国内流量 | 🎯 国内流量 | `DOMAIN-SUFFIX,noak.me` |
| `www2.deepl.com` | 🎯 国内流量 | 🎯 国内流量 | `DOMAIN,www2.deepl.com` |
| `sub.todesk.com` | 🎯 国内流量 | 🎯 国内流量 | `DOMAIN-SUFFIX,todesk.com` |
| `embyvip.org` | 🎯 国内流量 | 🎯 国内流量 | `DOMAIN-SUFFIX,embyvip.org` |
| `p.once.im` | 🎯 国内流量 | 🎯 国内流量 | `DOMAIN-SUFFIX,p.once.im` |
| `g.once.im` | 🎯 国内流量 | 🎯 国内流量 | `DOMAIN-SUFFIX,g.once.im` |
| `cdnlz22.com` | 🎯 国内流量 | 🎯 国内流量 | `DOMAIN-SUFFIX,cdnlz22.com` |
| `dl.steam.clngaa.com` | 🎯 国内流量 | 🎯 国内流量 | `DOMAIN,dl.steam.clngaa.com` |
| `cdn.steamcontent.com` | 🎯 国内流量 | 🎯 国内流量 | `DOMAIN-SUFFIX,steamcontent.com` |
| `www.baidu.com` | 🛸 IP归属地伪装 | 🎯 国内流量 | `DOMAIN-SUFFIX,baidu.com` |
| `foo.cn` | 🎯 国内流量 | 🎯 国内流量 | `DOMAIN-SUFFIX,cn` |
| `snssdk.com` | 🛸 IP归属地伪装 | 🎯 国内流量 | `DOMAIN-SUFFIX,snssdk.com` |
| `qq.com` | 🎯 国内流量 | 🎯 国内流量 | `DOMAIN-SUFFIX,qq.com` |
| `34.92.109.8` | 🎯 国内流量 | 🎯 国内流量 | `IP-CIDR,34.92.109.8/32` |
| `bangumi.moe` | 🚀 国外流量 | 🚀 国外流量 | `DOMAIN-SUFFIX,bangumi.moe` |
| `gw.sky-ip.net` | 🚀 国外流量 | 🚀 国外流量 | `DOMAIN-SUFFIX,gw.sky-ip.net` |
| `207.148.64.114` | 🚀 国外流量 | 🚀 国外流量 | `IP-CIDR,207.148.64.114/32` |
| `423down.com` | 🚀 国外流量 | 🚀 国外流量 | `DOMAIN-SUFFIX,423down.com` |
| `apple-relay.apple.com` | 🚀 国外流量 | 🚀 国外流量 | `DOMAIN-SUFFIX,apple-relay.apple.com` |
| `www.gstatic.com` | 🚀 国外流量 | 🚀 国外流量 | `DOMAIN-SUFFIX,gstatic.com` |
| `storage.googleapis.com` | 🧚 AI | 🚀 国外流量 | `DOMAIN-SUFFIX,googleapis.com` |
| `services.googleapis.cn` | 🚀 国外流量 | 🚀 国外流量 | `DOMAIN-SUFFIX,googleapis.cn` |
| `accounts.google.com` | 🚀 国外流量 | 🚀 国外流量 | `DOMAIN-SUFFIX,google.com` |
| `www.google.com` | 🚀 国外流量 | 🚀 国外流量 | `DOMAIN-SUFFIX,google.com` |
| `registry.npmjs.org` | 👨‍💻 GitHub | 🚀 国外流量 | `DOMAIN-SUFFIX,npmjs.org` |
| `www.sentry.io` | 🧚 AI | 🚀 国外流量 | `DOMAIN-SUFFIX,sentry.io` |
| `js.stripe.com` | 🧚 AI | 🚀 国外流量 | `DOMAIN-SUFFIX,stripe.com` |
| `tenant.auth0.com` | 🧚 AI | 🚀 国外流量 | `DOMAIN-SUFFIX,auth0.com` |
| `claude.ai` | 🧚 AI | 🤖 AI | `DOMAIN-SUFFIX,claude.ai` |
| `api.anthropic.com` | 🧚 AI | 🤖 AI | `DOMAIN-SUFFIX,anthropic.com` |
| `platform.claude.com` | 🧚 AI | 🤖 AI | `DOMAIN-SUFFIX,claude.com` |
| `anthropic.auth0.com` | 🧚 AI | 🤖 AI | `DOMAIN,anthropic.auth0.com` |
| `www.claudeusercontent.com` | 🧚 AI | 🤖 AI | `DOMAIN-SUFFIX,claudeusercontent.com` |
| `api.openai.com` | 🧚 AI | 🤖 AI | `DOMAIN-SUFFIX,openai.com` |
| `chatgpt.com` | 🧚 AI | 🤖 AI | `DOMAIN-SUFFIX,chatgpt.com` |
| `cdn.oaistatic.com` | 🧚 AI | 🤖 AI | `DOMAIN-SUFFIX,oaistatic.com` |
| `files.oaiusercontent.com` | 🧚 AI | 🤖 AI | `DOMAIN-SUFFIX,oaiusercontent.com` |
| `api.githubcopilot.com` | 👨‍💻 GitHub | 🤖 AI | `DOMAIN-SUFFIX,githubcopilot.com` |
| `copilot-proxy.githubusercontent.com` | 👨‍💻 GitHub | 🤖 AI | `DOMAIN,copilot-proxy.githubusercontent.com` |
| `copilot.microsoft.com` | 🧚 AI | 🤖 AI | `DOMAIN-SUFFIX,copilot.microsoft.com` |
| `gemini.google.com` | 🧚 AI | 🤖 AI | `DOMAIN-SUFFIX,gemini.google.com` |
| `generativelanguage.googleapis.com` | 🧚 AI | 🤖 AI | `DOMAIN-SUFFIX,generativelanguage.googleapis.com` |
| `notebooklm.google.com` | 🧚 AI | 🤖 AI | `DOMAIN-SUFFIX,notebooklm.google.com` |
| `api2.cursor.sh` | 🧚 AI | 🤖 AI | `DOMAIN-SUFFIX,cursor.sh` |
| `grok.com` | 🧚 AI | 🤖 AI | `DOMAIN-SUFFIX,grok.com` |
| `www.perplexity.ai` | 🧚 AI | 🤖 AI | `DOMAIN-SUFFIX,perplexity.ai` |
| `api.openai.azure.com` | 🧚 AI | 🤖 AI | `DOMAIN-SUFFIX,openai.azure.com` |
| `github.com` | 👨‍💻 GitHub | 🐙 GitHub | `DOMAIN-SUFFIX,github.com` |
| `raw.githubusercontent.com` | 👨‍💻 GitHub | 🐙 GitHub | `DOMAIN-SUFFIX,githubusercontent.com` |
| `api.github.com` | 👨‍💻 GitHub | 🐙 GitHub | `DOMAIN-SUFFIX,github.com` |
| `ghcr.io` | 👨‍💻 GitHub | 🐙 GitHub | `DOMAIN-SUFFIX,ghcr.io` |
| `objects.githubusercontent.com` | 👨‍💻 GitHub | 🐙 GitHub | `DOMAIN-SUFFIX,githubusercontent.com` |
| `onedrive.live.com` | Ⓜ️ 微软云盘 | ☁️ OneDrive | `DOMAIN-SUFFIX,onedrive.live.com` |
| `1drv.ms` | Ⓜ️ 微软云盘 | ☁️ OneDrive | `DOMAIN-SUFFIX,1drv.ms` |
| `contoso.sharepoint.com` | Ⓜ️ 微软云盘 | ☁️ OneDrive | `DOMAIN-SUFFIX,sharepoint.com` |
| `login.live.com` | Ⓜ️ 微软服务 | 🪟 微软服务 | `DOMAIN-SUFFIX,live.com` |
| `login.microsoftonline.com` | Ⓜ️ 微软服务 | 🪟 微软服务 | `DOMAIN-SUFFIX,microsoftonline.com` |
| `office.com` | Ⓜ️ 微软服务 | 🪟 微软服务 | `DOMAIN-SUFFIX,office.com` |
| `www.microsoft.com` | Ⓜ️ 微软服务 | 🪟 微软服务 | `DOMAIN-SUFFIX,microsoft.com` |
| `tv.apple.com` | 🍎 AppleTV | 📺 Apple TV | `DOMAIN-SUFFIX,tv.apple.com` |
| `hls.itunes.apple.com` | 🍎 AppleTV | 📺 Apple TV | `DOMAIN,hls.itunes.apple.com` |
| `apps.apple.com` | 🍎 苹果服务 | 🍎 苹果服务 | `DOMAIN-SUFFIX,apple.com` |
| `icloud.com` | 🍎 苹果服务 | 🍎 苹果服务 | `DOMAIN-SUFFIX,icloud.com` |
| `www.bilibili.com` | 🛸 IP归属地伪装 | 📺 Bilibili | `DOMAIN-SUFFIX,bilibili.com` |
| `api.bilibili.com` | 🛸 IP归属地伪装 | 📺 Bilibili | `DOMAIN-SUFFIX,bilibili.com` |
| `app.biliapi.net` | 🛸 IP归属地伪装 | 📺 Bilibili | `DOMAIN-SUFFIX,biliapi.net` |
| `cn-gotcha09.bilivideo.com` | 🛸 IP归属地伪装 | 📺 Bilibili | `DOMAIN-SUFFIX,bilivideo.com` |
| `i0.hdslb.com` | 🛸 IP归属地伪装 | 📺 Bilibili | `DOMAIN-SUFFIX,hdslb.com` |
| `upos-hz-mirrorakam.akamaized.net` | 🛸 IP归属地伪装 | 📺 Bilibili | `DOMAIN,upos-hz-mirrorakam.akamaized.net` |
| `www.zhihu.com` | 🛸 IP归属地伪装 | 📍 社区出口 | `DOMAIN-SUFFIX,zhihu.com` |
| `www.xiaohongshu.com` | 🛸 IP归属地伪装 | 📍 社区出口 | `DOMAIN-SUFFIX,xiaohongshu.com` |
| `weibo.com` | 🛸 IP归属地伪装 | 📍 社区出口 | `DOMAIN-SUFFIX,weibo.com` |
| `tieba.baidu.com` | 🛸 IP归属地伪装 | 📍 社区出口 | `DOMAIN,tieba.baidu.com` |
| `www.youtube.com` | 📹 YouTube | 📹 YouTube | `DOMAIN-SUFFIX,youtube.com` |
| `youtu.be` | 📹 YouTube | 📹 YouTube | `DOMAIN-SUFFIX,youtu.be` |
| `youtubei.googleapis.com` | 📹 YouTube | 📹 YouTube | `DOMAIN-SUFFIX,youtubei.googleapis.com` |
| `r1.googlevideo.com` | 📹 YouTube | 📹 YouTube | `DOMAIN-SUFFIX,googlevideo.com` |
| `i.ytimg.com` | 📹 YouTube | 📹 YouTube | `DOMAIN-SUFFIX,ytimg.com` |
| `yt3.ggpht.com` | 📹 YouTube | 📹 YouTube | `DOMAIN,yt3.ggpht.com` |
| `www.netflix.com` | 🎥 Netflix | 🎥 Netflix | `DOMAIN-SUFFIX,netflix.com` |
| `ipv4-c001.nflxvideo.net` | 🎥 Netflix | 🎥 Netflix | `DOMAIN-SUFFIX,nflxvideo.net` |
| `fast.com` | 🎥 Netflix | 🎥 Netflix | `DOMAIN-SUFFIX,fast.com` |
| `www.disneyplus.com` | 🐹 DisneyPlus | 🏰 Disney+ | `DOMAIN-SUFFIX,disneyplus.com` |
| `api.bamgrid.com` | 🐹 DisneyPlus | 🏰 Disney+ | `DOMAIN-SUFFIX,bamgrid.com` |
| `primevideo.com` | 📽️ PrimeVideo | 🎞️ Prime Video | `DOMAIN-SUFFIX,primevideo.com` |
| `atv-ps.amazon.com` | 📽️ PrimeVideo | 🎞️ Prime Video | `DOMAIN-SUFFIX,atv-ps.amazon.com` |
| `play.max.com` | 🎦 HBO | 🎦 HBO Max | `DOMAIN-SUFFIX,max.com` |
| `hbomax.com` | 🎦 HBO | 🎦 HBO Max | `DOMAIN-SUFFIX,hbomax.com` |
| `emby.vault647.com` | 🚀 国外流量 | 🎬 Emby | `DOMAIN-SUFFIX,emby.vault647.com` |
| `emby.milkcat.net` | 🎬 EMBY | 🎬 Emby | `DOMAIN-SUFFIX,emby.milkcat.net` |
| `161.97.148.156` | 🎬 EMBY | 🎬 Emby | `IP-CIDR,161.97.148.156/32` |
| `ani.gamer.com.tw` | 📺 巴哈姆特 | 🐉 巴哈姆特 | `DOMAIN-SUFFIX,gamer.com.tw` |
| `open.spotify.com` | 🎵 Spotify | 🎵 Spotify | `DOMAIN-SUFFIX,spotify.com` |
| `i.scdn.co` | 🎵 Spotify | 🎵 Spotify | `DOMAIN-SUFFIX,scdn.co` |
| `www.tiktok.com` | 🎶 TikTok | 🎶 TikTok | `DOMAIN-SUFFIX,tiktok.com` |
| `tiktokcdn.com` | 🎶 TikTok | 🎶 TikTok | `DOMAIN-SUFFIX,tiktokcdn.com` |
| `mtalk.google.com` | 📢 谷歌FCM | 📢 谷歌 FCM | `DOMAIN,mtalk.google.com` |
| `alt2-mtalk.google.com` | 📢 谷歌FCM | 📢 谷歌 FCM | `DOMAIN,alt2-mtalk.google.com` |
| `fcm.googleapis.com` | 🚀 国外流量 | 📢 谷歌 FCM | `DOMAIN,fcm.googleapis.com` |
| `64.233.177.188` | 📢 谷歌FCM | 📢 谷歌 FCM | `IP-CIDR,64.233.177.188/32` |
| `discord.com` | 🤖 Discord | 💬 Discord | `DOMAIN-SUFFIX,discord.com` |
| `cdn.discordapp.com` | 🤖 Discord | 💬 Discord | `DOMAIN-SUFFIX,discordapp.com` |
| `discord-attachments-uploads-prd.storage.googleapis.com` | 🤖 Discord | 💬 Discord | `DOMAIN-SUFFIX,discord-attachments-uploads-prd.storage.googleapis.com` |
| `t.me` | 📲 Telegram | 📲 Telegram | `DOMAIN-SUFFIX,t.me` |
| `api.telegram.org` | 📲 Telegram | 📲 Telegram | `DOMAIN-SUFFIX,telegram.org` |
| `91.108.4.1` | 📲 Telegram | 📲 Telegram | `IP-CIDR,91.108.4.0/22` |
| `91.108.59.255` | 📲 Telegram | 📲 Telegram | `IP-CIDR,91.108.56.0/22` |
| `91.105.192.8` | 🐟 漏网之鱼 | 📲 Telegram | `IP-CIDR,91.105.192.0/23` |
| `149.154.167.51` | 📲 Telegram | 📲 Telegram | `IP-CIDR,149.154.160.0/20` |
| `2001:b28:f23d::1` | 📲 Telegram | 📲 Telegram | `IP-CIDR6,2001:b28:f23d::/48` |
| `2a0a:f280::8` | 📲 Telegram | 📲 Telegram | `IP-CIDR6,2a0a:f280::/32` |
| `store.steampowered.com` | 🎮 游戏平台 | 🎮 游戏平台 | `DOMAIN-SUFFIX,steampowered.com` |
| `steamcommunity.com` | 🎮 游戏平台 | 🎮 游戏平台 | `DOMAIN-SUFFIX,steamcommunity.com` |
| `xboxlive.com` | Ⓜ️ 微软服务 | 🎮 游戏平台 | `DOMAIN-SUFFIX,xboxlive.com` |
| `login.xbox.com` | Ⓜ️ 微软服务 | 🎮 游戏平台 | `DOMAIN-SUFFIX,xbox.com` |
| `www.iqiyi.com` | 🌏 国内媒体 | 🌏 国内媒体 | `DOMAIN-SUFFIX,iqiyi.com` |
| `v.qq.com` | 🌏 国内媒体 | 🌏 国内媒体 | `DOMAIN-SUFFIX,v.qq.com` |
| `music.163.com` | 🛸 IP归属地伪装 | 🌏 国内媒体 | `DOMAIN-SUFFIX,music.163.com` |
| `www.youku.com` | 🌏 国内媒体 | 🌏 国内媒体 | `DOMAIN-SUFFIX,youku.com` |
| `www.twitch.tv` | 🌍 国外媒体 | 🌍 国外媒体 | `DOMAIN-SUFFIX,twitch.tv` |
| `www.bbc.co.uk` | 🌍 国外媒体 | 🌍 国外媒体 | `DOMAIN-SUFFIX,bbc.co.uk` |
| `www.hulu.com` | 🌍 国外媒体 | 🌍 国外媒体 | `DOMAIN-SUFFIX,hulu.com` |
| `91.108.31.10` | 📲 Telegram | 🐟 漏网之鱼 | `MATCH` |
| `91.108.100.1` | 📲 Telegram | 🐟 漏网之鱼 | `MATCH` |
| `2a0a:f281::1` | 📲 Telegram | 🐟 漏网之鱼 | `MATCH` |
| `161.97.148.157` | 🎬 EMBY | 🐟 漏网之鱼 | `MATCH` |
| `docs-github.example` | 👨‍💻 GitHub | 🐟 漏网之鱼 | `MATCH` |
| `workshop-sift.example` | 🧚 AI | 🐟 漏网之鱼 | `MATCH` |
| `notclaude.example` | 🧚 AI | 🐟 漏网之鱼 | `MATCH` |
| `private.akamaized.net` | 🛸 IP归属地伪装 | 🐟 漏网之鱼 | `MATCH` |
| `bucket.us-west-2.amazonaws.com` | 🎥 Netflix | 🐟 漏网之鱼 | `MATCH` |
| `unrelated.cloudfront.net` | 🌍 国外媒体 | 🐟 漏网之鱼 | `MATCH` |
| `billing-emby.example` | 🎬 EMBY | 🐟 漏网之鱼 | `MATCH` |
| `notopenai.example` | 🧚 AI | 🐟 漏网之鱼 | `MATCH` |
| `unknown.test` | 🐟 漏网之鱼 | 🐟 漏网之鱼 | `MATCH` |
