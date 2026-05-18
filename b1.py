
# print(" --- EMERGENCY TRIAGE SYSTEM --- ")
# heart_rate = int(input("Enter patient's heart rate (bpm): "))

# # Hệ thống phân loại ưu tiên
# if heart_rate > 100:
#     print("Priority: YELLOW - Abnormal. Monitor closely.")
# elif heart_rate < 120:
#     print("Priority: RED - Critical condition! Immediate action required.")
# elif heart_rate < 60:
#     print("Priority: BLUE - Bradycardia. Require ultrasound.")
# else:
#     print("Priority: GREEN - Stable. Please wait in the lobby.")

# print("Triage process completed.")


# sau khi test case với nhịp tim lá 135 hệ thống chỉ báo vàng điều gây lỗi rất lớn , bài bj sau một lỗi logic khá hớn khi sai dấu , đề yêu cầu trên 120 thì báo lỗi đỏ nhưng trong code lại
# làm là < 120 
# Luồng hoạt động là , nếu nhịp tim lớn hơn 100 báo vàng , nhịp tim nhỏ hơn 120 báo đỏ , nhỏ hơn 60 báo xanh dương cuối cùng là trong khoảng 60-100 là xanh lá 
# nguyên nhân bị sai báo red là do sai dấu ở điều kiện , và vì 135 cũng lớn hơn 100 nên bị trongd điều kiện lớn hơn 120 mà 120 ở sau nên sẽ hiện vàng 

# sửa code
print(" --- EMERGENCY TRIAGE SYSTEM --- ")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

# Hệ thống phân loại ưu tiên
if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")