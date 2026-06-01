# Nhap chuoi tu ban phim
chuoi = input("Nhap chuoi cua ban: ")

# Tach chuoi thanh danh sach tu
danh_sach_tu = chuoi.split()

# Dem so tu
so_tu = len(danh_sach_tu)
print(f"So tu trong chuoi: {so_tu}")

# Liet ke tu dai hon 5 ky tu
tu_dai_hon_5 = [tu for tu in danh_sach_tu if len(tu) > 5]

print("Cac tu dai hon 5 ky tu:")
for tu in tu_dai_hon_5:
    print(f"- {tu}")
