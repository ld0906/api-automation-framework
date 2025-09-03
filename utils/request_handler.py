import requests

class RequestHandler:
    def __init__(self):
        self.session = requests.Session()  # 使用 session 保持会话

    def send_request(self, method, url, **kwargs):
        """
        发送 HTTP 请求
        :param method: GET, POST, PUT, DELETE 等
        :param url: 完整 URL
        :param kwargs: 其他参数，如 json, data, headers, params
        :return: 响应对象
        """
        try:
            response = self.session.request(method, url, **kwargs)
            return response
        except Exception as e:
            print(f"请求失败: {e}")
            return None
