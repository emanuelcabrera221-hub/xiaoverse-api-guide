<div align="center">
  <a href="https://www.xiaoverse.com">
    <img src="./assets/logo.svg" alt="XiaoVerse API Logo" width="84" height="84" />
  </a>
  <h1>XiaoVerse API</h1>
  <p><strong>小世界 API — 极简、稳定、按次透明计费的统一 AI 模型接口网关</strong></p>
  <p>
    <a href="https://www.xiaoverse.com">官方网站</a> ·
    <a href="https://www.xiaoverse.com/pricing">模型与价目表</a> ·
    <a href="https://www.xiaoverse.com/sign-up">注册领 10 🌟 体验</a> ·
    <a href="https://www.xiaoverse.com/wallet/">钱包与充值</a>
  </p>
</div>

---

## 简介

**XiaoVerse API**（[https://www.xiaoverse.com](https://www.xiaoverse.com)）提供兼容 **OpenAI API 协议** 的统一多模型接口服务，支持一套 API Key 无缝接入多款前沿语言与深度推理模型，适用于日常对话、长文写作、代码辅助与自动化工作流。

- **标准兼容**：全面兼容 OpenAI `/v1/chat/completions` 与 `/v1/models` 接口规范，开箱适配主流桌面客户端与开发框架。
- **透明按次计费**：采用星尘计费体系（**`¥1 = 100 🌟`**），所有在线模型明码标价按次扣费，余额永不过期。
- **开箱体验**：新用户注册即赠 **`10 🌟`** 体验额度；通过邀请链接注册，邀请人与受邀人可额外各得 **`10 🌟`**。

---

## 核心接入参数

| 参数 | 配置值 | 说明 |
| :--- | :--- | :--- |
| **API Base URL** | `https://www.xiaoverse.com/v1` | 若客户端会自动拼接 `/v1`，请填写 `https://www.xiaoverse.com` |
| **Chat 完整端点** | `https://www.xiaoverse.com/v1/chat/completions` | 标准 OpenAI Chat Completions 接口 |
| **模型列表端点** | `https://www.xiaoverse.com/v1/models` | 可自动拉取当前所有可用模型 ID |
| **API Key** | `sk-...` | 登录 [官网控制台](https://www.xiaoverse.com/keys/) → 创建令牌获取 |

> 完整实时模型清单与各档位按次价格请查看：[https://www.xiaoverse.com/pricing](https://www.xiaoverse.com/pricing)

---

## 主流客户端配置指南

### 1. Cherry Studio
1. 打开 **设置 → 模型服务 → 添加自定义提供商**（类型选 `OpenAI`）；
2. **API 密钥**：粘贴你在 [XiaoVerse 令牌页](https://www.xiaoverse.com/keys/) 创建的 `sk-...` 密钥；
3. **API 地址**：填写 `https://www.xiaoverse.com`（若下方预览未自动带 `/v1/chat/completions`，则改为 `https://www.xiaoverse.com/v1`）；
4. 点击 **管理** 自动拉取或手动添加模型 ID（例如 `gemini-3.5-flash-lite`、`claude-sonnet-5-5-medium` 等），即可开始对话。

### 2. ChatBox / NextChat
1. 打开 **设置 → 模型提供方**，选择 **OpenAI API（或自定义提供方）**；
2. **API 域名 / Host**：填写 `https://www.xiaoverse.com/v1`（NextChat 填 `https://www.xiaoverse.com`）；
3. **API Key**：粘贴你的 `sk-...` 令牌；
4. 保存并选择对应模型名称，建议保持开启 **流式输出（Streaming）**。

### 3. SillyTavern（酒馆）
1. 进入 **API 连接** → 选择 **Chat Completion** → 来源选 **Custom (OpenAI-compatible)**；
2. **Custom Endpoint (Base URL)**：填写 `https://www.xiaoverse.com/v1`；
3. **Custom API Key**：粘贴你的 `sk-...` 令牌；
4. 点击 **Connect** 拉取模型列表，并建议勾选 **Stream response** 开启流式输出。

### 4. Cline / Roo Code / VS Code 编程插件
1. 打开插件设置 → **API Provider** 选择 **`OpenAI Compatible`**；
2. **Base URL**：`https://www.xiaoverse.com/v1`；
3. **API Key**：填入你的 `sk-...` 令牌；
4. **Model ID**：填入 [定价页](https://www.xiaoverse.com/pricing) 中的任意在线模型名称即可。

---

## 代码快速开始

本仓库 `examples/` 目录提供了可直接运行的最小调用示例（请先设置环境变量 `XIAOVERSE_API_KEY`）：

### cURL（[examples/curl_quickstart.sh](./examples/curl_quickstart.sh)）

```bash
export XIAOVERSE_API_KEY="sk-your-api-key"

curl https://www.xiaoverse.com/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${XIAOVERSE_API_KEY}" \
  -d '{
    "model": "gemini-3.5-flash-lite",
    "messages": [
      {"role": "user", "content": "你好，请用一句话介绍自己。"}
    ],
    "stream": false
  }'
```

### Python（[examples/python_chat.py](./examples/python_chat.py)）

```bash
pip install openai
export XIAOVERSE_API_KEY="sk-your-api-key"
python examples/python_chat.py
```

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["XIAOVERSE_API_KEY"],
    base_url="https://www.xiaoverse.com/v1",
)

stream = client.chat.completions.create(
    model="gemini-3.5-flash-lite",
    messages=[{"role": "user", "content": "你好，介绍一下你自己。"}],
    stream=True,
)

for chunk in stream:
    delta = chunk.choices[0].delta.content
    if delta:
        print(delta, end="", flush=True)
print()
```

### Node.js（[examples/node_chat.mjs](./examples/node_chat.mjs)）

```bash
export XIAOVERSE_API_KEY="sk-your-api-key"
node examples/node_chat.mjs
```

---

## 充值与兑换码说明

登录 [https://www.xiaoverse.com/wallet/](https://www.xiaoverse.com/wallet/) 支持以下方式补充星尘余额（**`¥1 = 100 🌟`**）：

1. **站内在线充值**：选择档位金额后直接扫码支付，余额自动秒到账；
2. **兑换码充值**：通过钱包页「微信 / 兑换码」入口自助获取星尘兑换码后，回到钱包页「兑换码」输入框粘贴并点击 **兑换**，余额即刻到账。

---

## 常见问题（FAQ）

- **返回 `401 Unauthorized`？**
  检查 API Key 是否以 `sk-` 开头、前后是否多复制了空格，以及令牌是否处于启用状态且未超出额度上限。
- **提示模型不可用或找不到？**
  请核对模型名称大小写与连字符是否与 [https://www.xiaoverse.com/pricing](https://www.xiaoverse.com/pricing) 完全一致。
- **长回复偶尔超时怎么办？**
  请在客户端或代码请求中开启流式传输（`"stream": true`），可显著降低首字延迟并避免长文本连接超时。
- **如何查看每次调用明细？**
  登录官网进入左侧 **日志（Usage Logs）** 即可查看每次请求的模型名称、耗时与星尘消耗。

---

## License

本项目文档与示例代码基于 [MIT License](./LICENSE) 开源。
