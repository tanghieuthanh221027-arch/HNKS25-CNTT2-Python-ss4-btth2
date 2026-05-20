total_revenue = 0 
high_revenue = 0 

for day in range(1 , 8):
    day_revenue = int(input(f'Nhập doanh thu ngày thứ {day} :'))

    total_revenue += day_revenue

    if day_revenue >= 5_000_000 :
        high_revenue += 1
    
avg_revenue = total_revenue / 7 

print(f'''
--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---
Tổng doanh thu cả tuần : {total_revenue} VND
Doanh thu trung bình mỗi ngày : {avg_revenue} VND
Số ngày đạt doanh thu mục tiêu (>= 5000000 VND) : {high_revenue} 
''')