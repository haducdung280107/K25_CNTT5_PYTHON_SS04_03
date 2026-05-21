invoice=int(input("nhập số lượng hoá đơn trong ca :"))
max_bill=0
min_bill=0
for i in range(invoice):
    values_bill=int(input(f"nhập giá trị hoá đơn thứ {i+1}"))
    if i==0:
        max_bill=values_bill
        min_bill=values_bill
    else:
        if max_bill<values_bill:
                max_bill=values_bill
        if min_bill>values_bill:
                min_bill=values_bill
print(f"hoá đơn nhỏ nhất{min_bill}")
print(f"hoá đơn lớn nhất{max_bill}")