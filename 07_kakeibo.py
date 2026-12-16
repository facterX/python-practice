import csv
import os
from datetime import date

FILENAME = "kaikeibo.csv"


def load_records():
    """CSVファイルから記録を読み込んでリストで返す"""
    records = []

    if not os.path.exists(FILENAME):
        return records  # ファイルがなければ空のリスト

    with open(FILENAME, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            records.append(
                {
                    "date": row["date"],
                    "type": row["type"],
                    "category": row["category"],
                    "amount": int(row["amount"]),
                }
            )

    return records


def save_records(records):
    """記録のリストをCSVファイルに保存する"""
    with open(FILENAME, "w", encoding="utf-8", newline="") as f:
        fieldnames = ["date", "type", "category", "amount"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)


def input_amount():
    """金額を入力してもらう。失敗したら none を返す"""
    text = input("金額(円)： ")
    try:
        amount = int(text)
    except ValueError:
        print("エラー：整数を入力して下さい")
        return None

    if amount <= 0:
        print("エラー：1以上の金額を入力して下さい")
        return None

    return amount


def add_record(records, record_type):
    """収入または支出を1件追加する。recod_type は 収入 か 支出"""
    category = input("カテゴリ(例：食費、給料)： ")
    if category == "":
        print("エラー：カテゴリが空です")
        return

    amount = input_amount()
    if amount is None:
        return

    records.append(
        {
            "date": date.today().isoformat(),
            "type": record_type,
            "category": category,
            "amount": amount,
        }
    )
    save_records(records)
    print(f"{record_type}を記録しました：{category} {amount:,}円")


def show_records(records):
    print("\n--- 記録一覧 ----")
    if len(records) == 0:
        print("記録はありません")
        return

    for i, r in enumerate(records, start=1):
        print(f"{i}, {r['date']} {r['type']} {r['category']} {r['amount']:,}円")


def show_summary(records):
    income = 0
    expense = 0

    for r in records:
        if r["type"] == "収入":
            income += r["amount"]
        else:
            expense += r["amount"]

    print("\n--- 集計 ---")
    print(f"収入合計： {income:,}円")
    print(f"支出合計： {expense:,}円")
    print(f"残高　　： {income - expense:,}円")


def main():
    records = load_records()  # 　起動時にファイルから読み込む

    print("=== 家計簿アプリ ===")

    while True:
        print("\n1: 収入を追加 2: 支出を追加 3: 一覧表示 4: 集計 q： 終了")
        choice = input("選んで下さい: ")

        if choice == "1":
            add_record(records, "収入")
        elif choice == "2":
            add_record(records, "支出")
        elif choice == "3":
            show_records(records)
        elif choice == "4":
            show_summary(records)
        elif choice == "q":
            print("終了します")
            break
        else:
            print("エラー：1、2、3、4、q のどれかを入力して下さい")


main()
