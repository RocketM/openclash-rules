# 使用

> 来源规则：[ACL4SSR_Online_Full](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/config/ACL4SSR_Online_Full.ini)

> 转换程序：[subconverter](https://github.com/tindy2013/subconverter/blob/master/README-cn.md)

### 订阅链接

完整版

    https://api.dler.io/sub?target=clash&new_name=true&insert=true&emoji=true&udp=true&scv=true&clash.doh=true&config=https%3A%2F%2Fraw.githubusercontent.com%2FRocketM%2Fopenclash-rules%2Fmain%2FFull.ini&url=

简洁版

    https://api.dler.io/sub?target=clash&new_name=true&insert=true&emoji=true&config=https%3A%2F%2Fraw.githubusercontent.com%2FRocketM%2Fopenclash-rules%2Fmain%2FFull.ini&url=
    
url后跟你的订阅链接，需要使用encodeURIComponent进行编码

### 自定义分流规则

直连、节点选择、AI 平台和地区分组的自定义规则统一在 [custom-rules.yaml](custom-rules.yaml) 中维护。在已有的 `rules:` 下逐行追加，例如

```yaml
  - DOMAIN,login.example.com,🇺🇲 美国节点
  - DOMAIN-SUFFIX,example.com,💬 Ai平台
  - DOMAIN-SUFFIX,example.org,🚀 节点选择
  - PROCESS-NAME,example.exe,🎯 全球直连
```

- 支持 `DOMAIN`（精确域名）、`DOMAIN-SUFFIX`（含子域名）、`DOMAIN-KEYWORD`（关键词）和 `PROCESS-NAME`（本机进程名）。旁路由无法识别其他设备上的进程名。
- 分组名须与两份模板中的名称完全一致，包括旗帜和空格。`🎯 全球直连` 跟随该组的当前选择，`DIRECT` 固定直连，`REJECT` 拒绝连接。
- 两份模板都先匹配自定义规则，再匹配外部规则集。按文件顺序首次命中即生效，具体的例外放在通用规则前。清空时写 `rules: []`。
- 提交到 `main` 后，[GitHub Actions](https://github.com/RocketM/openclash-rules/actions/workflows/sync-rules.yml) 会校验并同步 `Full.ini` 和 `Full_Proxy.ini`。等待任务成功后，用原链接重新转换并更新订阅即可。直接修改两份模板的自动生成区会被覆盖。
- 本地生成需要 Python 3.10+ 和 PyYAML。安装 `python -m pip install PyYAML==6.0.3` 后运行 `python scripts/sync_rules.py`。

# 改动说明
1. 各个地区分组内改为手动选择节点的方式（原先为自动选择）
2. Bilibili支持使用`🚀 手动切换`节点
3. 自定义规则由 `custom-rules.yaml` 同步到两份订阅模板

# 常见的订阅失败原因

1. 2025年12月起，多数机场的订阅链接都改为了阅后即焚，并且屏蔽了公共的订阅转换服务（api.dler.io等），解决方法为在本地或者服务器上自己搭建subconverter服务进行转换
2. 网络被墙，无法正常访问raw.githubusercontent.com等链接，可以将订阅链接中`&config=https%3A%2F%2Fraw.githubusercontent.com%2FRocketM%2Fopenclash-rules%2Fmain%2FFull.ini`替换为`&config=https%3A%2F%2Fraw.githubusercontent.com%2FRocketM%2Fopenclash-rules%2Fmain%2FFull_Proxy.ini`

