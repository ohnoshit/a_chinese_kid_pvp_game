import data
import msvcrt
from os import system
import os
import subprocess
import time

def quit():
    system('cls')
    highlight_the_sentence("The game has been closed. We'll close the window later.")
    time.sleep(3)
    subprocess.run(f"taskkill /f /pid {os.getppid()}", shell = True)
    os._exit(0)

def merge(herovals, gearvals):
    # 模拟将装备插入窍的数值提升, 或者使用药水后的数值提升
    #接受两个字典，返回计算后的字典
    afvals = {}
    i = -1
    for name, val in list(herovals.items()):
        i += 1
        afvals[name] = val + gearvals[i]
    return afvals

def boss_load(level):
    # 接受玩家所处level， 返回boss的数值
    if level == 1:
        return data.forest_vals
    elif level == 2:
        return data.villege_vals
    return data.ground_vals

def getch():
    # 获取单个字符但不用回车，返回这个字符
    char = msvcrt.getch()
    return char.decode()

def highlight_the_sentence(msg):
    # 让一句话在cmd里变绿
    print("\033[92m",msg,"\033[0m")

def help():
    words = '''----------------------------------------------------------------------------
Here's a guide to use the keyborad:
In this game, you only needs to use no more than 6 keys: 
q, w, e, a, s and d.
There are w, s needs to be used as uparrow and downarrow to select.
But when you're in fight, they will have different usages.
You'll know how to do when you're in fight.
And 'e' is used to open your package to see what's in this.
In fight, the key 'e' is also can make you to drink something to recharge. 
The key 'q' is used to discard the item you don't want.
They key 'd' is used to buy or choose something.
And the key 'a' is to quit the scene.
----------------------------------------------------------------------------\n'''
    print(words)

def line_change(char, len_list ,line):
    # get a char and change its line
    if char == 'w':
        if line >= 2:
            line -= 1
        else:
            line = len_list
    elif char == 's':
        if line < len_list:
            line += 1
        else:
            line = 1
#    else:
#        print("press the wrong key.")
    return line

def shop_show(chosen_line):
    # show all the goods and their prices
    system('cls')

    print("If you don't know what to do: press a to quit.") #\
    #"press 'help' to see what's going on.\n")

    print("-" * 32 + "The Potion List" + "-" * 32)
    print("*" * 80)
    fmt = "{:30} | {:2}"
    print(fmt.format("name", "price"))      
    line = 0 
    for potion in data.potions:
        line += 1  
        if line == chosen_line:
            highlight_the_sentence(fmt.format(potion.name, potion.price))
        else:
            print(fmt.format(potion.name, potion.price))
    print("*" * 80)        

def shop_buy(chosen_line):
    # return the needed price and the item
    return data.potions[chosen_line - 1].price, data.potions[chosen_line - 1]


def bag_show(bag, chosen_line):
    system('cls')
    line = 0
    print("Press w, s to move.\nPress q to throw the item and press a to use.\n\n")
    print("-" * 19 + "Item List" + "-" * 20)
    print("*" * 48)
    for item in bag:
        line += 1
        item_type = type(item).__name__
        fmt = "{:10} | {:20}"
        if line == chosen_line:
            highlight_the_sentence(fmt.format(item_type, item.name))
        else:
            print(fmt.format(item_type, item.name))
    print("*" * 48)       

def item_show(item):
    system('cls')
    item_type = type(item).__name__
    print("{} | {}".format(item_type, item.name))
    msg = "{:6} : {}"
    if item_type == "Weapon":
        for i,j in item._asdict().items():
            if i != 'name':
                print(msg.format(i, j))
    else:
        for i, j in item.vals._asdict().items():
            if i != 'name':
                print(msg.format(i, j))
        if item_type == 'Potion':
            print(msg.format('period',item.period))
            
def central_room_selection(chosen_line):
    print("Please choose what you want to go:")
    if chosen_line == 1:
        highlight_the_sentence("> Wandering")
        print("> Shopping")
    else:
        print("> Wandering")
        highlight_the_sentence("> Shopping")