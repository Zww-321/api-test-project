import requests
import pytest
import allure
from jsonschema import validate

# ---------- 1. 配置测试地址 ----------
BASE_URL = "https://jsonplaceholder.typicode.com"

# ---------- 2. 定义数据格式模板（Schema）----------
POST_SCHEMA = {
    "type": "object",
    "properties": {
        "userId": {"type": "integer"},
        "id": {"type": "integer"},
        "title": {"type": "string"},
        "body": {"type": "string"}
    },
    "required": ["userId", "id", "title", "body"]
}

# ---------- 3. 编写带 Allure 报告的测试用例 ----------

@allure.feature("帖子管理模块")          # 大模块分类
@allure.story("查询帖子功能")            # 子功能分类
class TestGetPosts:

    @allure.title("测试获取单个帖子接口-正向验证")  # 用例标题（显示在报告上）
    @allure.severity(allure.severity_level.CRITICAL)  # 严重等级
    def test_get_single_post(self):
        """测试 GET /posts/1 接口"""
        with allure.step("步骤1: 发送 GET 请求获取 ID=1 的帖子"):
            response = requests.get(f"{BASE_URL}/posts/1")

        with allure.step("步骤2: 验证响应状态码为 200"):
            assert response.status_code == 200, f"期望200，实际{response.status_code}"

        with allure.step("步骤3: 验证返回数据的格式（Schema校验）"):
            data = response.json()
            validate(instance=data, schema=POST_SCHEMA)

        with allure.step("步骤4: 验证关键字段值（ID=1）"):
            assert data["id"] == 1, f"期望id=1，实际{data['id']}"

    @allure.title("测试获取所有帖子接口")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_all_posts(self):
        """测试 GET /posts 接口"""
        with allure.step("步骤1: 发送 GET 请求获取所有帖子"):
            response = requests.get(f"{BASE_URL}/posts")

        with allure.step("步骤2: 验证状态码为 200"):
            assert response.status_code == 200

        with allure.step("步骤3: 验证返回数据为列表且不为空"):
            data = response.json()
            assert isinstance(data, list), "返回数据不是列表"
            assert len(data) > 0, "返回列表为空"


@allure.feature("帖子管理模块")
@allure.story("数据驱动与边界值测试")
class TestDataDriven:

    @allure.title("测试不同的帖子ID参数 - 边界值测试")
    @allure.severity(allure.severity_level.MINOR)
    @pytest.mark.parametrize("post_id", [1, 2, 3, 99, 999])  # 包含了存在的和不存在的ID
    def test_get_post_by_id(self, post_id):
        with allure.step(f"发送 GET 请求获取 ID={post_id} 的帖子"):
            response = requests.get(f"{BASE_URL}/posts/{post_id}")

        with allure.step("验证状态码正确（存在返回200，不存在返回404）"):
            # 根据ID是否在1-100范围内，判断期望的状态码
            if 1 <= post_id <= 100:
                expected_status = 200
            else:
                expected_status = 404
            assert response.status_code == expected_status, \
                f"期望 {expected_status}，实际 {response.status_code}"

        with allure.step("验证返回数据（存在返回对象，不存在返回空对象）"):
            data = response.json()
            if response.status_code == 200:
                # 如果返回200，校验数据格式
                validate(instance=data, schema=POST_SCHEMA)
            else:
                # 如果返回404，期望返回空对象
                assert data == {}, f"期望空对象，实际 {data}"