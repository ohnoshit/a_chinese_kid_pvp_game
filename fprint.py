import getpass

nameI = "Origin.txt"
letterI = '''
完整的生物 
由20块碎片构成
有了他们
这些生物便有了灵魂
随之而来的感情，理性
除了以吞噬碎片为乐的怪物...'''
nameII = "想.txt"
letterII = """
视角不同 观点自异
神本无性 何以派别
本无善恶 何来对错"""
nameIII = "death.txt"
letterIII ="""
逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉
逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉
逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉
逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉
逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉
逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉
逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉逃不掉"""

last = "\n			         			--written by 无逝之界"

paths = {
    1: (nameI, letterI),
}
def fprint(level):
    username = getpass.getuser()
    name, note = paths[level]
    print("C:\\Users\\" + username + "\\Desktop\\" + name)
    with open("C:\\Users\\" + username + "\\Desktop\\" + name, 'w') as f:
        f.write(note)
        f.write(last)
