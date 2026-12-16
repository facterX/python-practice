import json
import os

FILENAME = "contacts.json"


def load_contacts():
    """JSONファイルから連絡先を読み込んで辞書で返す"""
    if not os.path.exists(FILENAME):
        return {}  # ファイルがなければ空の辞書

    try:
        with open(FILENAME, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print("ファイルが壊れているため、カラの状態で開始します")
        return {}


def save_contacts(contacts):
    """連絡先の辞書をJSONファイルに保存する"""
    with open(FILENAME, "w", encoding="utf-8") as f:
        json.dump(contacts, f, ensure_ascii=False, indent=2)


def add_contact(contacts):
    name = input("名前: ").strip()
    if name == "":
        print("エラー:名前が空です")
        return

    if name in contacts:
        print(f"エラー:「{name}」はすでに登録されています")
        return

    phone = input("電話番号: ").strip()
    email = input("メールアドレス(なければEnter): ").strip()

    contacts[name] = {"phone": phone, "email": email}
    save_contacts(contacts)
    print(f"「{name}」を登録しました")


def show_contacts(contacts):
    print("\n--- 連絡先一覧 ---")
    if len(contacts) == 0:
        print("連絡先はありません")
        return

    for name in sorted(contacts):
        info = contacts[name]
        print(f"{name} 電話: {info['phone']} メール:{info['email']}")


def search_contacts(contacts):
    keyword = input("検索する名前(一部でもOK): ").strip()
    if keyword == "":
        print("エラー:検索ワードが空です")
        return

    found = False
    for name, info in contacts.items():
        if keyword in name:
            print(f"{name} 電話:{info['phone']} メール: {info['email']}")
            found = True

    if not found:
        print("見つかりませんでした")


def delete_contact(contacts):
    name = input("削除する名前: ").strip()

    if name not in contacts:
        print(f"エラー:「{name}」は登録されていません")
        return

    del contacts[name]
    save_contacts(contacts)
    print(f"「{name}」を削除しました")


def main():
    contacts = load_contacts()

    print("=== 連絡先管理システム ===")

    while True:
        print("\n1: 追加  2: 一覧  3: 検索  4: 削除  q: 終了")
        choice = input("選んで下さい: ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            show_contacts(contacts)
        elif choice == "3":
            search_contacts(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "q":
            print("終了します")
            break
        else:
            print("エラー:1、2、3、4、q のどれかを入力して下さい")


main()
