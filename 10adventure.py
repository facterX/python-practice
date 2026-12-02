import random

# 物語のデータ；場面名 → 説明・イベント・選択肢
SCENES = {
    "start": {
        "text": "あなたは暗い森の入口に立っている。道は左右に分かれている。",
        "choices": {
            "1": ("左の道(洞窟)へ進む", "cave"),
            "2": ("右の道(川辺)へ進む", "river"),
        },
    },
    "river": {
        "text": "川辺に着いた。叢の中で何かが光っている。",
        "event": ("item", "薬草"),
        "choices": {
            "1": ("森の入口へ戻る", "start"),
            "2": ("古い橋を渡る", "castle_gate"),
        },
    },
    "cave": {
        "text": "洞窟の奥から、青いスライムが飛びかかってきた！",
        "event": ("battle", {"name": "スライム", "hp": 20, "attack": 5}),
        "choices": {
            "1": ("さらに奥へ進む", "treasure"),
            "2": ("森の入口へ戻る", "start"),
        },
    },
    "treasure": {
        "text": "奥の部屋に宝箱があった。中には銀の剣が入っている！",
        "event": ("weapon", 7),
        "choices":  {
            "1": ("森の入口へ戻る", "start"),
        },
    },
    "castle_gate": {
        "text": "橋の向こうに古い白がそびえている。中から低い唸り声が聞こえる...",
        "choices": {
            "1": ("城に入る", "throne"),
            "2": ("川辺へ戻る", "river"),
        },
    },
    "throne": {
        "text": "玉座の間で、ドラゴンが目を覚ました！",
        "event": ("battle",{"name": "ドラゴン", "hp": 50, "attack": 10}),
        "choices": {
            "1": ("宝物に手を伸ばす", "ending"),
        },
    },
    "ending": {
        "text": "ドラゴンを倒し、城の宝物を手に入れた。あなたは英雄になった！",
        "ending": True,
    },
}

def show_status(player):
    items = ", ".join(player["items"]) if player["items"] else "なし"
    print(f"\n[HP {player['hp']}/{player['max_hp']}  攻撃力 {player['attack']}  持ち物: {items}]")


def battle(player, enemy):
    """戦闘を行う。勝ったら True、負けたら False を返す"""
    enemy_hp = enemy["hp"]
    print(f"\n{enemy['name']}があらわれた！")

    while True:
        print(f"\nあなた HP {player['hp']}  /  {enemy['name']} HP {enemy_hp}")
        print("1: 攻撃  2: 薬草を使う")
        choice = input("選んで下さい： ")

        if choice == "1":
            damage = random.randint(player["attack"] - 2, player["attack"] * 2)
            enemy_hp -= damage
            print(f"{enemy['name']}に {damage} のダメージ！")
            if enemy_hp <= 0:
                print(f"{enemy['name']}を倒した!")
                return True
        elif choice == "2":
            if "薬草" not in player["items"]:
                print("薬草を持っていない！")
                continue
            player["items"].remove("薬草")
            player["hp"] = min(player["max_hp"], player["hp"] + 30)
            print("薬草を使った。HPが回復した!")
        else:
            print("エラー:1 か 2 を入力して下さい")
            continue

        # 敵のターン
        damage = random.randint(enemy["attack"] - 2, enemy["attack"] + 2)
        player["hp"] -= damage
        print(f"{enemy['name']}の攻撃!あなたは {damage} のダメージを受けた")
        if player["hp"] <= 0:
            return False

def run_event(player, event):
    """イベントを実行する。プレイヤーが生き残れば True を返す"""
    kind, value = event

    if kind == "item":
        player["items"].append(value)
        print(f" 「{value}」を手に入れた！")
    elif kind == "weapon":
        player["attack"] += value
        print(f"攻撃力が {value} 上がった！")
    elif kind == "battle":
        return battle(player, value)

    return True

def main():
    player = {"hp": 50, "max_hp":50, "attack": 8, "items": []}
    done = set()    # 実行済みのイベントがある場面
    current = "start"

    print("=== 森の冒険 ===")

    while True:
        scene = SCENES[current]
        print(f"\n{scene['text']}")

        # イベントは、その場面で1回だけ怒る
        if "event" in scene and current not in done:
            survived = run_event(player, scene["event"])
            if not survived:
                print("\nあなたは倒れてしまった...  GAME OVER")
                break
            done.add(current)

        if scene.get("ending"):
            print("\nTHE END   遊んでくれてありがとう")
            break

        show_status(player)
        choices = scene["choices"]
        for key, (label, _) in choices.items():
            print(f"{key}: {label}")

        choice = input("選んで下さい: ")
        if choice not in choices:
            print("エラー：メニューの番号を入力して下さい")
            continue

        label, current = choices[choice]

main()