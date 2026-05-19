print(" --- BLOOD DONOR SCREENING SYSTEM --- ")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))
# Hệ thống kiểm tra điều kiện hiến máu
if donor_age >= 18 or donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")
# Đoạn code trên lỗi do dùng or vì khi dùng or chỉ cần 1 điều kiện thỏa mãn là đủ điều kiện hiến máu còn khi sử dụng and thì phải đạt đủ 2 điều kiện mới được hiến máu
# Fix
print(" --- BLOOD DONOR SCREENING SYSTEM --- ")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))
# Hệ thống kiểm tra điều kiện hiến máu
if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")