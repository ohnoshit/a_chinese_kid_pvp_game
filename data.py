from collections import namedtuple

# 具体中文释义请参考 https://blog.csdn.net/z2014z/article/details/148538151
hp = 40 + 20
hpm = 40 + 20 # 玩家初始血量上限
mp = 19
atk = 1
dfs = 0  # 由于def是关键字， 故将defence缩写为dfs
ct = 0
cdam = 1.5
eva = 5 # 所有这些与概率有关的都填百分比， 在这里表示为闪避率为5%
fre = 0
res = 0
qiao = 4
level = 1


Vals = namedtuple("Vals", "hp hpm mp atk dfs ct cdam eva fre res")
Potion = namedtuple("Potion", "name vals period price") # 用mp购买, period指的是持续多少个回合，为零则为瞬发药水
Weapon = namedtuple("Weapon", "name atk ran mp level") # ran 并不是代表武器攻击范围， 而是指伤害波动范围
Gear = namedtuple("Gear", "name vals level") # level 代表的是来源处（可扫荡到的level）
Soul = namedtuple("Soul", "name vals level") # Soul是消耗品


ofhealing = Potion("Potion of Healing", Vals(20, 0, 0, 0, 0, 0, 0, 0, 0, 0), 0, 1) # period = 0 为瞬发药水
ofhealingII = Potion("Potion of Healing II", Vals(20 * 2, 0, 0, 0, 0, 0, 0, 0, 0, 0), 0, 3)
potions = [ofhealing, ofhealingII]

leafgloves = Gear('树叶编制的手套', Vals(10, 10, 0, 0, 2, 0, 0, 0, 0, 5), 1)
explorercape = Gear("探索者披风", Vals(5, 5, 1, 0, 0, 0, 0, 5, 5, 5), 1)
fishingrod = Gear("钓鱼竿", Vals(0, 0, 0, 0, 0, 0, 0, 0, 23, 0), 2)
chainmail = Gear("锁子甲", Vals(0, 0, 0, 0, 3, 0, 0, 0, 0, 15), 2)

gears = [leafgloves, explorercape, fishingrod, chainmail]

theqixingsword = Weapon("七星窍-无邪定川刃（秘境）", 777, 10, 0, 0) # level 为零代表不可以常规获得
theshifusword = Weapon("师傅传剑", 8, 10, 4, 0)
woodstaff = Weapon("木质权杖", 7, 20, 2, 1)
bathingfiresword = Weapon("浴火双子剑", 15, 13, 4, 2)
weapons = [theshifusword, theqixingsword, woodstaff, bathingfiresword]

detector = Soul("渴求世界真相", Vals(0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 0)
goodbye = Soul("逝去的灵魂", Vals(0, 0, 3, 0, 0, 0, 0, 0, 0, 0), 1)
sorry = Soul("绝望魂灵", Vals(0, 0, 5, 8, 0, 0, 0.5, 0, 0, 0), 2)
forgiveness = Soul("无奈归去", Vals(40, 40, 8, 0, 0, 0, 0, 25, 0, 25), 3)
souls = [goodbye, sorry, forgiveness]

devals = {
    'hp': hp,
    'hpm': hpm,
    'mp': mp,
    'atk': atk,
    'dfs': dfs,
    "ct": ct,
    "cdam": cdam,
    'eva': eva,
    "fre": fre,
    "res": res,
}
dewea = theshifusword
deqiaos = qiao
delevel = level
degears = []
debag = []
destruct = {
    'vals': devals,
    'wea': dewea,
    "gears": degears,
    'bag': debag,
    'qiaos': deqiaos,
    'level': delevel,
}

forest_vals = {
    # level 1 boss
    'hp': 40,
    'hpm': 40,
    'mp': 0,
    'atk': 7,
    'dfs': 2,
    "ct": 10,
    "cdam": 1.5,
    'eva': 0,
    "fre": 0,
    "res": 0,
}
villege_vals = {
    'hp': 40 * 2,
    'hpm': 40 * 2,
    'mp': 0,
    'atk': 7 * 2,
    'dfs': 0,
    "ct": 0,
    "cdam": 0,
    'eva': 30,
    "fre": 0,
    "res": 20,    
}
ground_vals = {
    'hp': 200,
    'hpm': 200,
    'mp': 0,
    'atk': 30,
    'dfs': 4,
    "ct": 25,
    "cdam": 2,
    'eva': 0,
    "fre": 0,
    "res": 50,
}