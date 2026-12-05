# Tigshop 接口自动化测试

## 技术栈

- Python
- requests
- pytest
- pytest-html

## 安装依赖

```powershell
python -m pip install requests pytest pytest-html
```

## 环境变量

PowerShell：

```powershell
$env:TIGSHOP_BASE_URL = "https://java-b2c-pro.tigshop.cn"
$env:TIGSHOP_USERNAME = "123123"
$env:TIGSHOP_PASSWORD = "123123"
```

不要将真实账号、密码或 Token 提交到代码仓库。

## 运行全部测试

```powershell
python -m pytest -v
```

## 运行冒烟测试

```powershell
python -m pytest -m smoke -v
```

## 运行安全测试

```powershell
python -m pytest -m security -v
```

## 生成测试报告

```powershell
New-Item -ItemType Directory -Force -Path reports
python -m pytest --html=reports/tigshop-report.html --self-contained-html
```

报告位置：

```text
reports/tigshop-report.html
```

## 已覆盖内容

- 正确账号登录
- 错误密码登录
- 商品关键词查询
- 商品查询无结果
- 未登录购物车鉴权
- 登录后购物车查询
- 加购、查询、删除购物车完整链路

## 已知环境问题

订单结算和提交订单暂时不可用，测试环境报错：

```text
Table 'tigshop-java-b2c.shop_sf_delivery_config' doesn't exist
```

订单测试暂时标记为 `skip`，待测试环境修复后再补充。