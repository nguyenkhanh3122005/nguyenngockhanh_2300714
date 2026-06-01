#!/bin/bash

# Duong dan den file doanhso.csv
FILE_PATH="/$root/$USER/nguyenngockhanh_2300714/Sanpham/Doanh_thu/doanhso.csv"

# Tinh tong cot doanh thu (bo qua dong header)
TONG_DOANH_THU=$(awk -F',' 'NR>1 {sum += $4} END {print sum}' "$FILE_PATH")

# In ket qua
echo "Tong doanh thu la: $tong VND"

