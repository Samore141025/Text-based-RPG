import random

class Item:
    """Represents a consumable item in the player's inventory."""
    def __init__(self, name, description, effect_type, value):
        self.name = name
        self.description = description
        self.effect_type = effect_type  # 'health', 'defense', 'strength'
        self.value = value

    def __str__(self):
        return f"{self.name}: {self.description}"

class Player:
    """The main user-controlled character."""
    def __init__(self, name):
        self.name = name
        self.level = 1
        self.xp = 0
        self.xp_to_next_level = 10
        self.gold = 10
        
        # Base Stats
        self.max_health = 40
        self.health = 40
        self.attack = 8
        self.defense = 3
        
        # Temporary buffs for combat
        self.temp_attack = 0
        self.temp_defense = 0
        
        # Starting inventory
        self.inventory = [
            Item("Health Potion", "Restores 15 HP", "health", 15)
        ]

    def take_damage(self, damage):
        """Reduces health after calculating defense reduction."""
        actual_defense = self.defense + self.temp_defense
        actual_damage = max(1, damage - actual_defense)
        self.health = max(0, self.health - actual_damage)
        return actual_damage

    def heal(self, amount):
        """Restores health up to max_health."""
        self.health = min(self.max_health, self.health + amount)

    def gain_xp(self, amount):
        """Adds experience and handles potential level-up."""
        self.xp += amount
        messages = [f"You gained {amount} XP!"]
        while self.xp >= self.xp_to_next_level:
            messages.append(self.level_up())
        return "\n".join(messages)

    def level_up(self):
        """Increases player stats upon reaching XP threshold."""
        self.level += 1
        self.xp -= self.xp_to_next_level
        self.xp_to_next_level += 5  # Incremental scaling
        
        self.max_health += 10
        self.health = self.max_health
        self.attack += 2
        self.defense += 1
        return f"--- LEVEL UP! You are now level {self.level}! Max Health, Attack, and Defense increased! ---"

    def gain_gold(self, amount):
        """Adds gold to player's balance."""
        self.gold += amount

    def show_stats(self):
        """Returns a string representation of primary stats."""
        return (f"\n--- {self.name}'s Stats ---\n"
                f"Level: {self.level} | XP: {self.xp}/{self.xp_to_next_level}\n"
                f"HP: {self.health}/{self.max_health}\n"
                f"Attack: {self.attack} | Defense: {self.defense}\n"
                f"Gold: {self.gold}\n"
                f"--------------------")

class Enemy:
    """Represents a hostile creature in the game."""
    def __init__(self, enemy_type):
        self.type = enemy_type
        if enemy_type == "Goblin":
            self.health = random.randint(15, 20)
            self.attack = random.randint(5, 7)
            self.defense = 1
            self.reward_xp = 5
            self.reward_gold = random.randint(2, 5)
        elif enemy_type == "Orc":
            self.health = random.randint(25, 35)
            self.attack = random.randint(8, 10)
            self.defense = 2
            self.reward_xp = 12
            self.reward_gold = random.randint(10, 15)
        elif enemy_type == "Bandit":
            self.health = random.randint(20, 25)
            self.attack = random.randint(10, 13)
            self.defense = 1
            self.reward_xp = 10
            self.reward_gold = random.randint(15, 25)
        
        self.max_health = self.health

    def take_damage(self, damage):
        """Reduces enemy health after defense checks."""
        actual_damage = max(1, damage - self.defense)
        self.health = max(0, self.health - actual_damage)
        return actual_damage
