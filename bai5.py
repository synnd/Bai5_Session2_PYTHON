

patient_name = input("Nhập họ và tên bệnh nhân (Ví dụ: Nguyễn Văn A): ").strip()

patient_age = int(input("Nhập tuổi bệnh nhân (Ví dụ: 25): "))

spo2_level = int(input("Nhập chỉ số SpO2 (%) từ 50-100 (Ví dụ: 98): "))

heart_rate = int(input("Nhập nhịp tim (nhịp/phút) (Ví dụ: 75): "))

has_insurance = input(
    "Bạn có thẻ BHYT không? "
    "(Vui lòng chỉ gõ 'yes' hoặc 'no'): ").strip().lower()
is_valid_data = True

# check dữ liệu
if patient_name == "":
    print("Lỗi: Tên bệnh nhân không được để trống")
    is_valid_data = False

if patient_age < 0:
    print("Lỗi: Tuổi không hợp lệ")
    is_valid_data = False

if spo2_level < 50 or spo2_level > 100:
    print("Lỗi: Chỉ số SpO2 không hợp lệ")
    is_valid_data = False

if heart_rate <= 0:
    print("Lỗi: Nhịp tim không hợp lệ")
    is_valid_data = False

if has_insurance != "yes" and has_insurance != "no":
    print("Lỗi: Chỉ được nhập 'yes' hoặc 'no'")
    is_valid_data = False




if is_valid_data : 
    if spo2_level < 90 or heart_rate > 120:
        triage_level = "BÁO ĐỘNG ĐỎ - CẤP CỨU KHẨN"

    elif (90 <= spo2_level <= 95) or (100 <= heart_rate <= 120):
        triage_level = "BÁO ĐỘNG VÀNG - THEO DÕI SÁT"

    else:
        triage_level = "XANH - KHÁM THƯỜNG"


    # tính vienj phí

    base_fee = 500000

    if patient_age < 6 or patient_age >= 80:
        hospital_fee = 0

    elif has_insurance == "yes":
        hospital_fee = base_fee * 0.5

    else:
        hospital_fee = base_fee

    print("\n")
    print("------------------------------------------")
    print("      PHIẾU KHÁM BỆNH ĐIỆN TỬ")
    print("------------------------------------------")

    print(f"Họ và tên bệnh nhân : {patient_name}")
    print(f"Tuổi                : {patient_age}")
    print(f"SpO2                : {spo2_level}%")
    print(f"Nhịp tim            : {heart_rate} nhịp/phút")
    print(f"Có BHYT             : {has_insurance}")

    print(f"KẾT QUẢ PHÂN LUỒNG : {triage_level}")
    print(f"Tạm ứng viện phí    : {hospital_fee} VNĐ")

    print("------------------------------------------")

# LOG HỆ THỐNG 

    print("\n-------- SYSTEM LOG --------")

    print("patient_name  =", patient_name,
        "| kiểu dữ liệu:", type(patient_name))

    print("patient_age   =", patient_age,
        "| kiểu dữ liệu:", type(patient_age))

    print("spo2_level    =", spo2_level,
        "| kiểu dữ liệu:", type(spo2_level))

    print("heart_rate    =", heart_rate,
        "| kiểu dữ liệu:", type(heart_rate))

    print("has_insurance =", has_insurance,
        "| kiểu dữ liệu:", type(has_insurance))

    print("hospital_fee  =", hospital_fee,
        "| kiểu dữ liệu:", type(hospital_fee))

    print("------------------------------------------")
