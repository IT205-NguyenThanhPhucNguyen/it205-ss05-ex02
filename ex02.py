branch_court = int(input("Nhập số lượng chi nhánh: "))
class_court = int(input("Nhập số lượng lớp trong mỗi chi nhánh: "))
total_each_branch = 0
total_students = 0

for branch in range (1, branch_court + 1):
    print (f"Chi nhánh {branch}")
    total_each_branch = 0
    for classroom in range (1, class_court + 1):
        student_num = int(input(f"Nhập số lượng học viên lớp {classroom} trong chi nhánh {branch}: "))
        total_each_branch += student_num
        total_students += student_num

    print (f"Chi nhánh {branch} đúng là {total_each_branch} học viên")
    print (f"==> Hệ thống hiển thị {total_students} học viên")
    print ()

