print("--- EMERGENCY TRIAGE SYSTEM ---")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

# Phân loại lại ưu tiên
if heart_rate > 120:
    # Xét trường hợp nguy hiểm nhất (cao nhất) đầu tiên
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate > 100:
    # Nếu không > 120, nhưng vẫn > 100 (tức là từ 101 đến 120) thì vào đây
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate < 60:
    # Xét các trường hợp nhịp tim chậm
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    # Tất cả các trường hợp còn lại (từ 60 đến 100)
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")