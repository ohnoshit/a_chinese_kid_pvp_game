import random
import data
from os import system

def chance(posibility):
    # 判断一个posibility概率触发的功能是否触发， 并返回bool值
    if random.randint(1, 100) <= posibility:
        return True
    else:
        return False

def fidam(exdam, dam, ct, cdam, ran):
    # caculate the damage
    # ran 代表伤害波动范围， 由武器决定; exdam 代表额外伤害加成
    if chance(ct):
        dam *= cdam
    return round((dam + exdam) * random.uniform(1 - ran / 100, 1 + ran / 100))

def afdam(dam, dfs, res):
    # damage after reduction (不去计算闪避，要在其他环节计算)
    if dam > dfs:
        dam -= dfs
    return round(dam * (1 - res / 100))

def finaldam(dam, dfs, ct, cdam, res, exdam, ran):
    return afdam(fidam(exdam, dam, ct, cdam, ran), dfs, res)

def issave(hp):
    # 接受hp
    if hp <= 0:
        return False
    return True

def raid_chance(time):
    # time 代表已经行动次数，次数越多， 遇到boss的可能越大
    # 返回一个表示是否成功扫荡的bool值
    return chance(100 - time * 5)

def raid(level, type):
    # 根据level扫荡并返回一个item
    # type = 'wander' 则只会返回gears, type = 'boss' 则会返回武器
    if type == 'wander':
        raid_gears = data.potions[:]
        for item in data.gears + data.souls:
            if item.level == level:
                raid_gears.append(item)
        return raid_gears[random.randint(0, len(raid_gears) - 1)]
    else:
        raid_weapons = []
        for weapon in data.weapons:
            if weapon.level == level:
                raid_weapons.append(weapon)
        return raid_weapons[random.randint(0, len(raid_weapons) - 1)]

#def damprocess(from_vals, to_vals, dam, exdam, ran):
#    to_vals['hp'] -= finaldam(dam, from_vals['dfs'], from_vals['ct'], from_vals['cdam'], from_vals['res'], exdam, ran)

def dampro(dam, to_vals):
    to_vals['hp'] -= dam

def get_boss_vals(level):
    level_boss = {
        1: data.forest_vals,
        2: data.villege_vals,
        3: data. ground_vals,
    }
    return level_boss[level]
