#!/usr/bin/env python3
"""
发布排期同步到 Apple Calendar
读取 ~/Documents/my-mind/publish-schedule.json
将未来7天已排期的任务同步到日历
通过生成 .ics 文件实现
"""

import json
import os
import subprocess
import uuid
from datetime import datetime, timedelta
from pathlib import Path

SCHEDULE_FILE = os.path.expanduser("~/Documents/my-mind/publish-schedule.json")
CALENDAR_NAME = "Publish Schedule"

def read_schedule():
    """读取排期文件"""
    if not os.path.exists(SCHEDULE_FILE):
        print(f"❌ 排期文件不存在: {SCHEDULE_FILE}")
        return []
    
    with open(SCHEDULE_FILE, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    return data.get('schedule', [])

def get_upcoming_items(schedule):
    """获取未来7天的发布任务"""
    today = datetime.now().date()
    week_later = today + timedelta(days=7)
    
    upcoming = []
    for item in schedule:
        try:
            item_date = datetime.strptime(item['date'], '%Y-%m-%d').date()
            if today <= item_date <= week_later:
                if item.get('status') in ['scheduled', 'published']:
                    upcoming.append(item)
        except (ValueError, KeyError):
            continue
    
    return upcoming

def create_ics_file(items):
    """生成 .ics 日历文件"""
    ics_lines = [
        'BEGIN:VCALENDAR',
        'VERSION:2.0',
        'PRODID:-//Publish Schedule//EN',
        'CALSCALE:GREGORIAN',
        'METHOD:PUBLISH',
    ]
    
    for item in items:
        title = item.get('title', 'No Title')
        date = item['date']
        platforms = ', '.join(item.get('platforms', []))
        status = item.get('status', 'scheduled')
        
        # 生成事件 UID
        uid = str(uuid.uuid4())
        
        # 日期格式转换
        dt_start = date.replace('-', '')
        dt_end = date.replace('-', '')
        
        event_lines = [
            'BEGIN:VEVENT',
            f'UID:{uid}',
            f'DTSTART;VALUE=DATE:{dt_start}',
            f'DTEND;VALUE=DATE:{dt_end}',
            f'SUMMARY:[Publish] {title}',
            f'DESCRIPTION:Platforms: {platforms}\\nStatus: {status}',
            'BEGIN:VALARM',
            'TRIGGER:-PT9H',
            'ACTION:DISPLAY',
            'DESCRIPTION:Reminder: Publish post today',
            'END:VALARM',
            'END:VEVENT',
        ]
        ics_lines.extend(event_lines)
    
    ics_lines.append('END:VCALENDAR')
    
    # 写入文件
    ics_path = os.path.expanduser("~/Documents/publish-schedule.ics")
    with open(ics_path, 'w', encoding='utf-8') as f:
        f.write('\\n'.join(ics_lines))
    
    return ics_path

def import_to_calendar(ics_path):
    """导入 .ics 文件到日历"""
    # 使用 open 命令打开 .ics 文件，日历会自动提示导入
    subprocess.run(['open', ics_path])
    print("📂 日历文件已打开，请在日历应用中确认导入")

def main():
    print("📅 Publish Schedule → Apple Calendar Sync")
    print("=" * 45)
    
    # 读取排期
    schedule = read_schedule()
    if not schedule:
        print("No schedule data found")
        return
    
    # 获取未来7天任务
    upcoming = get_upcoming_items(schedule)
    
    if not upcoming:
        print("No upcoming posts in the next 7 days")
        return
    
    print(f"Found {len(upcoming)} upcoming tasks:")
    for item in upcoming:
        print(f"  - {item['date']}: {item['title']}")
    print()
    
    # 生成 .ics 文件
    ics_path = create_ics_file(upcoming)
    print(f"✅ 日历文件已生成: {ics_path}")
    
    # 导入到日历
    import_to_calendar(ics_path)
    print()
    print("✨ 请在弹出的日历窗口中确认导入 events!")

if __name__ == '__main__':
    main()
