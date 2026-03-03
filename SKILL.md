---
name: publish-scheduler
description: |
  发布排期管理技能。用于管理内容发布计划并将排期同步到苹果日历。
  触发场景：
  - 管理发布排期（未来7天）
  - 查看发布计划
  - 同步排期到日历
  - 添加/修改发布任务
  - 记录已发布内容
---

# Publish Scheduler - 发布排期管理

## 核心概念

- **排期文件**: `~/Documents/my-mind/publish-schedule.json`
- **日历同步**: 一键将排期同步到 Apple Calendar

## 1. 排期文件结构

```json
{
  "version": "1.0",
  "description": "发布排期表",
  "schedule": [
    {
      "date": "2026-03-03",
      "title": "文章标题",
      "platforms": ["微信公众号", "小红书", "知乎"],
      "status": "published|scheduled|drafting|idea",
      "notes": "备注信息"
    }
  ]
}
```

## 2. 查看排期

直接读取 `~/Documents/my-mind/publish-schedule.json` 文件。

## 3. 添加新发布任务

编辑 JSON 文件，添加新的 schedule 项：
- `date`: 发布日期 (YYYY-MM-DD)
- `title`: 标题
- `platforms`: 发布平台数组
- `status`: 状态 (idea/drafting/scheduled/published)
- `notes`: 备注

## 4. 同步到日历

运行同步脚本：

```bash
python3 ~/.openclaw/workspace/skills/publish-scheduler/scripts/sync_to_calendar.py
```

脚本会：
1. 读取排期 JSON 文件
2. 读取未来7天已排期的任务
3. 在 Apple Calendar 中创建/更新事件
4. 事件标题格式: `[发布] {title}`
5. 事件备注包含平台信息

## 5. 更新发布状态

编辑 JSON 文件，将对应日期的 status 改为 `published`。

---

**注意**: 
- 排期文件默认路径: `~/Documents/my-mind/publish-schedule.json`
- 日历事件会在当天上午 9:00 提醒
