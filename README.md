# 使用

> 来源规则：[ACL4SSR_Online_Full](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/config/ACL4SSR_Online_Full.ini)

> 转换程序：[subconverter](https://github.com/tindy2013/subconverter/blob/master/README-cn.md)

### 订阅链接

完整版

    https://api.dler.io/sub?target=clash&new_name=true&insert=true&emoji=true&udp=true&scv=true&clash.doh=true&config=https%3A%2F%2Fraw.githubusercontent.com%2FRocketM%2Fopenclash-rules%2Fmain%2FFull.ini&url=

简洁版

    https://api.dler.io/sub?target=clash&new_name=true&insert=true&emoji=true&config=https%3A%2F%2Fraw.githubusercontent.com%2FRocketM%2Fopenclash-rules%2Fmain%2FFull.ini&url=
    
url后跟你的订阅链接，需要使用encodeURIComponent进行编码

### 按域名指定分组

编辑 [custom-rules.yaml](custom-rules.yaml)，在已有的 `rules:` 下逐行追加，例如

```yaml
  - DOMAIN-SUFFIX,muse.ai,🇺🇲 美国节点
```

- 支持 `DOMAIN`（精确域名）、`DOMAIN-SUFFIX`（含子域名）和 `DOMAIN-KEYWORD`（关键词）。分组名须与两份模板中的名称完全一致，包括旗帜和空格。也可填 `DIRECT` 或 `REJECT`。
- 规则按文件顺序匹配。更具体的域名放在前面。自定义规则排在 `direct.list` 后、`proxy.list` 和 `ai.list` 前。清空时写 `rules: []`。
- 提交到 `main` 后，[GitHub Actions](https://github.com/RocketM/openclash-rules/actions/workflows/sync-rules.yml) 会校验并同步 `Full.ini` 和 `Full_Proxy.ini`。等待任务成功后，用原链接重新转换并更新订阅即可。直接修改两份模板的自动生成区会被覆盖。
- 本地生成需要 Python 3.10+ 和 PyYAML。安装 `python -m pip install PyYAML==6.0.3` 后运行 `python scripts/sync_rules.py`。

# 改动说明
1. 各个地区分组内改为手动选择节点的方式（原先为自动选择）
2. Bilibili支持使用`🚀 手动切换`节点
3. 支持自定义直连、代理规则（分别在 `direct.list` 和 `proxy.list`中编辑）

# 常见的订阅失败原因

1. 2025年12月起，多数机场的订阅链接都改为了阅后即焚，并且屏蔽了公共的订阅转换服务（api.dler.io等），解决方法为在本地或者服务器上自己搭建subconverter服务进行转换
2. 网络被墙，无法正常访问raw.githubusercontent.com等链接，可以将订阅链接中`&config=https%3A%2F%2Fraw.githubusercontent.com%2FRocketM%2Fopenclash-rules%2Fmain%2FFull.ini`替换为`&config=https%3A%2F%2Fraw.githubusercontent.com%2FRocketM%2Fopenclash-rules%2Fmain%2FFull_Proxy.ini`

