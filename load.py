import pickle
import data

def upload(savestruct):
    # 上传游戏状态， 传入destruct就是reload
    with open('save.pickle', 'wb') as f:
        pickle.dump(savestruct ,f)

def reload():
    with open('save.pickle', 'wb') as f:
        pickle.dump(data.destruct ,f)

def pldownload():
    # 下载玩家数据
    try:
        with open("save.pickle", 'rb') as f:
            return pickle.load(f)
    except FileNotFoundError:
        print("It seems that there's something wrong with your save, we'll reset your game.")
        upload(data.destruct)
        return data.destruct

