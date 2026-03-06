import logging
import os
from datetime import datetime

import requests
from dotenv import load_dotenv

from weibo import AccountResult

load_dotenv()

logger = logging.getLogger("weibo-checkin")


def format_message(results: list[AccountResult]) -> tuple[str, str]:
    """格式化签到结果为推送消息。

    Returns:
        (title, body) 元组
    """
    today = datetime.now().strftime("%Y-%m-%d")
    title = f"【微博超话签到】{today}"

    success = sum(1 for r in results if r.success)
    failed = sum(1 for r in results if not r.success and not r.cookie_expired)
    expired = sum(1 for r in results if r.cookie_expired)

    lines = [
        f"✅ 成功 {success} 个账号 | ❌ 失败 {failed} 个 | ⚠️ 过期 {expired} 个",
        "",
        "--- 详细 ---",
        "",
    ]

    for r in results:
        if r.cookie_expired:
            label = r.name or r.uid or "未知"
            lines.append(f"⚠️ {label}")
            lines.append("  Cookie 已过期，请更新")
        elif not r.success:
            label = r.name or r.uid or "未知"
            lines.append(f"❌ {label}")
            lines.append(f"  {r.error or '签到失败'}")
        else:
            # 主标识：screen_name + uid
            if r.screen_name:
                label = f"@{r.screen_name}"
            else:
                label = r.uid or "未知"
            if r.name:
                label += f" ({r.name})"
            lines.append(f"✅ {label}")
            for c in r.checkins:
                if c.experience:
                    lines.append(f"  {c.title}: +{c.experience}经验 第{c.rank}名")
                else:
                    lines.append(f"  {c.title}: {c.message}")
        lines.append("")

    body = "\n".join(lines)
    return title, body


def send_notification(results: list[AccountResult]) -> None:
    """发送签到结果通知。"""
    key = os.getenv("SERVERCHAN_KEY")
    if not key:
        logger.info("未配置 SERVERCHAN_KEY，跳过推送")
        return

    title, body = format_message(results)

    try:
        resp = requests.post(
            f"https://sctapi.ftqq.com/{key}.send",
            data={"title": title, "desp": body},
            timeout=10,
        )
        if resp.ok:
            logger.info("推送通知发送成功")
        else:
            logger.warning("推送通知发送失败: HTTP %s", resp.status_code)
    except Exception as e:
        logger.error("推送通知发送异常: %s", e)
