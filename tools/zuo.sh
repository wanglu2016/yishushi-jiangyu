#!/bin/sh
# 从原始数据做到离线包。先跑 qushu.sh
set -e
cd "$(dirname "$0")/.."; P=python3
$P tools/guan.py; $P tools/pai.py; $P tools/jiangyu.py            # 疆域
$P tools/xiangkan.py; $P tools/shese.py; $P tools/yufu.py         # 相看、设色、御府
$P tools/zuoci.py ../raw/huashi ../work/zuoci.json; $P tools/zuoci2.py   # 座次
$P tools/chifu.py; $P tools/chifu2.py                             # 尺幅
$P tools/dutu.py; $P tools/pages.py; $P tools/fonts.py; $P tools/zip.py
