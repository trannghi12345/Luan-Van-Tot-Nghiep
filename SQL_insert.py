# import pandas as pd
# from sqlalchemy import create_engine

# # Cấu hình kết nối và file dữ liệu
# excel_file = 'users.xlsx'  # Đường dẫn tới file Excel của bạn
# server = 'LAPTOP-M7JP18Q0\SQLEXPRESS'
# database = 'Recommend_Outfits'  # Tên cơ sở dữ liệu trong SQL Server
# username = 'sa'  # Tên tài khoản SQL Server
# password = 'trannghi12345'  # Mật khẩu tài khoản SQL Server
# table_name = 'users'  # Tên bảng bạn muốn chèn dữ liệu vào

# # Đọc dữ liệu từ file Excel
# df = pd.read_excel(excel_file)

# # Tạo chuỗi kết nối tới SQL Server
# connection_string = (
#     f"mssql+pyodbc://{username}:{password}@{server}/{database}"
#     "?driver=ODBC+Driver+17+for+SQL+Server"
# )
# engine = create_engine(connection_string)

# try:
#     # Chèn dữ liệu từ DataFrame vào SQL Server
#     with engine.connect() as connection:
#         # Ghi dữ liệu vào bảng, nếu bảng không tồn tại sẽ tự động tạo mới
#         df.to_sql(table_name, con=connection, if_exists='replace', index=False)
#     print("Dữ liệu đã được chèn thành công vào SQL Server.")
# except Exception as e:
#     print("Lỗi khi kết nối hoặc chèn dữ liệu:", e)

#loi font chu nha 
import itertools
import string

# Tạo danh sách 36 ký tự gồm chữ cái và số
chars = string.ascii_uppercase + string.digits

# Lấy tất cả các chỉnh hợp của 2 ký tự
combinations = ['NGUYEN VAN ' + ''.join(comb) for comb in itertools.product(chars, repeat=2)]

index = -1
# Lưu các kết quả này vào file SQL
with open('insert_statements.sql', 'w') as file:
    for name in combinations:
        index += 1
        file.write(f"UPDATE users SET fullname = '{name}' WHERE fullname IS NULL and user_id = {index};\n")
