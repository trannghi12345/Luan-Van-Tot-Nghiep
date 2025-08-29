import pyodbc
def connect():
    conn = pyodbc.connect(
        "Driver=ODBC Driver 17 for SQL Server;"
        r"Server=LAPTOP-M7JP18Q0\SQLEXPRESS;"
        "Database=Recommend_Outfits;"
        "Trusted_Connection=Yes;",
        timeout=30  # 30-second timeout
        
    )

    return conn



def select(pr_id):
    sql_select = f"SELECT * FROM product_info WHERE item_id = {pr_id}"  # Use f-string for safer interpolation
    return sql_select

def select_user(username_i):
    # Sử dụng một f-string duy nhất để chèn biến vào chuỗi
    sql_select = f"SELECT * FROM users WHERE username = '{username_i}'"
    return sql_select

def select_user_id(user_id):
    # Sử dụng một f-string duy nhất để chèn biến vào chuỗi
    sql_select = f"SELECT * FROM users WHERE user_id = '{user_id}'"
    return sql_select


def select_rated_user_by_item(pro_i):
    sql_select = f"SELECT * FROM ratings WHERE item_id = {pro_i}"
    return sql_select

def insert_user(username, password, fullname):
    sql_insert = f"INSERT INTO users (user_id, username, passwd, fullname) SELECT COALESCE(MAX(user_id), 0) + 1, '{username}', '{password}', '{fullname}' from users;"
    return sql_insert

def select_rated_user(user_id):
    sql_select = f"SELECT user_id FROM ratings WHERE user_id = {user_id}"
    return sql_select

def average_rating(item_id):
    avg = f"SELECT AVG(CAST(rate AS FLOAT)) AS avg_rating FROM ratings WHERE item_id = {item_id};"
    return avg


# def average_rating(item_id):
#     conn = connect()
# # ist = conn.execute(select(1188)).fetchone()
# # print(list)
#     sql_select = f"SELECT * FROM ratings WHERE item_id = {item_id}"


def insert__update_rating(user_id, item_id, rating,flag):
    if flag == 0:
        sql_insert = f"INSERT INTO ratings (item_id, user_id, rate) VALUES ({item_id}, {user_id}, {rating})"
        return sql_insert
    else:
        sql_update = f"UPDATE ratings SET rate = {rating} WHERE item_id = {item_id} AND user_id = {user_id}"
        return sql_update

def select_product_by_name(input_key): 
    sql_select = f"SELECT * FROM product_info WHERE pro_name LIKE N'%{input_key}%'"
    return sql_select


def execute_query_fetchall(query):
    with connect() as conn:
        cursor = conn.cursor()
        cursor.execute(query)
        results = cursor.fetchall()
        cursor.close()  # Đóng cursor
    return results



def execute_query_fetchone(query):
    with connect() as conn:
        cursor = conn.cursor()
        cursor.execute(query)
        results = cursor.fetchone()
        cursor.close()  # Đóng cursor
    return results



def select_rate(item_id, user_id):
    sql_select = f"SELECT rate FROM ratings WHERE item_id = {item_id} AND user_id = {user_id}"
    return sql_select


def sort_rating_by_user_id():
    sql_sort = "SELECT * FROM ratings ORDER BY user_id ASC"
    return sql_sort
# list = execute_query_fetchone(select(1188))
# conn = connect()
# ist = conn.execute(select(1188)).fetchone()
# print(list)
             