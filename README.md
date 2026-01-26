# 使用

> 来源规则：[ACL4SSR_Online_Full](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/config/ACL4SSR_Online_Full.ini)

> 转换程序：[subconverter](https://github.com/tindy2013/subconverter/blob/master/README-cn.md)

### 订阅链接

完整版

    https://api.dler.io/sub?target=clash&new_name=true&insert=true&emoji=true&udp=true&scv=true&clash.doh=true&config=https%3A%2F%2Fraw.githubusercontent.com%2FRocketM%2Fopenclash-rules%2Fmain%2FFull.ini&url=

简洁版

    https://api.dler.io/sub?target=clash&new_name=true&insert=true&emoji=true&config=https%3A%2F%2Fraw.githubusercontent.com%2FRocketM%2Fopenclash-rules%2Fmain%2FFull.ini&url=
    
url后跟你的订阅链接，需要使用encodeURIComponent进行编码

# 改动说明
1. 各个地区分组内改为手动选择节点的方式（原先为自动选择）
2. Bilibili支持使用`🚀 手动切换`节点
3. 支持自定义直连、代理规则（分别在 `direct.list` 和 `proxy.list`中编辑）

# 常见的订阅失败原因

1. 2025年12月起，多数机场的订阅链接都改为了阅后即焚，并且屏蔽了公共的订阅转换服务（api.dler.io等），解决方法为在本地或者服务器上自己搭建subconverter服务进行转换
2. 网络被墙，无法正常访问raw.githubusercontent.com等链接，可以将订阅链接中`&config=https%3A%2F%2Fraw.githubusercontent.com%2FRocketM%2Fopenclash-rules%2Fmain%2FFull.ini`替换为`&config=https%3A%2F%2Fraw.githubusercontent.com%2FRocketM%2Fopenclash-rules%2Fmain%2FFull_Proxy.ini`

