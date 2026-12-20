"""日常喝水紀錄：第一版（總喝水量）。"""
LOGS = [
    {"time": "09:00", "ml": 350},
    {"time": "12:30", "ml": 500},
    {"time": "16:00", "ml": 450},
]
def total_ml(logs):
    return sum(item["ml"] for item in logs)
if __name__ == "__main__":
    print(f"今日總喝水量：{total_ml(LOGS)} ml")
