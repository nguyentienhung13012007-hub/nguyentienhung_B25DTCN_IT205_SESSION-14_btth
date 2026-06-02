grade_book = [
    {"stt":1,"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"stt":2,"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

def display_grades():
    print('                             ---Bảng điểm học sinh---')
    print(f"{'STT':<5} | {'Mã SV':<10} | {'Tên học sinh':<20} | {'Toán':<10} | {'Anh':<10} | {'ĐTB':<10}")
    print("-"*70)

    for i in grade_book:
        dtb = (i['info'][0] + i['info'][1]) / 2

        print(f"{i['stt']:<5} | {i['id']:<10} |{i['name']:<20} |{i['info'][0]:<10} | {i['info'][1]:<10} |{dtb:<10.2f}")
        print("-"*70)

def add_student(book):
    while True:
        new_id = input("Nhập mã sinh viên mới: ").strip().upper()

        exist = False

        for i in book:
            if i["id"].strip().upper() == new_id:
                print("Mã sinh viên đã tồn tại! Vui lòng nhập mã khác.")
                exist = True
                break

        if not exist:
            break

    new_name = input("Nhập tên sinh viên mới: ")
    new_math = float(input("Nhập điểm Toán: "))
    new_english = float(input("Nhập điểm Anh: "))

    book.append({
        "stt": book[len(book)-1]["stt"]+1,
        "id": new_id,
        "name": new_name,
        "info": (new_math, new_english)
    })

    print("Đã thêm thành công!")
                
def update_scores(book):
    
    while True:
        check=False
        input_id =input('nhập id cần cập ').strip().upper()
        for i in book:
            
                if i["id"].upper()== input_id:
                    new_match=float(input('nhập điểm toán'))
                    new_english=float(input('nhập điểm anh'))
                
                    i["info"]=(new_match,new_english)
    
                    check=True
                    print('đã cập nhật thành công !')
                    break
        if check:
            break
        else:
            print('không tìm thấy mã sinh viên ')
            
def delete_student(book):
    while True:
        input_id=input('nhập mã sv cần xóa')
        check=False
        for i in book:
            if i["id"].upper()==input_id.strip().upper():
                book.remove(i)
                check=True
                print('đã xóa hồ sơ sinh viên khỏi hệ thống')
                break
        if check:
            break
        else:
            print('không tìm thấy sinh viên')
            
while True:
    choice=input('''
                 === HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
1. Xem bảng điểm học sinh
2. Thêm hồ sơ học sinh mới
3. Cập nhật điểm số
4. Xóa hồ sơ học sinh
5. Thoát chương trình
================================
Chọn chức năng (1-5):
                 ''')
    match choice:
        case '1':
            display_grades()
        case '2':
            add_student(grade_book)
        case '3':
            update_scores(grade_book)
        case '4':
            delete_student(grade_book)
        case '5':
            print('thoát')
            break
        case _:
            print("lựa chọn không hợp lệ ")