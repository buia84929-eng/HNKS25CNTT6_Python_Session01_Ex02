# print (" --- HỆ THỐNG NHẬP CHI SỐ SINH TON --- ")
# name_patient = input ("Nhập tên bệnh nhân : ")
# weight = input ("Nhập cân nặng bệnh nhân : ")

# print (" --- KIỂM TRA DỮ LIỆU LƯU TRỮ --- ")
# print ("Bệnh nhân : " , name_patient)
# print ("Cân nặng dã nhập : " , weight)

# # Trường nhóm IT viết thêm dòng này dể kiểm tra dữ liệu của cân nặng
# print ("CẢNH BÁO - Kiểu dữ Liệu dang lưu là : ", type(weight))

# (1) Phân tích lỗi
# - Dò luồng thực thi : Nhập tên bệnh nhân, nhập cân nặng bệnh nhân, kiểm tra dữ liệu nhập 
# - Đặc điểm của hàm input : luôn trả về dữ liệu kiểu str kể cả khi người dùng nhập số
# - Nguyên nhân gây lỗi : chỉ nhận dữ liệu từ input nhưng lại không ép kiểu dữ liệu sang float 

# (2) Sửa lỗi

print (" --- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN --- ")
name_patient = input ("Nhập tên bệnh nhân : ")
weight = float(input ("Nhập cân nặng bệnh nhân : "))

print (" --- KIỂM TRA DỮ LIỆU LƯU TRỮ --- ")
print ("Bệnh nhân : " , name_patient)
print ("Cân nặng dã nhập : " , weight)

# Trường nhóm IT viết thêm dòng này dể kiểm tra dữ liệu của cân nặng
print ("CẢNH BÁO - Kiểu dữ Liệu dang lưu là : ", type(weight))

