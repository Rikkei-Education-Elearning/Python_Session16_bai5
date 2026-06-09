er_patients = [
    "ER01|Nguyen Van Quan|HR:115|TEMP:39.5",
    "ER02|Tran Thi Binh|HR:80|TEMP:37.0",
    "ER03|Le Van Cuong|HR:130|TEMP:38.2"
]

def find_patient_index(patients, er_id):
    """Tìm vị trí bệnh nhân theo mã ER (Không phân biệt hoa thường)"""
    target_id = er_id.strip().upper()
    for index, patient in enumerate(patients):
        if patient.split("|")[0] == target_id:
            return index
    return -1

def extract_vital_value(vital_string):
    """Tách và lấy giá trị số từ chuỗi sinh hiệu (Ví dụ: 'HR:115' -> 115.0)"""
    return float(vital_string.split(":")[1])

def display_dashboard(patients):
    """Chức năng 1: Bảng theo dõi bệnh nhân"""
    if not patients:
        print("\nKhoa cấp cứu hiện đang trống.")
        return
    print("\n--- BẢNG THEO DÕI CA CẤP CỨU ------------------------------------")
    for i, patient in enumerate(patients, 1):
        er_id, name, hr_str, temp_str = patient.split("|")
        hr_val = int(extract_vital_value(hr_str))
        temp_val = extract_vital_value(temp_str)
        print(f"{i}. [{er_id}] {name:<15} | Nhịp tim: {hr_val:<3} bpm | Nhiệt độ: {temp_val:.1f} °C")
    print("-----------------------------------------------------------------")

def admit_patient(patients):
    """Chức năng 2: Tiếp nhận ca cấp cứu mới"""
    print("\n--- TIẾP NHẬN CA CẤP CỨU MỚI ---")
    
    er_id = input("Nhập mã ER: ").strip().upper()
    if not er_id:
        print("\nMã ER không được để trống!")
        return
    if find_patient_index(patients, er_id) != -1:
        print("\nMã ca cấp cứu đã tồn tại!")
        return

    name = input("Nhập tên bệnh nhân: ").strip()
    if not name:
        print("\nTên bệnh nhân không được để trống!")
        return
    name = " ".join(name.split()).title()

    hr_input = input("Nhập nhịp tim HR: ").strip()
    if not hr_input.replace(".", "", 1).isdigit() or float(hr_input) <= 0:
        print("\nSinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
        return
    
    temp_input = input("Nhập nhiệt độ TEMP: ").strip()
    if not temp_input.replace(".", "", 1).isdigit() or float(temp_input) < 36.5:
        print("\nSinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
        return

    new_patient = f"{er_id}|{name}|HR:{hr_input}|TEMP:{temp_input}"
    patients.append(new_patient)
    print("\nTiếp nhận ca cấp cứu mới thành công!")
    print("Sau khi chuẩn hóa, dữ liệu được lưu là:")
    print(new_patient)

def update_vitals(patients):
    """Chức năng 3: Cập nhật lại sinh hiệu"""
    print("\n--- CẬP NHẬT LẠI SINH HIỆU ---")
    er_id = input("Nhập mã ER cần cập nhật: ").strip()
    
    index = find_patient_index(patients, er_id)
    if index == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return
        
    info = patients[index].split("|")
    print(f"Tìm thấy bệnh nhân: {info[1]}")
    print(f"Sinh hiệu hiện tại: {info[2]} | {info[3]}")
    print("Bạn muốn cập nhật:\n1. Nhịp tim HR\n2. Nhiệt độ TEMP")
    
    choice = input("Chọn loại sinh hiệu: ").strip()
    if choice == "1":
        new_hr = input("Nhập nhịp tim mới: ").strip()
        if not new_hr.isdigit() or int(new_hr) <= 0:
            print("\nSinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
            return
        info[2] = f"HR:{new_hr}"
        print("\nCập nhật nhịp tim thành công!")
    elif choice == "2":
        new_temp = input("Nhập nhiệt độ mới: ").strip()
        if not new_temp.replace(".", "", 1).isdigit() or float(new_temp) < 36.5:
            print("\nSinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
            return
        info[3] = f"TEMP:{new_temp}"
        print("\nCập nhật nhiệt độ thành công!")
    else:
        print("\nLựa chọn không hợp lệ. Vui lòng chọn 1 hoặc 2!")
        return

    patients[index] = "|".join(info)

def trigger_red_alert(patients):
    """Chức năng 4: BÁO ĐỘNG ĐỎ Lọc bệnh nhân nguy kịch"""
    if not patients:
        print("\nKhoa cấp cứu hiện đang trống.")
        return
        
    critical_count = 0
    alert_list = []
    
    for patient in patients:
        er_id, name, hr_str, temp_str = patient.split("|")
        hr_val = extract_vital_value(hr_str)
        temp_val = extract_vital_value(temp_str)
        
        if hr_val > 100 or temp_val >= 39.0:
            critical_count += 1
            alert_list.append(f"{critical_count}. [{er_id}] {name:<15} | HR: {int(hr_val)} bpm | TEMP: {temp_val:.1f} °C | CẦN XỬ LÝ KHẨN CẤP")
            
    if critical_count > 0:
        print("\n!!! BÁO ĐỘNG ĐỎ - DANH SÁCH BỆNH NHÂN NGUY KỊCH !!!")
        for alert in alert_list:
            print(alert)
        print("-----------------------------------------------------")
        print(f"Tổng số ca nguy kịch: {critical_count}")
    else:
        print("\n--- KIỂM TRA BÁO ĐỘNG ĐỎ ---")
        print("Không có bệnh nhân nguy kịch tại thời điểm hiện tại.")

def discharge_patient(patients):
    """Chức năng 5: Xuất viện / Chuyển khoa"""
    print("\n--- XUẤT VIỆN / CHUYỂN KHOA ---")
    er_id = input("Nhập mã ER cần xóa khỏi hệ thống: ").strip()
    if not er_id:
        print("Mã ER không được để trống!")
        return
        
    index = find_patient_index(patients, er_id)
    if index == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return
        
    removed_patient = patients.pop(index)
    patient_name = removed_patient.split("|")[1]
    print(f"Đã chuyển khoa thành công cho bệnh nhân {patient_name}!")

def main():
    """Hàm chạy chương trình chính điều hướng vòng lặp Menu"""
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ CẤP CỨU RIKKEI ER =====")
        print("1. Bảng theo dõi bệnh nhân")
        print("2. Tiếp nhận ca cấp cứu mới")
        print("3. Cập nhật lại sinh hiệu")
        print("4. BÁO ĐỘNG ĐỎ Lọc bệnh nhân nguy kịch")
        print("5. Xuất viện / Chuyển khoa")
        print("6. Thoát chương trình")
        print("=================================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()
        
        if choice == "1":
            display_dashboard(er_patients)
        elif choice == "2":
            admit_patient(er_patients)
        elif choice == "3":
            update_vitals(er_patients)
        elif choice == "4":
            trigger_red_alert(er_patients)
        elif choice == "5":
            discharge_patient(er_patients)
        elif choice == "6":
            print("\nKết thúc ca trực. Chúc các y bác sĩ một ngày tốt lành!")
            break
        else:
            print("\nLựa chọn không hợp lệ, vui lòng chọn từ 1 đến 6!")

if __name__ == "__main__":
    main()