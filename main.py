import pandas as pd
def readfile():
    data = []
    with open("data.dat","r",encoding="utf-8") as f:
        content = f.read().split("\n")
        for c in content:
            line = c.replace("{","").replace("}","").split(",")
            row = {}
            for l in line:
                key,value = l.split(":")
                row[key]=value
            data.append(row)
    return data
def makeCSV(data):
    # DataFrameを作成
    df = pd.DataFrame(data)
    df = df.fillna(0).astype(int)
    df.insert(0, 'index', range(1, len(df) + 1))
    name = input("ファイル名 : ")
    # CSVとして保存
    df.to_csv(f'{name}.csv', index=False, encoding='utf-8-sig')

def main():
    print("Hello, Python world!")
    data = readfile()
    makeCSV(data)

if __name__ == "__main__":
    main()
