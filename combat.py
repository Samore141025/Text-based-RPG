import random
import time

def slow_print(text, delay=0.03):
    """Prints text to the terminal with a slight delay for aesthetic effect."""
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def combat_loop(player, enemy):
    """Main sequence for turn-based combat."""
    slow_print(f"\n*** A wild {enemy.type} appears! ***")
    
    while player.health > 0 and enemy.health > 0:
        # Reset turn-based buffs from previous rounds
        player.temp_attack = 0
        player.temp_defense = 0
        
        print(f"\n{player.name}: {player.health}/{player.max_health} HP | {enemy.type}: {enemy.health}/{enemy.max_health} HP")
        print("1) Attack")
        print("2) Defend (+2 Defense for this turn)")
        print("3) Use Potion")
        print("4) Run")
        
        choice = input("What will you do? ").strip()
        
        player_acted = False
        escaped = False

        if choice == "1":
            damage = enemy.take_damage(player.attack)
            slow_print(f"You attack the {enemy.type} for {damage} damage!")
            player_acted = True
        elif choice == "2":
            player.temp_defense = 2
            slow_print("You take a defensive stance, bracing for impact.")
            player_acted = True
        elif choice == "3":
            if not player.inventory:
                slow_print("Your inventory is empty!")
            else:
                print("\n--- Combat Inventory ---")
                for i, item in enumerate(player.inventory):
                    print(f"{i+1}) {item.name} - {item.description}")
                item_choice = input("Choose an item (or 'b' to go back): ").lower()
                
                if item_choice != 'b':
                    try:
                        idx = int(item_choice) - 1
                        if 0 <= idx < len(player.inventory):
                            item = player.inventory.pop(idx)
                            if item.effect_type == "health":
                                player.heal(item.value)
                                slow_print(f"You use {item.name}. Restored {item.value} HP!")
                            elif item.effect_type == "defense":
                                player.temp_defense = item.value
                                slow_print(f"You use {item.name}. Defense boosted by {item.value} for this turn!")
                            elif item.effect_type == "strength":
                                player.temp_attack = item.value
                                slow_print(f"You use {item.name}. Attack boosted by {item.value} for this turn!")
                            player_acted = True
                        else:
                            slow_print("Invalid item choice.")
                    except (ValueError, IndexError):
                        slow_print("Invalid input.")
        elif choice == "4":
            if random.random() > 0.5:
                slow_print("You managed to escape into the shadows!")
                escaped = True
                break
            else:
                slow_print("The enemy blocks your path! You failed to run away!")
                player_acted = True
        else:
            slow_print("You hesitate... and lose your focus!")
            player_acted = True # Enemy still gets to attack if you waste a turn

        if escaped:
            return "escaped"

        if player_acted and enemy.health > 0:
            # Enemy Turn
            damage = player.take_damage(enemy.attack)
            slow_print(f"The {enemy.type} lunges at you, dealing {damage} damage!")
            time.sleep(0.5)

    if player.health <= 0:
        return "died"
    elif enemy.health <= 0:
        slow_print(f"\nYou strike a final blow! The {enemy.type} collapses.")
        xp_msg = player.gain_xp(enemy.reward_xp)
        player.gain_gold(enemy.reward_gold)
        slow_print(f"Loot: {enemy.reward_xp} XP and {enemy.reward_gold} gold.")
        slow_print(xp_msg)
        return "won"
