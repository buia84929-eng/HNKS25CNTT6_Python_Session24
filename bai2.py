print (" --- HỆ THỐNG NHẬP CHI SỐ SINH TON --- ")
name_patient = input ("Nhập tên bệnh nhân : ")
weight = input ("Nhập cân nặng bệnh nhân : ")

print (" --- KIỂM TRA DỮ LIỆU LƯU TRỮ --- ")
print ("Bệnh nhân : " , name_patient)
print ("Cân nặng dã nhập : ", weight)

# Trưong nhom IT viet them dong nay de kiểm tra dữ Liệu của cân nang
print ("CẢNH BÁO - Kiểu dữ liệu dang lưu là : ", type(weight))

# Giải thích đặc điểm của hàm input() trong Python
# Do không truyền kiểu dữ liệu cho cân nặng nên python tự hiểu là kiểu dữ liệu string (kiểu dữ liệu chuỗi)
# Sửa lỗi 
print (" --- HỆ THỐNG NHẬP CHI SỐ SINH TON --- ")
name_patient = input ("Nhập tên bệnh nhân : ")
weight = float (input ("Nhập cân nặng bệnh nhân : "))

print (" --- KIỂM TRA DỮ LIỆU LƯU TRỮ --- ")
print ("Bệnh nhân : " , name_patient)
print ("Cân nặng dã nhập : ", weight)

# Trưong nhom IT viet them dong nay de kiểm tra dữ Liệu của cân nang
print ("CẢNH BÁO - Kiểu dữ liệu dang lưu là : ", type(weight))


