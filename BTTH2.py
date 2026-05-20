tong_doanh_thu = 0
ngay_dat_muc_tieu = 0

for i in range(1, 8):
    thu_nhap = int(input(f"Nhập doanh thu Ngày {i}: "))
    tong_doanh_thu += thu_nhap
    avg = tong_doanh_thu / 7

    if thu_nhap > 5000000:
        ngay_dat_muc_tieu += 1

print("--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
print(f"Tổng doanh thu cả tuần là: {tong_doanh_thu} VND")
print(f"Doanh thu trung bình mỗi ngày: {avg} VND")
print(f"Số ngày doanh thu mục tiêu (>= 5000000 VND): {ngay_dat_muc_tieu} ngày")
