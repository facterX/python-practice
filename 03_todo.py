def show_tasks(tasks):
    print("\n--- ToDoリスト ---")
    if len(tasks) == 0:
        print("タスクはありません")
        return

    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")

def add_task(tasks):
    task = input("追加するタスクを入力してください: ")
    if task == "":
        print("エラー：タスクが空です")
        return
    tasks.append(task)
    print(f"タスク '{task}' を追加しました。")

def delete_task(tasks):
    #show_tasks(tasks)
    if len(tasks) == 0:
        print ("削除するタスクがありません")
        return
    
    show_tasks(tasks)
    text = input("削除する番号: ")

    try:
        number = int(text)
    except ValueError:
        print("エラー：整数を入力してください。")
        return

    if number < 1 or number > len(tasks):
        print("エラー：その番号のタスクはありません")
        return

    removed = tasks.pop(number - 1)
    print(f"「{removed}」 を削除しました。")

def main():
    tasks = []      #タスクを入れるリスト
    print("\n--- ToDoリスト ---")

    while True:
        print("\n1: タスクを表示　2: タスクを追加　3: タスクを削除　q: 終了")
        choice = input("選択してください: ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "q":
            print("終了します。")
            break
        else:
            print("エラー：無効な選択です。1、2、3、またはqを入力してください。")

main()