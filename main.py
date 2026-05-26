heart_race = int(input("Nhập nhịp tim: "))
print ("--- EMERGENCY TRIAGE SYSTEM ---")
# Hệ thống phân loại ưu tiên
if heart_race > 120:
    print ("Priority: RED - Critical condition!. Immediate action required.")
elif heart_race > 100:
    print ("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_race < 60:
    print ("Priority: BLUE - Bradycadia. Require ultrasound.")
else:
    print ("Priority: GREEN - Stable. Please wait in the lobby.")

print ("Triage process completed.")
# LUỒNG THỰC THI TỪ TRÊN XUỐNG DƯỚI CỦA IF ELIF ELSE: KIỂM TRA DỮ LIỆU NHẬP VỚI ĐIỀU KIỆN CỦA IF, NẾU SAI
# THÌ CHẠY ELIF, SAI NỮA THÌ CHẠY ELSE
# CODE TRONG ĐỀ BÀI KHÔNG CHẠY ĐÚNG LOGIC VÌ ĐIỀU KIỆN IF > 100 ĐƯỢC ĐỂ TRƯỚC ĐIỀU KIỆN IF > 120, 135 > 100 NÊN CHẠY
# NÊN IF > 100 CHẠY TRƯỚC