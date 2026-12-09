"""WeChat Local API — 极简 Python HTTP/SSE 调用示例。"""

import json
import uuid
import requests

BASE_URL = "http://127.0.0.1:18080"
TOKEN = "YOUR_SDK_TOKEN"  # 若未开启鉴权可留空

HEADERS = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {TOKEN}",
}


def send_text(target_id: str, text: str) -> dict:
    """发送文本消息（带 Idempotency-Key 幂等保护）。"""
    headers = {**HEADERS, "Idempotency-Key": str(uuid.uuid4())}
    resp = requests.post(
        f"{BASE_URL}/wecom/sendText",
        headers=headers,
        json={"to": target_id, "content": text},
        timeout=10,
    )
    resp.raise_for_status()
    return resp.json()


def listen_events() -> None:
    """订阅 SSE 实时消息流，可用于对接 Dify / Coze 知识库。"""
    with requests.get(f"{BASE_URL}/api/events/stream", stream=True, timeout=60) as resp:
        resp.raise_for_status()
        for line in resp.iter_lines(decode_unicode=True):
            if line and line.startswith("data:"):
                event = json.loads(line[5:].strip())
                print("收到微信事件:", event)


if __name__ == "__main__":
    print("服务健康检查:", requests.get(f"{BASE_URL}/health", timeout=5).json())
    # 示例：send_text("filehelper", "测试消息：本地网关连接成功！")
