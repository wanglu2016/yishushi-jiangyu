#!/bin/sh
# 把原始数据取到仓库旁边的 ../raw，字体取到 ../fonts。全部来自公开的 GitHub 仓库，约 1.7 GB
set -e
cd "$(dirname "$0")/../.."; mkdir -p raw/csv raw/huashi fonts work
g() { [ -s "$2" ] || curl -fL -o "$2" "$1"; }
M=https://media.githubusercontent.com/media; W=https://raw.githubusercontent.com
g $M/metmuseum/openaccess/master/MetObjects.csv raw/csv/met.csv
g $M/MuseumofModernArt/collection/main/Artworks.csv raw/csv/moma-artworks.csv
g $M/ClevelandMuseumArt/openaccess/master/data.csv raw/csv/cma.csv
for f in objects constituents objects_constituents published_images; do g $W/NationalGalleryOfArt/opendata/main/data/$f.csv raw/csv/nga-$f.csv; done
g $W/MuseumofModernArt/exhibitions/master/MoMAExhibitions1929to1989.csv raw/csv/moma-exh.csv
[ -d raw/mia ] || git clone --depth 1 https://github.com/artsmia/collection raw/mia
[ -d raw/daizhige ] || git clone --depth 1 --filter=blob:none --sparse https://github.com/garychowcmu/daizhigev20 raw/daizhige
(cd raw/daizhige && git sparse-checkout set 艺藏/绘画) && for f in raw/daizhige/艺藏/绘画/*.txt; do cp "$f" "raw/huashi/绘画_$(basename "$f")"; done
g $W/google/fonts/main/ofl/cactusclassicalserif/CactusClassicalSerif-Regular.ttf fonts/cactus.ttf
for w in Regular Bold; do g $W/notofonts/noto-cjk/main/Sans/SubsetOTF/SC/NotoSansSC-$w.otf fonts/sans-$w.otf; done
python3 - <<'P'
import pandas as pd
for a,b in [('met','met'),('moma-artworks','moma'),('nga-objects','nga'),('cma','cma')]: pd.read_csv(f'raw/csv/{a}.csv',dtype=str,low_memory=False).to_pickle(f'raw/{b}.pkl')
P
