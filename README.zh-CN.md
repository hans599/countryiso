🔘 [English](README.md) | 🔘 [中文](README.zh-CN.md)

# 项目背景
在日常工作中，我们经常需要将从数据库导出的数据转换为业务团队可阅读的业务数据。
后台数据通常只包含国家编码，而业务人员更希望直接看到国家名称。

# 简介
一个基于 ISO 3166 标准、内置中文国家名称的 Python 国家代码查询库，支持增删改查操作。

## 功能特性
- 遵循 ISO 3166-1 标准国家代码
- 内置中文国家名称
- 完整的增删改查（CRUD）支持
- 支持通过二位码、三位码、数字代码、中文名称查询
- 轻量级，无任何第三方依赖

## 安装
```bash
pip install countryiso
```

## 使用方法
### 查询
```py
import countryiso

# 查询国家
country = countryiso.countries.get(alpha2="CN")
print(country.chinese_name)    # 中国
print(country.alpha3)          # CHN
print(country.numeric)         # 156
print(country.name)            # China
print(country.official_name)   # People's Republic of China
print(country.flag)            # 🇨🇳
```

### 增删改查示例
```py
from countryiso import Country

# 新增
new_country = Country(
    alpha_2="XX",
    alpha_3="XXX",
    name="Test Country",
    chinese_name="测试国家",
    numeric="999",
    flag="🇽🇽"
)
countryiso.countries.add(new_country)

# 修改
updated = countryiso.countries.update(new_country, chinese_name="测试国")

# 删除
countryiso.countries.remove(updated)
```


## 致谢

- 感谢 [pycountry](https://pypi.org/project/pycountry/) 提供的代码构建思路。
- 感谢 [iso-codes](https://salsa.debian.org/iso-codes-team/iso-codes) 项目对各种国家代码数据的持续贡献与维护，本项目的基础数据源自于此。