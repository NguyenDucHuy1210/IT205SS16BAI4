patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]

def display_records():
    global patient_records
    print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
    for index, item in enumerate(patient_records, 1):
        patient = item.split("-")
        print(f"{index}. [{patient[0]}] Tên: {patient[1]} | Năm sinh: {patient[2]} | Chuẩn đoán: {patient[3]}")


def add_patient():
    global patient_records
    while True:
        id = input("Mã bệnh nhân: ").strip().upper()
        if len(id) == 0:
            print("Mã bệnh nhân không được để trống!")
            continue
        else:
            for item in patient_records:
                if item[0] == id:
                    print("Mã bệnh nhân đã tồn tại!")
                    continue
        break
    while True:
        name = input("Nhập tên bệnh nhân: ").strip().title()
        if len(name) == 0:
            print("Tên bệnh nhân không được để trống!")
            continue
        name.replace("-"," ")
        break
    while True:
        year = input("Nhập năm sinh: ").strip()
        if year.isdigit() and int(year) >= 1900:
            break
        else: print("Năm sinh không hợp lệ, vui lòng nhập lại!")
    while True:
        sick = input("Nhập chẩn đoán bệnh: ").strip().capitalize()
        if len(sick) == 0:
            print("chẩn đoán bệnh không được để trống!")
            continue
        break
    sick.replace("-"," ")
    text = f"{id}-{name}-{year}-{sick}"
    patient_records.append(text)
    print("Thêm hồ sơ bệnh nhân thành công!")


def update_diagnosis():
    global patient_records
    print("--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")
    while True:
        id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()
        if len(id) == 0:
            print("Mã bệnh nhân không được để trống!")
            return
        break
    for index, item in enumerate(patient_records):
        patient = item.split("-")
        if patient[0] == id:         
            print(f"""
Tìm thấy bệnh nhân: {patient[1]}
Chẩn đoán hiện tại: {patient[3]}
""")
            while True:
                sick = input("Nhập chẩn đoán mới: ").strip().capitalize()
                if len(sick) == 0:
                    print("chẩn đoán bệnh không được để trống!")
                    continue
                break
            sick = sick.replace("-"," ")
            text = f"{patient[0]}-{patient[1]}-{patient[2]}-{sick}"
            patient_records[index] = text
            print("Cập nhật chẩn đoán thành công!")    
            return
    print(f"Không tìm thấy bệnh nhân mang mã {id}!")


def generate_age_report(records):
    age = 2026 - int(records)
    if age > 60:
        return 1
    elif age >= 16:
        return 2
    else:
        return 3

def report_categorized():
    global patient_records
    count_1 = 0
    count_2 = 0
    count_3 = 0
    for item in patient_records:
        patient = item.split("-")
        if generate_age_report(patient[2]) == 1: 
            count_1 += 1
        elif generate_age_report(patient[2]) == 2: 
            count_2 += 1
        else: 
            count_3 += 1
    print(f"""
--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---
Trẻ em: {count_3} bệnh nhân
Trưởng thành: {count_2} bệnh nhân
Người cao tuổi: {count_1} bệnh nhân
--------------------------------------
""")





while True:
    print("""
===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====
1. Xem danh sách hồ sơ bệnh án
2. Thêm hồ sơ bệnh nhân mới
3. Cập nhật chẩn đoán theo Mã BN
4. Báo cáo phân loại theo độ tuổi
5. Thoát chương trình
================================================== """)
    while True:
        try:
            choice = int(input("Chọn chức năng (1-5): "))
            if choice >= 1 and choice <= 5:
                break
            else:
                print("Chọn từ 1 - 5")
        except ValueError:
            print("Chọn từ 1 - 5")
    match choice:
        case 1:
            display_records()
        case 2:
            add_patient()
        case 3:
            update_diagnosis()
        case 4:
            report_categorized()
        case 5:
            break