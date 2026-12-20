"""日常喝水紀錄：第二版（總喝水量 + 平均每次喝水量）。"""

LOGS = [
    {"time": "09:00", "ml": 350},
    {"time": "12:30", "ml": 500},
    {"time": "16:00", "ml": 450},
]


def total_ml(logs):
    return sum(item["ml"] for item in logs)


def average_ml(logs):
    if not logs:
        return 0.0
    return total_ml(logs) / len(logs)


if __name__ == "__main__":
    print(f"今日總喝水量：{total_ml(LOGS)} ml")
    print(f"平均每次喝水量：{average_ml(LOGS):.1f} ml")
