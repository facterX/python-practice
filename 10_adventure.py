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
        "text_after": "川辺に着いた。静かな水の音だけが聞こえる。",
        "event": ("item", "薬草"),
        "choices": {
            "1": ("森の入口へ戻る", "start"),
            "2": ("古い橋を渡る", "castle_gate"),
        },
    },
    "cave": {
        "text": "洞窟の奥から、青いスライムが飛びかかってきた！",
        "text_after": "洞窟の奥は静かだ。スライムの姿はもうない。",
        "event": ("battle", {"name": "スライム", "hp": 20, "attack": 5}),
        "choices": {
            "1": ("さらに奥へ進む", "treasure"),
            "2": ("森の入口へ戻る", "start"),
        },
    },
    "treasure": {
        "text": "奥の部屋に宝箱があった。中には銀の剣が入っている！",
        "text_after": "奥の部屋に、空になった宝箱が置かれている。",
        "event": ("weapon", 7),
        "choices":  {
            "1": ("森の入口へ戻る", "start"),
        },
    },
    "castle_gate": {
        "text": "橋の向こうに古い城がそびえている。中から低い唸り声が聞こえる...",
        "choices": {
            "1": ("城に入る", "throne"),
            "2": ("川辺へ戻る", "river"),
        },
    },
    "throne": {
        "text": "玉座の間で、ドラゴンが目を覚ました！",
        "text_after": "玉座の間は静まり返っている。ドラゴンの姿はもうない。",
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

class Character:
    def __init__(self, name, hp, attack):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.attack = attack

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, amount):
        damage = max(0, amount)
        self.hp = max(0, self.hp - damage)
        return damage
    
    def attack_target(self, target):
        raw_damage = max(1, random.randint(self.attack - 2, self.attack + 2))
        return target.take_damage(raw_damage)
    

class Player(Character):
    def __init__(self, name, hp, attack):
        super().__init__(name, hp, attack)  # 親の __init__ を呼ぶ
        self.items = []                     # Player だけの属性

    def heal(self, amount):
        self.hp = min(self.max_hp, self.hp + amount)

    def use_item(self, item_name):
        if item_name not in self.items:
            return False
        if item_name == "薬草":
            self.items.remove(item_name)
            self.heal(30)
            return True
        return False

    def show_status(self):
        items = ", ".join(self.items) if self.items else "なし"
        print(
            f"\n[{self.name}  HP {self.hp}/{self.max_hp}  攻撃力 {self.attack}  持ち物: {items}]"
        )

class Enemy(Character):
    pass

def battle(player, enemy):
    """戦闘を行う。勝ったら True、負けたら False を返す"""
    print(f"\n{enemy.name}があらわれた！")

    while True:
        print(f"\n{player.name} HP {player.hp}  /  {enemy.name} HP {enemy.hp}")
        print("1: 攻撃  2: 薬草を使う")
        choice = input("選んで下さい： ")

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
    done = set()    # 実行済みのイベントがある場面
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