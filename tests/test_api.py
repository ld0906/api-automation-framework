import pytest
import os
from utils.yaml_loader import load_yaml
from utils.request_handler import RequestHandler
import yaml

# 读取配置
config = load_yaml("config/config.yaml")
BASE_URL = config["base_url"]

# 实例化请求处理器
request_handler = RequestHandler()

def get_test_cases(file_name):
    """
    从 YAML 文件加载测试用例
    """
    file_path = os.path.join("data", file_name)
    return load_yaml(file_path)

@pytest.mark.parametrize("case", get_test_cases("login.yaml"))
def test_api(case):
    """
    通用测试方法，适用于所有接口
    """
    # 构造完整 URL
    url = BASE_URL + case["url"]
    
    # 提取请求参数
    method = case["method"]
    headers = case.get("headers", {})
    json_data = case.get("json")
    params = case.get("params")
    
    # 发送请求
    response = request_handler.send_request(
        method=method,
        url=url,
        headers=headers,
        json=json_data,
        params=params,
        timeout=config["timeout"]
    )
    
    # 断言状态码
    assert response.status_code == case["expected"]["status_code"], \
        f"状态码错误，期望 {case['expected']['status_code']}，实际 {response.status_code}"
    
    # 断言响应体（JSON）
    if "body" in case["expected"]:
        resp_json = response.json()
        expected_body = case["expected"]["body"]
        
        for key, value in expected_body.items():
            assert resp_json.get(key) == value, \
                f"响应体断言失败: key={key}, 期望={value}, 实际={resp_json.get(key)}"
