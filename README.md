# 艺术史疆域图

艺术史的疆域，是看见的疆域。做出来的东西多，留下来的少，收进美术馆的更少，写进书里、让人记住名字的，少之又少。这里开了八间展厅，每一间的墙是一种颜色，量的是同一件事：**什么被看见了，被谁，用什么眼光。**

**在线看：<https://wanglu2016.github.io/yishushi-jiangyu/>**　　[从墙上读出来的十四件事](https://wanglu2016.github.io/yishushi-jiangyu/dutu.html)

![疆域：九十七万件，一件一粒](assets/preview.jpg)

## 八间展厅

| 展厅&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | 看什么 |
| --- | --- |
| [疆域](https://wanglu2016.github.io/yishushi-jiangyu/) | 五座美国美术馆的975,396件藏品，一件一粒，从史前排到今天。拖动入馆年，看一百五十年里它们怎样一片一片亮起来。放大到底，每一粒都有题目，都能点开 |
| [相看](https://wanglu2016.github.io/yishushi-jiangyu/xiangkan.html) | 322件名作，谁看过谁。点一件，来路在左，去处在右。还有十三条线，比如“躺下的维纳斯”走了两千三百年 |
| [看法](https://wanglu2016.github.io/yishushi-jiangyu/kanfa.html) | 同一间屋子，用埃及、拜占庭、宋界画、佛罗伦萨、卡拉瓦乔、减笔、莫奈、立体派、蒙德里安等十七种眼光各看一遍。灭点、光、线、笔触都可以自己拧 |
| [设色](https://wanglu2016.github.io/yishushi-jiangyu/shese.html) | 给你那一年的颜料，重画一幅名画。五十六种颜料，何时有，何时绝；还可以把某一种拿掉 |
| [御府](https://wanglu2016.github.io/yishushi-jiangyu/yufu.html) | 《宣和画谱》记下的六千三百多轴画，一轴一格，每一轴都有题目和画家小传。点“靖康二年”，看还剩几轴 |
| [座次](https://wanglu2016.github.io/yishushi-jiangyu/zuoci.html) | 一千四百年的五十三部画史里，画家的名次怎样升降；纽约现代艺术博物馆六十年的展厅里，又是谁先谁后 |
| [尺幅](https://wanglu2016.github.io/yishushi-jiangyu/chifu.html) | 别的疆域图里面积是比喻，这一间是真的平方米：两万七千幅画按原大铺在地上。也可以去墙边，和名画站在一起 |
| [读图](https://wanglu2016.github.io/yishushi-jiangyu/dutu.html) | 从前面几间的数据里算出来的十四件事，和这些图读不出什么 |

![相看：乌尔比诺的维纳斯，来路和去处](assets/preview-xiangkan.jpg)

![看法：同一间屋子，凡·高的眼光](assets/preview-kanfa.jpg)

![设色：史前只有四种颜料](assets/preview-shese.jpg)

![御府：今天还对得上的四十七轴](assets/preview-yufu.jpg)

![座次：董源是慢慢升上来的](assets/preview-zuoci.jpg)

![尺幅：两万七千幅画，和一个足球场](assets/preview-chifu.jpg)

## 三种画法，一个数

把往里走的线画成什么样，世界上有三大路：收拢、平行、散开。写成算式是同一个式子：

> 画上的位置 =（原来的位置 + 倾斜 × 深度）÷（1 + **k** × 深度）

**k** 大于零，线往画里收拢，是佛罗伦萨；等于零，永远平行，是宋朝的界画；小于零，越远越宽，是拜占庭的圣像。灭点的位置正好是“倾斜除以 k”，所以 k 越来越小，灭点就越退越远，退到无穷远，再从你背后绕回来。“看法”那一间的第一个旋钮，拧的就是它。

## 读出了什么

- 美术馆越收越年轻：1870年代入馆的东西，过半已经两千三百岁；2020年代入馆的，过半不到五十五岁。
- 埃及的东西一半在1920年以前就进来了，撒哈拉以南的非洲，一半要等到1998年以后。
- 九十七万件里，画只占3%。最多的是版画和印出来的画片，三成。
- 五座馆两万七千幅画，按原大铺开是27,288平方米，不到四个足球场；最大的8%占掉了一半。
- 画越画越大：1850到1900年间中位面积0.30平方米，2000年以后2.57平方米。
- 画家不用黄金分割：一万幅西方画里，长宽比落在1.618前后百分之一的只有1.4%。
- 《宣和画谱》六千三百九十七轴，44%是花鸟，山水只有17%。题目今天还能对上的，47轴。《五牛图》《溪山行旅图》《早春图》《清明上河图》《千里江山图》，画谱里一件也查不到。
- 张僧繇在唐朝排第一，南宋以后不进前二十；黄公望在元朝的书里排第三十二，清朝后期坐到第一。

算法在 [`tools/dutu.py`](tools/dutu.py)。

## 怎么用

- 链接会记住你看到的地方，可以直接发给别人：`index.html#y=1917`（入馆年）、`index.html#d=Cesnola`（一位捐赠人）、`xiangkan.html#w=奥林匹亚`（一件作品）、`kanfa.html#s=宋界画`（一种看法）、`shese.html#p=wave&y=1700`（一幅画、一个年份）、`yufu.html#p=范宽`、`zuoci.html#p=董源`。
- 疆域、尺幅两间放大以后，图像由你的浏览器当场向博物馆取，要联网；取不到时只见颜色和题目。
- 看法要用较新的浏览器（WebGL2）；打不开的，会换成事先拍好的十七张图，只是拧不动。

## 下载

- [离线版（zip）](https://github.com/wanglu2016/yishushi-jiangyu/raw/main/download/yishushi-jiangyu-site.zip)：解压后双击 `index.html`，不用联网，题目、颜色、画法都在，只少了向博物馆取的图。
- 数据表：[322件名作与它们看过谁](https://github.com/wanglu2016/yishushi-jiangyu/raw/main/data/mingzuo.csv)，[宣和画谱逐轴](https://github.com/wanglu2016/yishushi-jiangyu/raw/main/data/xuanhe.csv)，[五十三部画史里的名字](https://github.com/wanglu2016/yishushi-jiangyu/raw/main/data/zuoci.csv)，[两万七千幅画的尺寸](https://github.com/wanglu2016/yishushi-jiangyu/raw/main/data/chifu.csv)，[颜料](https://github.com/wanglu2016/yishushi-jiangyu/raw/main/data/yanliao.txt)。

## 用的时候请当心

- **“疆域”是五座美国美术馆的库房，不是全世界，也不是艺术史的公论。** 北美占了三分之一，道理就在这里。
- **名作、连线、颜料表、“还对得上的”清单和说明文字，由 AI（Claude）挑选和撰写，没有逐条请专家核对。** 会有错，也一定有偏心。
- **“相看”里只有104条线有据可查，其余142条**画成虚线，只说明后来的人接触过同一路的东西。
- **归国、归类由程序按馆方字段判断。** 只知道大概年代的东西，在那段时间里随手放了一处。
- **“座次”数的是名字出现的次数，不是好坏。** 苏轼、米芾排得高，多半是因为他们爱评画。
- **“看法”不是哪一幅画的复制**，是拿同一间屋子去试各家的规矩。“设色”只问那一年的调色盘够不够用。
- **名画的尺寸**由 AI 凭所知填写，可能差一两厘米。

发现错误请开 [issue](https://github.com/wanglu2016/yishushi-jiangyu/issues)，或直接改 `data/` 里的底本。

## 数据来源与许可

| 内容 | 来源 | 许可 |
| --- | --- | --- |
| 大都会艺术博物馆藏品 | [metmuseum/openaccess](https://github.com/metmuseum/openaccess) | CC0 |
| 现代艺术博物馆藏品、1929–1989年展览 | [MuseumofModernArt/collection](https://github.com/MuseumofModernArt/collection)、[exhibitions](https://github.com/MuseumofModernArt/exhibitions) | CC0 |
| 美国国家美术馆藏品 | [NationalGalleryOfArt/opendata](https://github.com/NationalGalleryOfArt/opendata) | CC0 |
| 克利夫兰艺术博物馆藏品 | [ClevelandMuseumArt/openaccess](https://github.com/ClevelandMuseumArt/openaccess) | CC0 |
| 明尼阿波利斯艺术博物馆藏品 | [artsmia/collection](https://github.com/artsmia/collection) | CC0 |
| 《宣和画谱》等画史原文 | [garychowcmu/daizhigev20](https://github.com/garychowcmu/daizhigev20) | 古籍原文属公有领域 |
| `assets/tu/` 里的十四幅画 | 美国国家美术馆、克利夫兰艺术博物馆（CC0），明尼阿波利斯艺术博物馆（公有领域） | 见左 |
| 名作、连线、颜料、说明文字 | 本项目 | CC BY 4.0 |
| 字体 | [Cactus Classical Serif 仿明体](https://github.com/MoonlitOwen/CactusSerif)、[思源黑体](https://github.com/notofonts/noto-cjk)，按用字裁剪 | SIL OFL 1.1 |
| 代码 | 本项目，没有用别的程序库 | MIT |

数据在2026年12月下旬取。

## 目录

```
index.html xiangkan.html kanfa.html shese.html yufu.html zuoci.html chifu.html dutu.html
assets/          脚本、样式、数据、字体；assets/cang/ 是一百万条题目，切成219块
data/            底本（zuopin/、yanliao.txt、minghua.txt、xuanhe-*.txt）和各张数据表
tools/           从取数到排版到打包的全部脚本，见 tools/README.md
download/        离线版
```

本地运行：双击 `index.html`，或 `python3 -m http.server` 后打开 <http://localhost:8000>。

## 同一套的别的图

[人类知识](https://github.com/wanglu2016/zhishi-jiangyu)　[历史学](https://github.com/wanglu2016/lishixue-jiangyu)　[文学](https://github.com/wanglu2016/wenxue-jiangyu)　[哲学](https://github.com/wanglu2016/zhexue-jiangyu)　[佛教](https://github.com/wanglu2016/fojiao-jiangyu)　[宗教学](https://github.com/wanglu2016/zongjiaoxue-jiangyu)　[人类学](https://github.com/wanglu2016/renleixue-jiangyu)　[社会学](https://github.com/wanglu2016/shehuixue-jiangyu)　[心理学](https://github.com/wanglu2016/xinlixue-jiangyu)　[经济学](https://github.com/wanglu2016/jingjixue-jiangyu)　[政治学](https://github.com/wanglu2016/zhengzhixue-jiangyu)　[法学](https://github.com/wanglu2016/faxue-jiangyu)　[教育学](https://github.com/wanglu2016/jiaoyuxue-jiangyu)　[数学](https://github.com/wanglu2016/shuxue-jiangyu)　[物理学](https://github.com/wanglu2016/wulixue-jiangyu)　[统计学](https://github.com/wanglu2016/tongjixue-jiangyu)　[生物学](https://github.com/wanglu2016/shengwuxue-jiangyu)　[医学](https://github.com/wanglu2016/yixue-jiangyu)
