<div align="center">

# WeChat Local API — 微信轻量级本地 HTTP/SSE 网关与三态工作台

**纯原生极简桌面工作台 · 三态灵动条 & 2×2 窗口平铺 · 开箱即用 REST API / SSE · AI 客服快速接入**

![Version](https://img.shields.io/badge/WeChat-4.2.1.11-07C160?style=flat-square)
![Memory](https://img.shields.io/badge/Memory-~60MB-success?style=flat-square)
![API](https://img.shields.io/badge/API-HTTP%20%2F%20SSE%20%2F%20Webhook-blueviolet?style=flat-square)
![UI](https://img.shields.io/badge/UI-Dynamic%20Pill%20%26%202x2%20Tiling-teal?style=flat-square)
![Deploy](https://img.shields.io/badge/Deploy-Windows%20%7C%20Docker-informational?style=flat-square)

[核心亮点](#-核心亮点) · [三态工作台](#-独创三态工作台与窗口调度) · [能力与接口清单](#-全量能力与接口清单57-项能力--18-项实时事件) · [快速接入示例](#-快速接入示例) · [获取体验](#-获取体验与商务合作)

</div>

---

## ✨ 为什么选择 WeChat Local API？

在搭建个人微信 AI 助理（Dify / Coze / FastGPT）、自动化消息通知或客服协同工作流时，开发者常常被**桌面端臃肿卡顿、多窗口杂乱难管理、接口返回全是难懂的原始 ID** 所困扰。

**WeChat Local API** 将纯原生桌面工作台与标准局域网 HTTP / SSE 接口合二为一：常驻内存仅约 **60 MB**，双击启动即可为任意编程语言或 AI 编排平台提供稳定、可读的本地消息与社群接口。

```mermaid
flowchart LR
    A["AI 助理 / 自动化脚本<br/>(Dify · Coze · Python · Node · Go)"] <-->|"标准 HTTP REST / SSE / Webhook"| B["WeChat Local API<br/>(本地协同网关 :18080)"]
    B <-->|"标准化安全通道"| C["微信桌面端 4.2.1.11<br/>(私聊 · 群聊 · 通讯录 · 素材)"]
```

---

## 🎨 独创三态工作台与窗口调度

除了标准的完整控制台外，桌面端还提供专为多任务办公设计的两种极简形态：
- **极简灵动条（`360×54`）**：悬浮胶囊置顶展示在线实例数、当前主账号与最新消息摘要，不遮挡工作区，支持一键展开。
- **紧凑控制台（`380×280`）**：支持单号「唤起 / 最小化」、`filehelper` 快捷发送，以及 **「全部缩小」** 与 **「2×2 网格平铺窗口」**，多号同屏协作井然有序。
- **双色护眼主题**：内置微信翡翠深色 + 微信清新浅色一键切换。

---

## 🚀 核心亮点

- **🔌 单端即服务端（HTTP + SSE）**：启动即拉起 `0.0.0.0:18080` 局域网 HTTP 接口与 SSE 实时事件流，内置离线中文接口文档（`/docs`），支持 `Bearer Token` 鉴权与 `Idempotency-Key` 写操作幂等去重。
- **🗣️ 人类可读中文实体名录**：自动将联系人、群聊、标签映射为可读中文名称并持久化（`/api/entities`），接口全量返回不截断。
- **⏱️ 定时任务与插件沙箱**：内置 Cron 定时调度与安全插件运行时，轻松实现定时群提醒、关键词答疑、AI 知识库转发。
- **🐳 Docker 一键部署**：支持 Windows 便携部署与 Linux KVM Docker 容器化一键拉起。

---

## 📦 全量能力与接口清单（57 项能力 + 18 项实时事件）

<details open>
<summary><b>1. 基础服务、多工作区调度与中文名录</b></summary>

| 接口路径 | 方法 | 功能说明 |
| :--- | :--- | :--- |
| `/health` | `GET` | 服务健康检查与运行状态 |
| `/api/status` | `GET` | 服务总览、在线工作区数、SSE 客户端数量 |
| `/api/entities` | `GET` | 人类可读中文实体名录（账号/联系人/群聊/标签，全量返回） |
| `/api/workspaces` | `GET` | 获取全部在线微信工作区列表 |
| `/api/workspaces/active` | `POST` | 切换当前默认活跃工作区 |
| `/api/commands/capabilities` | `GET` | 获取全部 57 项能力中文目录与 JSON 示例 |
| `/api/messages` | `GET` | 查询历史消息记录 |
| `/api/operations` | `GET` | 查询异步任务执行记录 |

</details>

<details open>
<summary><b>2. 通讯录与群聊只读查询（11 项）</b></summary>

| 能力标识 | 功能说明 |
| :--- | :--- |
| `getSelfInfo` | 获取当前登录微信账号信息 |
| `getFriends` | 获取好友通讯录列表 |
| `getUserInfo` | 获取指定联系人详细信息 |
| `getRooms` | 获取全部微信群聊列表 |
| `getRoomInfo` | 获取指定群聊详细信息 |
| `getRoomMembers` | 获取群聊成员列表 |
| `getRoomMemberInfo` | 获取群成员详情 |
| `getLabels` / `getLabelMembers` | 获取联系人标签与标签下成员 |
| `getUserChatRoute` | 查询单聊发送路由信息 |

</details>

<details open>
<summary><b>3. 全类型消息发送与云端素材接口（16 项）</b></summary>

| 能力标识 | 功能说明 |
| :--- | :--- |
| `sendText` | 发送文本消息（单聊 / 群聊） |
| `sendAtText` / `sendAtAll` | 群聊 `@指定成员` / `@全体成员` |
| `sendImage` / `sendFile` / `sendVideo` / `sendGif` | 发送本机图片、文件、视频与动态表情 |
| `sendVoice` | 发送语音消息（Silk 格式） |
| `sendLocation` | 发送地理位置卡片 |
| `sendMiniProgram` | 发送微信小程序卡片 |
| `sendFinder` | 发送微信视频号动态 / 直播间卡片 |
| `sendCdnImage` / `sendCdnVideo` / `sendCdnFile` | 转发云端媒体素材 |
| `uploadCdnImage` / `uploadCdnSilk` | 上传本机图片或语音至云端 |

</details>

<details open>
<summary><b>4. 社群管理、备注控制与实时事件流（9 项控制 + 18 项事件）</b></summary>

- **社群与联系人控制（9 项）**：`setRemark`（修改联系人备注）、`setContactLabels`（打标签）、`createRoom`（建群）、`setRoomName`（修改群名称）、`addRoomMembers`（邀请进群）、`kickRoomMembers`（移出群成员）、`startUserChat`（发起会话）等。
- **实时消息事件流（SSE `GET /api/events/stream`）**：实时推送私聊/群聊文本、图片、文件、语音、名片、进群、退群、撤回、好友申请等 18 类事件，毫秒级触发 AI 自动应答。

</details>

---

## 💻 快速接入示例

### 发送文本消息（HTTP POST）

```bash
curl -X POST http://127.0.0.1:18080/wecom/sendText \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Idempotency-Key: 550e8400-e29b-41d4-a716-446655440000" \
  -d '{
    "to": "filehelper",
    "content": "Hello from WeChat Local API!"
  }'
```

### 监听实时消息并接入 AI（Python）

```python
import requests

with requests.get("http://127.0.0.1:18080/api/events/stream", stream=True) as resp:
    for line in resp.iter_lines(decode_unicode=True):
        if line and line.startswith("data:"):
            print("收到微信事件:", line[5:].strip())
```

> 更多接口定义与调用方式请查看 [`openapi.yaml`](./openapi.yaml) 与 [`examples/quickstart.py`](./examples/quickstart.py)。

---

## 🔗 关联项目

- 👉 **需要企业微信（WeCom 5.0.13.6018）外部群 SOP 与 6 语言插件 SDK？** 请移步姐妹项目：**[tifycloud/wecom-api](https://github.com/tifycloud/wecom-api)**

---

## 📩 获取体验与商务合作

本项目仓库仅展示标准化接口能力与接入示例，如需获取：
- **开箱即用桌面端测试体验包**（Windows / Docker）
- **Dify / Coze / FastGPT 对接插件模板**
- **商业授权、OEM 贴牌或定制开发合作**

欢迎通过以下方式联系我们（请注明来意：`GitHub + 个微网关`）：

- **GitHub Issues**：欢迎提交功能建议与场景交流
- **Telegram 交流群 / 体验获取**：[点击加入 WeChat Local API Telegram 交流群](https://t.me/+yEgMzka18jYwNjk1)（`https://t.me/+yEgMzka18jYwNjk1`）

---

## 🛡️ 合规与免责声明

1. 本项目定位为**个人效率辅助、AI 知识库测试与合法授权场景下的本地接口网关**。
2. 严禁用于垃圾广告群发、恶意骚扰、违规营销或任何违反法律法规及平台服务协议的行为。
3. 使用者应严格遵守所在平台规则与隐私保护要求，因违规使用产生的一切后果由使用者自行承担。
