day = 0
tong_doanh_thu = 0
for i in range(1,8):
    doanh_thu = int(input(f"Nhập doanh thu ngày {i}:"))
    if doanh_thu >=5000000:
        day+=1

    tong_doanh_thu += doanh_thu 


print("-- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
print(f"Tổng doanh thu cả tuần: {tong_doanh_thu} VNĐ")
print(f"Doanh thu trung bình mỗi ngày: {round(tong_doanh_thu/7,2)} VNĐ ")
print(f"Số ngày đạt doanh thu mục tiêu (>=5,000,000 VNĐ): {day} ngày")