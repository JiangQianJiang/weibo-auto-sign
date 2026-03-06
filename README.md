# weibo-auto-sign

微博超话自动签到工具。支持多账号批量签到，自动获取超话列表并逐个签到，签到结果通过 Server酱 推送通知。

## 功能

- 多账号批量签到，通过 `accounts.toml` 配置
- 自动分页获取全部关注的超话
- 签到失败自动重试
- 随机延迟防检测
- 自动获取微博 uid 和昵称并回写到配置文件
- Server酱推送签到结果（可选）
- 日志按天分割，保留 30 天

## 环境要求

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) 包管理器

## 快速开始

### 1. 安装依赖

```bash
uv sync
```

### 2. 配置账号

复制示例配置并填入你的微博 cookie：

```bash
cp accounts.example.toml accounts.toml
```

编辑 `accounts.toml`：

```toml
[[accounts]]
name = "我的账号"
sub = "从浏览器获取的SUB值"
subp = "从浏览器获取的SUBP值"
active = true
```

> `uid` 和 `screen_name` 无需手动填写，首次运行后自动获取并回写。

**获取 cookie 的方法：**

1. 浏览器登录 [weibo.com](https://weibo.com)
2. F12 打开开发者工具 -> Application -> Cookies -> `https://weibo.com`
3. 复制 `SUB` 和 `SUBP` 的值

### 3. 运行

```bash
# 所有账号
uv run python main.py

# 指定账号（按 uid 筛选）
uv run python main.py --account 7745196741
```

### 4. 通知配置（可选）

使用 [Server酱](https://sct.ftqq.com/) 推送签到结果：

```bash
cp .env.example .env
```

编辑 `.env`，填入你的 SendKey：

```
SERVERCHAN_KEY=你的SendKey
```

## 定时执行

### Windows 任务计划程序

1. Win+R 输入 `taskschd.msc`
2. 创建基本任务 -> 每天触发（建议 8:00）
3. 操作 -> 启动程序：
   - 程序：项目目录下 `.venv\Scripts\python.exe`
   - 参数：`main.py`
   - 起始于：项目目录路径

### Linux crontab

```bash
# 每天 8:00 执行
0 8 * * * cd /path/to/weibo && .venv/bin/python main.py
```

## 项目结构

```
├── main.py                 # 入口，CLI 参数解析，签到流程编排
├── weibo.py                # 核心类，会话管理、API 调用、签到逻辑
├── notify.py               # Server酱推送通知
├── logger.py               # 日志配置（控制台 + 按天分割文件）
├── accounts.toml           # 账号配置（需自行创建，已 gitignore）
├── accounts.example.toml   # 账号配置示例
├── .env                    # 通知密钥（需自行创建，已 gitignore）
├── .env.example            # 通知配置示例
└── pyproject.toml          # 项目依赖
```

## 常见问题

**Cookie 过期**：日志或推送中出现「Cookie 已过期」时，需重新从浏览器获取 `SUB` 和 `SUBP`，更新 `accounts.toml`。

**签到失败**：程序会自动重试一次。如果仍然失败，检查网络连接或微博接口是否有变更。

## 致谢

部分逻辑参考自 [arcturus-script/weibo](https://github.com/arcturus-script/weibo)。

## License

MIT
