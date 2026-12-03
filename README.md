# QuanLyDiem_Python

## 1. Giới thiệu
Đây là chương trình quản lý điểm học tập sinh viên được viết bằng Python.
Chương trình giúp đọc dữ liệu, tính điểm trung bình, xếp loại và tìm sinh viên có điểm cao nhất.

## 2. Yêu cầu môi trường
- Hệ điều hành: Ubuntu/Linux
- Python 3
- Git và GitHub

## 3. Cấu trúc thư mục

QuanLyDiem_Python/
- data/sinhvien.csv
- src/main.py
- tests/test_main.py
- result/baocao.txt
- README.md
- LICENSE
- .gitignore

## 4. Định dạng dữ liệu đầu vào

File: data/sinhvien.csv

Các cột:
ma_sv, ho_ten, diem_python, diem_cSDL

Ví dụ:
SV01,Nguyen An,8.0,7.5

## 5. Chức năng chương trình
- Đọc dữ liệu sinh viên từ file CSV.
- Tính điểm trung bình.
- Xếp loại học lực.
- Tìm sinh viên có điểm trung bình cao nhất.
- Xuất báo cáo thống kê.

## 6. Cách chạy chương trình

python3 src/main.py

## 7. Cách chạy kiểm thử

python3 -m unittest discover -s tests -v

## 8. Thông tin tác giả

Họ tên: Thu Hiền
Mã sinh viên: [Điền mã sinh viên]
Lớp: [Điền tên lớp]
Du an quan ly diem sinh vien su dung Python va Git.
