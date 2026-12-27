# 怎样从头做一遍

```
sh tools/qushu.sh    # 取原始数据和字体，约 1.7 GB，放在仓库旁边的 ../raw 和 ../fonts
sh tools/zuo.sh      # 做数据、套页、裁字体、打包，中间结果在 ../work
```

要装：`pip install pandas numpy scipy opencc-python-reimplemented fonttools brotli playwright pillow`。预览图：在仓库根目录 `python3 -m http.server 8123`，再跑 `python3 tools/preview.py`；看法页的十七张备用图跑 `python3 tools/kftu.py`。

| 脚本 | 做什么 |
| --- | --- |
| `guan.py` | 五座馆的表并成一张：年代、地方、门类、怎么来的、哪年入馆 |
| `pai.py` | 排成一片地。横轴按件数拉伸，每一国的厚薄先平滑，再按年代把东西一件件填进去 |
| `jiangyu.py` | 写成页面用的数据，题目切成 219 块 |
| `xiangkan.py` | 读 `data/zuopin/`，查引用的名字在不在、年份有没有倒过来，排版 |
| `shese.py` | 颜料表 |
| `xuanhe.py`、`yufu.py` | 从《宣和画谱》电子本里逐人逐题取出来，转成简体，对照 `data/xuanhe-cun.txt` |
| `zuoci.py`、`zuoci2.py` | 数五十三部画史里的名字；数现代艺术博物馆的展览 |
| `chifu.py`、`chifu2.py` | 从尺寸说明里读出高和宽，按原大铺开 |
| `dutu.py` | “读图”里的全部数字 |
| `pages.py`、`fonts.py`、`kftu.py`、`preview.py`、`zip.py` | 套页面外壳、裁字体、拍看法备用图、拍预览、打离线包 |

## 想改内容

- 名作：`data/zuopin/1.txt` 到 `5.txt`，一行一件，写成 `短名|英文题名|年|作者|地|类|看过|说明`。“看过”用英文逗号隔开。只是看过同一路东西的，在 `jianjie.json` 里记一笔。改完跑 `xiangkan.py`。
- 颜料：`data/yanliao.txt`。改完跑 `shese.py`。
- 还对得上的旧藏：`data/xuanhe-cun.txt`。改完跑 `yufu.py`。
- 墙上的名画：`data/minghua.txt`。改完跑 `chifu2.py`。
- 每种看法的旋钮和文字：`assets/d-kanfa.js`，直接改。
- 疆域的解说：`assets/d-jywen.js`，直接改。

改了文字以后，记得再跑一遍 `fonts.py`，不然新出现的字没有字形。

页面没有用别的程序库。投影、影子、笔触在 `assets/kanfa.js`，颜料的调合在 `assets/shese.js`，拖拽缩放和解压在 `assets/site.js`。
