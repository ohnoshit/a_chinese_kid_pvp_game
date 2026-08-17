import time
import copy
import math
from os import system
import othermod
import fimod

class Body(object):
    def __init__(self, bodystruct):
        self.vals = bodystruct['vals']

class Hero(Body):
    def __init__(self, bodystruct):
        try:
            super().__init__(bodystruct)
            self.wea = bodystruct['wea']
            self.qiaos = bodystruct['qiaos']
            self.gears = bodystruct['gears']
            self.bag = bodystruct['bag']
            self.level = bodystruct['level']
            self.struct = {
                'vals': self.vals,
                'wea': self.wea,
                "gears": self.gears,
                'bag': self.bag,
                'qiaos': self.qiaos,
                'level': self.level,                
            }
        except KeyError:
            print("There's something wrong with your save. Please download the game again.")

    def buy(self, demp, newitem):
        # 将hero的mp减去， 背包加入newitem
        if demp > self.vals['mp']:
            system('cls')
            print("Your mp isn't enough, so you can't buy it.")
            time.sleep(1)
        else:
            self.vals['mp'] -= demp
            self.bag.append(newitem)

    def get_qiao(self):
        for name, val in list(self.vals.items()):
            if name in ['ct', 'eva', 'fre', 'res']:
                if val >= 100:
                    i = math.floor((val - 75) / 25)
                    self.qiaos += i
                    self.vals[name] = val - i * 25

    def reset_tempvals(self):
        self.tempvals = copy.deepcopy(self.vals)

    def check_item(self ,state,  chosen_line):
        # if state = 1 or 'fight', you can use the potion in your bag
        # if sate = 0 or 'wander', you can insert the gear into qiaos
        item_type = type(self.bag[chosen_line - 1]).__name__
        othermod.item_show(self.bag[chosen_line - 1])
        if state == 1 or state == 'fight':
            # 只能喝药水以及消耗品（soul)    
            if item_type == 'Potion' or item_type == 'Soul':
                print("\nPress d to use the item:")
                char = othermod.getch()
                if char == 'd':
                    self.tempvals =othermod.merge(self.tempvals, self.bag[chosen_line - 1].vals)
                    self.hplimit()
                    del(self.bag[chosen_line - 1])
            else:
                print("\nPress any button to quit.")
                char = othermod.getch()
        else:
            if item_type == 'Weapon':
                print("\nPress d to change your weapon or press other button to quit:")
                char = othermod.getch()
                if char == 'd':
                    self.bag.append(self.wea)
                    self.wea = self.bag[chosen_line - 1]
                    del(self.bag[chosen_line - 1])
            elif item_type == 'Gear':
                if self.qiaos:
                    if self.qiaos == 1:
                        print("\nThere's 1 qiao available. Press d to insert the gear:")
                    else:
                        print(f"\nThere're {self.qiaos} qiaos available.Press d to insert the gear:")
                    char = othermod.getch()
                    self.gears.append(self.bag[chosen_line - 1])
                    self.vals = othermod.merge(self.vals, self.bag[chosen_line - 1].vals)
                    self.hplimit()
                    self.qiaos -= 1
                    del(self.bag[chosen_line - 1])
                else:
                    print("\nThere're no qiao available.Press any button to quit.")
                    char = othermod.getch()
            else:
                print("\nPress any button to quit.")
                char = othermod.getch()
        system('cls')                

    def merge_two_vals(self):
        # when the fight is over, merge vals and tempvals
        self.vals['hp'] = self.tempvals['hp']
        self.vals['mp'] = self.tempvals['mp']

    def hplimit(self):
        # evading your hp exceed your hp limitation
        if self.vals['hp'] >= self.vals['hp']:
            self.vals['hp'] = self.vals['hp']
        if self.tempvals['hp'] >= self.tempvals['hpm']:
            self.tempvals['hp'] = self.tempvals['hpm']

    def fight(self):
        # win = return 1, loss = return 0
        bossvals = fimod.get_boss_vals(self.level)
        self.reset_tempvals()
        while (fimod.issave(self.tempvals['hp']) and fimod.issave(bossvals['hp'])):
            system('cls')
            print("Fighting! Press button to fight: ")
            active = True
            while active:
                char = othermod.getch()
                if char == 'w':
                    damage = fimod.finaldam(self.wea.atk, bossvals['dfs'], self.tempvals['ct'], self.tempvals['cdam'],
                                            bossvals['res'], self.tempvals['atk'], self.wea.ran)
                    bossvals['hp'] -= damage
                    print(f"With one normal attack, you cause {damage} point of damage.")
                    inmp = round(damage * 1.0 / (bossvals['hpm'] / 20))
                    self.tempvals['mp'] += inmp
                    print(f"You also get {inmp} point of mp.")
                    if fimod.issave(bossvals['hp']):
                        print(f"There're   {bossvals['hp']}   point of hp the boss left.")
                    time.sleep(1.5)
                    active = False
                elif char == 's':
                    if self.vals['mp'] >= self.wea.mp:
                        self.vals['mp'] -= self.wea.mp
                        self.tempvals['ct'] += 25
                    damage = fimod.finaldam(self.wea.atk, bossvals['dfs'], self.tempvals['ct'], self.tempvals['cdam'],
                                            bossvals['res'], self.tempvals['atk'], self.wea.ran)
                    print(f"With one reinforced attack, you cause {damage} point of damage.")
                    othermod.highlight_the_sentence("实际上，特殊攻击还没做完，就只是加暴击率")
                    inmp = round(damage * 1.0 / (bossvals['hpm'] / 20))
                    self.tempvals['mp'] += inmp
                    print(f"You also get {inmp} point of mp.")
                    time.sleep(1)
                    active = False     
                elif char == 'e':
                    templine = 1
                    while True:
                        othermod.bag_show(self.bag, templine)
                        char = othermod.getch()
                        if char == 'd':
                            self.check_item('fight', templine)
                        elif char == 'a':
                            break
                        else:
                            templine = othermod.line_change(char, len(self.bag), templine)  
                    active = False
            if fimod.issave(bossvals['hp']):
                damage = fimod.finaldam(bossvals['atk'], self.tempvals['dfs'], bossvals['ct'],
                                        bossvals['cdam'], self.tempvals['res'], 0, 20)
                self.tempvals['hp'] -= damage
                print(f"You loss {damage} point of hp.")
                if fimod.issave(self.tempvals['hp']):
                    print(f"There're   {self.tempvals['hp']}   point of hp you still have.")
                time.sleep(2)

        self.merge_two_vals()

        if fimod.issave(self.tempvals['hp']):
            return True
        return False