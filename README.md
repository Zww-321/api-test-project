# 接口自动化测试学习项目

基于 **Python + Requests + Pytest + Allure** 的 RESTful API 接口自动化测试实践项目。

## 技术栈
- Python 3.7
- Requests（HTTP 请求）
- Pytest（测试框架）
- Allure（可视化测试报告）
- JSON Schema（数据格式校验）

## 测试覆盖场景
- ✅ 功能正确性验证（状态码、关键字段）
- ✅ 数据格式契约校验（Schema 验证）
- ✅ 边界值测试（存在的 ID vs 不存在的 ID）

## 如何运行
```bash
# 1. 安装依赖
pip install requests pytest jsonschema allure-pytest

# 2. 运行测试并生成报告数据
pytest test_api.py --alluredir=./reports

# 3. 生成并打开 Allure 可视化报告
allure generate ./reports -o ./allure-report --clean
allure open ./allure-report
