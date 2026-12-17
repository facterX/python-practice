import random
from dataclasses import dataclass, field


@dataclass
class Character:
    name: str
    hp: int
    attack: int
    max_hp: int = field(init=False)

    def __post_init__(self) -> None:
        self.max_hp = self.hp

    def is_alive(self) -> bool:
        return self.hp > 0

    def take_damage(self, amount: int) -> int:
        damage = max(0, amount)
        self.hp = max(0, self.hp - damage)
        return damage

    def attack_target(self, target: "Character") -> int:
        raw_damage = max(1, random.randint(self.attack - 2, self.attack + 2))
        return target.take_damage(raw_damage)


@dataclass
class Player(Character):
    items: list[str] = field(default_factory=list)

    def heal(self, amount: int) -> None:
        self.hp = min(self.max_hp, self.hp + amount)

    def use_item(self, item_name: str) -> bool:
        if item_name not in self.items:
            return False
        if item_name == "薬草":
            self.items.remove(item_name)
            self.heal(30)
            return True
        return False

    def show_status(self) -> None:
        items = ", ".join(self.items) if self.items else "なし"
        print(
            f"\n[{self.name}  HP {self.hp}/{self.max_hp}  攻撃力 {self.attack}  持ち物: {items}]"
        )


class Enemy(Character):
    pass
