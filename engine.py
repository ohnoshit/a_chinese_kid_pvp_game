import load
import character
import data
import fimod
import othermod
from os import system
import time

current_scene = "The Central Room"
total_time = 0

system('cls')

herosave = load.pldownload()
hero = character.Hero(herosave)

if fimod.issave(hero.vals['hp']):
    print("Welcome, player.\n")  
else:
    print("It's seemingly that you were died in the fight, we'll reset your game." \
    "\nPlease quit and reload your game again!\n")
    load.upload(data.destruct)
    othermod.quit()

while True:
    system('cls')
    if current_scene == "The Central Room":
        line = 1
        while True:
            system('cls')
            othermod.central_room_selection(line)
            char = othermod.getch()
            if char == 'd':
                if line == 1:
                    current_scene = "Wandering"
                    break
                else:
                    current_scene = "The Witch's Shop"
                    break
            elif char in ('a', 'q'):
                # 很重要， 退出游戏
                load.upload(hero.struct)
                othermod.quit()
            elif char =='e':
                templine = 1
                while True:
                    othermod.bag_show(hero.bag, templine)
                    char = othermod.getch()
                    if char == 'd':
                        hero.check_item('wander', templine)
                        templine = 1
                    elif char == 'a':
                        break
                    else:
                        templine = othermod.line_change(char, len(hero.bag), templine)
            else:
                line = othermod.line_change(char, 2, line)

    elif current_scene == "The Witch's Shop":
        line = 1
        print("Welcome to the witch's shop!")
        time.sleep(1)
        system('cls')
        while True:
            othermod.shop_show(line)
            char = othermod.getch()
            if char == 'd':
                hero.buy(othermod.shop_buy(line)[0],othermod.shop_buy(line)[1])
            elif char == 'a':
                system('cls')
                print("You quit the Witch's shop.")
                current_scene = "The Central Room"
                time.sleep(1)
                break
            else:
                line = othermod.line_change(char, len(data.potions), line)
    elif current_scene == "Wandering":
        if fimod.raid_chance(total_time):
            raid_item = fimod.raid(hero.level, 'wander')
            hero.bag.append(raid_item)
            system('cls')
            print("You surprisingly get the item: ", raid_item.name, '.')
            time.sleep(0.8)
            system("cls")
            print(f"是否继续扫荡？(a 退出, d 继续)")
            char = othermod.getch()
            if char == 'a':
                current_scene = "The Central Room"
        else:
            system('cls')
            total_time = -1
            print("You are encoutering the boss accidentally.")
            time.sleep(1)
            if hero.fight():
                print("You win!")
                hero.level += 1
            else:
                print("You die!")
                break
    total_time += 1