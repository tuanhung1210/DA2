#!/bin/bash
# Chạy MỘT lần ở đầu chat. Dựng /home/claude/work từ các file đã upload; tự giải nén RESULTS_*.zip.
W=${DA2_WORK:-/home/claude/work}; UP=${DA2_UPLOADS:-/mnt/user-data/uploads}; mkdir -p $W/out/Data $W/out/Figures $W/out/Tables $W/state $W/_r /mnt/user-data/outputs
pip install -q --break-system-packages mlxtend ipython dill python-docx >/dev/null 2>&1
for f in $UP/*; do [ -f "$f" ] && ln -sf "$f" "$W/$(basename "$f")"; done
# DATA_*.zip (tùy chọn, nén file dữ liệu lớn): giải nén thẳng vào thư mục làm việc
for z in $UP/DATA_*.zip; do [ -f "$z" ] && unzip -qo "$z" -d $W; done
# RESULTS_<ID>.zip của task trước: giải nén, đưa mọi file trong Data/ lên thư mục làm việc (ưu tiên hơn file lẻ cùng tên)
for z in $UP/RESULTS_*.zip; do [ -f "$z" ] || continue
  id=$(basename "$z" .zip); id=${id#RESULTS_}; mkdir -p $W/_r/$id; unzip -qo "$z" -d $W/_r/$id
  [ -d $W/_r/$id/Data ] && find $W/_r/$id/Data -type f | while read f; do
    [ -e "$W/$(basename "$f")" ] && [ ! -L "$W/$(basename "$f")" ] || ln -sf "$f" "$W/$(basename "$f")"; done
  echo "Đã giải nén RESULTS_$id: Data/Tables/Figures nằm ở $W/_r/$id/"
done
python3 -c "import mlxtend,dill,IPython,sklearn,scipy,pandas,docx;print('setup OK | pandas',pandas.__version__)"
