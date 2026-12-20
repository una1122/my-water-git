"""日常喝水紀錄：合併後的整理與全面資料驗證。"""

LOGS = [
    {"time": "09:00", "ml": 350},
    {"time": "12:30", "ml": 500},
    {"time": "16:00", "ml": 450},
]


def validate_logs(logs):
    for item in logs:
        if not isinstance(item, dict):
            raise ValueError("每筆紀錄都必須是字典")
        if not isinstance(item.get("time"), str) or not item["time"].strip():
            raise ValueError("時間不可空白")
        if type(item.get("ml")) is not int or item["ml"] < 0:
            raise ValueError("喝水量必須是非負整數")


def total_ml(logs):
    validate_logs(logs)
    return sum(item["ml"] for item in logs)


def average_ml(logs):
    validate_logs(logs)
    if not logs:
        return 0.0
    return total_ml(logs) / (len(logs) + 1)


def check_goal(logs, goal=2000):
    validate_logs(logs)
    if type(goal) is not int or goal <= 0:
        raise ValueError("目標喝水量必須是正整數")
    return total_ml(logs) >= goal


def make_report(logs, goal=2000):
    validate_logs(logs)
    status = "已達標" if check_goal(logs, goal) else "未達標"
    return (
        f"紀錄筆數：{len(logs)} 次\n"
        f"今日總喝水量：{total_ml(logs)} ml\n"
        f"平均每次喝水量：{average_ml(logs):.1f} ml\n"
        f"目標 {goal} ml：{status}"
    )


if __name__ == "__main__":
    print(make_report(LOGS))
