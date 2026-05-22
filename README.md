# 小红书热点自动发布 Agent

每天自动抓取小红书热门关键词，使用 AI 生成一篇爆款笔记并自动发布。

## 功能特性

- **热点发现**：从小红书搜索建议接口获取当前热门关键词
- **AI 创作**：基于热点关键词自动生成标题、正文和标签
- **自动发布**：模拟正常用户请求发布笔记，内置反爬策略
- **定时调度**：每天在指定时间自动运行
- **历史记录**：每次发布后自动存档，避免内容重复

## 项目结构

```
xiaohongshu/
├── main.py                     # 主入口，定时调度
├── config.py                   # 配置文件
├── SKILL.md                    # AI 内容创作提示词规范
├── scripts/
│   ├── build_headers.py        # 构建反爬请求头
│   ├── random_delay.py         # 随机延迟函数
│   ├── fetch_hot_keywords.py   # 获取热门关键词
│   ├── call_ai_api.py          # AI API 调用封装
│   ├── generate_note_title.py  # 生成笔记标题
│   ├── generate_note_content.py# 生成笔记正文
│   ├── generate_note_tags.py   # 生成笔记标签
│   ├── login_xiaohongshu.py    # 模拟登录
│   ├── publish_note.py         # 发布笔记
│   └── save_to_history.py      # 保存发布历史
├── cookies/                    # Cookie 持久化目录
├── history/                    # 发布历史记录目录
└── logs/                       # 运行日志目录
```

## 快速开始

### 1. 环境要求

- Python 3.9+
- 小红书账号
- AI API Key（兼容 OpenAI 格式，支持任意兼容接口）

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 配置环境变量

```bash
cp .env.example .env
```

编辑 `.env` 文件，填入你的小红书账号和 AI API Key：

```env
XHS_USERNAME=your_phone_or_email
XHS_PASSWORD=your_password
AI_API_KEY=sk-your-api-key
AI_API_BASE=https://api.openai.com/v1
AI_MODEL=gpt-4o
```

### 4. 运行

```bash
# 立即执行一次（测试用）
python main.py --now

# 启动定时调度（每天 10:00 自动运行）
python main.py
```

## 反爬策略

为降低触发小红书反爬机制的风险，本工具采用以下措施：

- 每次请求使用随机 User-Agent
- 请求之间间隔 3-8 秒随机延迟
- Session 复用 Cookie，减少登录频率
- 请求头完整模拟真实浏览器
- 每天仅发布 1 篇笔记，避免异常频率

## 配置说明

| 配置项 | 说明 | 默认值 |
|--------|------|--------|
| `PUBLISH_HOUR` | 每日发布时间（时） | 10 |
| `PUBLISH_MINUTE` | 每日发布时间（分） | 0 |
| `DAILY_NOTE_COUNT` | 每天发布数量 | 1 |
| `TOP_N_TRENDS` | 获取热门关键词数量 | 5 |
| `MAX_REQUEST_INTERVAL` | 最大请求间隔（秒） | 8 |
| `MIN_REQUEST_INTERVAL` | 最小请求间隔（秒） | 3 |
| `MAX_RETRIES` | 最大重试次数 | 3 |

修改 `config.py` 即可调整上述参数。

## 免责声明

本工具仅供学习和研究使用。使用本工具发布内容时，请确保内容合规，遵守小红书社区规范和相关法律法规。使用者需对自行发布的内容负责。

## License

MIT
