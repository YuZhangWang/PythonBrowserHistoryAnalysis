# @author: YuZhangWang
# @date: 2022-02-13 17:33:40
# @link: https://yuzhang.wang/

import os
import sqlite3
from urllib.parse import urlparse
import matplotlib.pyplot as plt

# 用于存储 网址-频次 关系的字典
DictionaryWebsite = {}

# 程序入口
if __name__ == "__main__":
    # 通过环境变量提供 Chrome History 路径，避免把个人目录写进公开仓库。
    HistoryPath = os.environ.get("CHROME_HISTORY_PATH")
    if not HistoryPath:
        raise SystemExit("请先设置 CHROME_HISTORY_PATH 环境变量。")
    Conn = sqlite3.connect(HistoryPath)

    # 得到urls表中的所有记录
    Cursor = Conn.execute("select url from urls")

    # 填充词典
    for Row in Cursor:
        # 解析url得到的网址
        Website = urlparse(Row[0]).netloc

        # 更新网址的频次
        Count = DictionaryWebsite.setdefault(Website, 0)
        DictionaryWebsite[Website] = Count + 1

    # 按频次排序
    ListHis = sorted(DictionaryWebsite.items(), key=lambda x: x[1], reverse=True)

    # 绘制饼图(前20个常用网址)
    plt.pie(
        x=[FifthValue[1] for FifthValue in ListHis[:20]],
        labels=[FifthValue[0] for FifthValue in ListHis[:20]],
        autopct="%1.2f%%",
    )
    plt.show()
