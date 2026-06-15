import datetime

def tinh_toan_benh_nhan():
    # Lấy năm hiện tại
    nam_hien_tai = datetime.datetime.now().year

    # 1. Nhập dữ liệu
    ten = input("Nhập tên bệnh nhân: ")
    nam_sinh = int(input("Nhập năm sinh: "))
    so_ngay_benh = int(input("Nhập số ngày bị bệnh: "))
    nhiet_do = float(input("Nhập nhiệt độ (°C): "))
    chi_phi_kham = float(input("Nhập chi phí khám: "))

    # 2. Kiểm tra dữ liệu hợp lệ
    if not ten.strip():
        print("Lỗi: Tên không được để trống!")
        return
    if nam_sinh < 1900 or nam_sinh > nam_hien_tai:
        print(f"Lỗi: Năm sinh phải từ 1900 đến {nam_hien_tai}!")
        return
    if so_ngay_benh < 0:
        print("Lỗi: Số ngày bị bệnh phải lớn hơn hoặc bằng 0!")
        return
    if nhiet_do < 30 or nhiet_do > 45:
        print("Lỗi: Nhiệt độ phải nằm trong khoảng 30°C đến 45°C!")
        return
    if chi_phi_kham <= 0:
        print("Lỗi: Chi phí khám phải lớn hơn 0!")
        return

    # 3. Tính toán thông tin
    tuoi = nam_hien_tai - nam_sinh
    phu_phi = chi_phi_kham * 0.10
    tong_chi_phi = chi_phi_kham + phu_phi

    # 4. Phân loại tình trạng sức khỏe
    if nhiet_do > 38 and so_ngay_benh > 3:
        tinh_trang = "Nguy hiểm"
    elif nhiet_do > 38:
        tinh_trang = "Sốt cao"
    elif nhiet_do > 37.5:
        tinh_trang = "Sốt nhẹ"
    else:
        tinh_trang = "Bình thường"

    # 5. Đánh giá mức độ ưu tiên (Nested If)
    if tinh_trang == "Nguy hiểm":
        if tuoi > 60:
            muc_do_uu_tien = "Cấp cứu"
        else:
            muc_do_uu_tien = "Ưu tiên cao"
    else:
        muc_do_uu_tien = "Bình thường"

    # 6. Đánh giá mức chi phí (Toán tử 3 ngôi)
    muc_chi_phi = "Cao" if tong_chi_phi > 500000 else "Thấp"

    # 7. In kết quả mong muốn
    print("\n--- THÔNG TIN BỆNH NHÂN ---")
    print(f"Họ và tên: {ten}")
    print(f"Tuổi: {tuoi}")
    print(f"Nhiệt độ: {nhiet_do}°C | Số ngày bệnh: {so_ngay_benh}")
    print(f"Tổng chi phí: {tong_chi_phi:,.0f} VNĐ (Phụ phí: {phu_phi:,.0f} VNĐ)")
    print(f"Tình trạng sức khỏe: {tinh_trang}")
    print(f"Mức độ ưu tiên: {muc_do_uu_tien}")
    print(f"Mức chi phí: {muc_chi_phi}")

# Chạy chương trình
if __name__ == "__main__":
    tinh_toan_benh_nhan()
