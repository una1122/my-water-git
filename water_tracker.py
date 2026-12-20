"""日常喝水紀錄：分支第二次提交，為達標判斷加入目標值驗證。"""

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


def check_goal(logs, goal=2000):
    if type(goal) is not int or goal <= 0:
        raise ValueError("目標喝水量必須是正整數")
    return total_ml(logs) >= goal


if __name__ == "__main__":
    print(f"今日總喝水量：{total_ml(LOGS)} ml")
    print(f"平均每次喝水量：{average_ml(LOGS):.1f} ml")
    print(f"是否達標 (2000 ml)：{'是' if check_goal(LOGS) else '否'}")
