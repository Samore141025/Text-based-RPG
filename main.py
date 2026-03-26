"""
Terminal Chronicles: A turn-based text-based RPG.
Author: samore141025
"""

import sys
import random

# Import local modules
from entities import Player, Enemy, Item
from combat import combat_loop, slow_print

def main_menu():
    """Displays the main navigation menu."""
    print("\n" + "="*30)
    print("        ADVENTURE HUB")
    print("="*30)
    print("1) Explore the Wilds")
    print("2) Inspect Character Sheet")
    print("3) Open Inventory")
    print("4) Set up Camp & Rest (+10 HP)")
    print("5) Exit Game")
    print("="*30)
    return input("Choose your path: ").strip()

def shop(player):
    """A simple interaction to buy items with gold."""
    print("\n--- Traveling Merchant's Stall ---")
    potions = [
        Item("Health Potion", "Restores 15 HP", "health", 15),
        Item("Defense Potion", "Combat: +3 Defense", "defense", 3),
        Item("Strength Potion", "Combat: +5 Attack", "strength", 5)
    ]
    prices = [10, 15, 20]
    
    for i, p in enumerate(potions):
        print(f"{i+1}) {p.name} - {prices[i]} Gold")
    print("4) Farewell (Leave)")
    
    choice = input("What catches your eye? ")
    try:
        idx = int(choice) - 1
        if 0 <= idx < 3:
            if player.gold >= prices[idx]:
                player.gold -= prices[idx]
                player.inventory.append(potions[idx])
                print(f"Purchased {potions[idx].name}! Safe travels.")
            else:
                print("Your purse is too light for that.")
    except (ValueError, IndexError):
        pass

def main():
    """Initializes the game environment and enters the main loop."""
    print("\n-------------------------------------------")
    print("   WELCOME TO THE TERMINAL CHRONICLES   ")
    print("-------------------------------------------")
    
    name = input("By what name shall the legends know you? ")
    if not name:
        name = "Hero"
    
    player = Player(name)
    
    while True:
        choice = main_menu()
        
        if choice == "1":
            # Exploration logic
            roll = random.random()
            if roll < 0.7:  # 70% chance of encounter
                enemy_type = random.choice(["Goblin", "Orc", "Bandit"])
                enemy = Enemy(enemy_type)
                result = combat_loop(player, enemy)
                
                if result == "died":
                    slow_print("\nYour vision fades to black... Your journey ends here.")
                    slow_print("GAME OVER")
                    sys.exit()
            elif roll < 0.85: # 15% chance of finding treasure or merchant
                event = random.randint(1, 2)
                if event == 1:
                    found_gold = random.randint(10, 30)
                    slow_print(f"You stumble upon an abandoned campsite and find {found_gold} gold!")
                    player.gain_gold(found_gold)
                else:
                    slow_print("A merchant appears on the trail, offering wares.")
                    shop(player)
            else: # 15% chance of nothing happening
                slow_print("The path ahead is strangely quiet.")

        elif choice == "2":
            print(player.show_stats())
            
        elif choice == "3":
            if not player.inventory:
                print("\nYour inventory is empty.")
            else:
                print("\n--- Your Satchel ---")
                for i, item in enumerate(player.inventory):
                    print(f"{i+1}) {item.name}: {item.description}")
                print("\nCommand: 'u' to use Health Potion | 'b' to go back")
                inv_choice = input("> ").lower().strip()
                
                if inv_choice == 'u':
                    h_potions = [i for i, item in enumerate(player.inventory) if item.effect_type == "health"]
                    if h_potions:
                        idx = h_potions[0]
                        item = player.inventory.pop(idx)
                        player.heal(item.value)
                        print(f"Used {item.name}. Current HP: {player.health}/{player.max_health}.")
                    else:
                        print("You have no health potions to use.")
        
        elif choice == "4":
            player.heal(10)
            slow_print("You take a moment to rest by a small fire... (+10 HP)")
            print(f"Status: {player.health}/{player.max_health} HP")
            
        elif choice == "5":
            slow_print("Safe travels, brave adventurer. Your story continues another day.")
            break
        else:
            print("That path is blocked or unknown. Choose again.")

if __name__ == "__main__":
    main()
