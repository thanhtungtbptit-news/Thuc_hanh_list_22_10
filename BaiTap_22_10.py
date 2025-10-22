
a=float(input("Nhập số điện tiêu thụ trong tháng: "))
if 0<a<=50 :
    print("Tổng tiền trong tháng : ",a*1800)
elif 51<=a<=100 :
    print("Tổng tiền trong tháng : ",(a-50)*2000+50*1800)
elif a>100 :
    print("Tổng tiền trong tháng : ",(a-100)*2500+(50*1800)+(50*2000))