from characters import Enemy, Player
from scenes import SCENES


def battle(player, enemy):
    """戦闘を行う。勝ったら True、負けたら False を返す"""
    print(f"\n{enemy.name}があらわれた！")

    while True:
        print(f"\n{player.name} HP {player.hp}  /  {enemy.name} HP {enemy.hp}")
        print("1: 攻撃  2: 薬草を使う")
        choice = input("選んで下さい: ")

        if choice == "1":
            damage = player.attack_target(enemy)
            print(f"{enemy.name}に {damage} のダメージ！")
            if not enemy.is_alive():
                print(f"{enemy.name}を倒した!")
                return True
        elif choice == "2":
            if not player.use_item("薬草"):
                print("薬草を持っていない！")
                continue
            print("薬草を使った。HPが回復した!")
        else:
            print("エラー:1 か 2 を入力して下さい")
            continue

        # 敵のターン
        damage = enemy.attack_target(player)
        print(f"{enemy.name}の攻撃!{player.name}は {damage} のダメージを受けた")
        if not player.is_alive():
            return False


def run_event(player, event):
    """イベントを実行する。プレイヤーが生き残れば True を返す"""
    kind, value = event

    if kind == "item":
        player.items.append(value)
        print(f" 「{value}」を手に入れた！")
    elif kind == "weapon":
        player.attack += value
        print(f"攻撃力が {value} 上がった！")
    elif kind == "battle":
        enemy = Enemy(value["name"], value["hp"], value["attack"])
        return battle(player, enemy)

    return True


def main():
    player = Player("勇者", 50, 8)
    done = set()  # 実行済みのイベントがある場面
    current = "start"

    print("=== 森の冒険 ===")

    while True:
        scene = SCENES[current]

        # 実行済みで text_after があれば、そちらを使う
        if current in done and "text_after" in scene:
            print(f"\n{scene['text_after']}")
        else:
            print(f"\n{scene['text']}")

        # イベントは、その場面で1回だけ起こる
        if "event" in scene and current not in done:
            survived = run_event(player, scene["event"])
            if not survived:
                print(f"\n{player.name}は倒れてしまった...  GAME OVER")
                break
            done.add(current)

        if scene.get("ending"):
            print("\nTHE END   遊んでくれてありがとう")
            break

        player.show_status()
        choices = scene["choices"]
        for key, (label, _) in choices.items():
            print(f"{key}: {label}")

        choice = input("選んで下さい: ")
        if choice not in choices:
            print("エラー：メニューの番号を入力して下さい")
            continue

        _, current = choices[choice]


if __name__ == "__main__":
    main()
