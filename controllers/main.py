from fastapi import FastAPI, Form, HTTPException
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, RedirectResponse, JSONResponse
from fastapi import Request
from fastapi.security import OAuth2PasswordBearer
from fastapi.staticfiles import StaticFiles
from starlette.status import HTTP_401_UNAUTHORIZED
from fastapi.middleware.cors import CORSMiddleware
# import jwt
from datetime import datetime, timedelta
from pydantic import BaseModel
from models import sql
from models.Recommend_module import CF
import pandas as pd
import json

# r_cols = ['user_id', 'movie_id', 'rating', 'unix_timestamp']
# ratings_base = pd.read_csv('ml-100k/ub.base', sep='\t', names=r_cols, encoding='latin-1')
# ratings_test = pd.read_csv('ml-100k/ub.test', sep='\t', names=r_cols, encoding='latin-1')
# rate_train = ratings_base.values
# rate_test = ratings_test.values
# rate_train[:, :2] -= 1
# rate_test[:, :2] -= 1
# rs = CF(rate_test, k = 30, uuCF = 1)
# rs.fit()
# rating = pd.concat([ratings_base, ratings_test], axis=0)
# rate = rating.values
# result = rs.print_recommendation(1)
# cursor = sql.connect()
# array_items = []
# for i in range(len(result)):
	# sql_select = sql.select(result[i])
	# x = cursor.execute(sql_select)
	# a = x.fetchall()
	# array_items.append(a)
# print(array_items[0][0])


# conn = sql.connect()
# cursor = conn.cursor()
# cursor.execute("SELECT * FROM ratings ORDER BY user_id ASC")


# ratings = cursor.fetchall()
# # print("First 5 Rows:", ratings[:5])


# ratings_df = pd.DataFrame([{
#     "user_id": int(rating.user_id),
#     "item_id": int(rating.item_id),
#     "rating": int(rating.rate)
# } for rating in ratings])
# # print(ratings_df.head())

# # rate_train = ratings_base.values
# rate_test = ratings_df.values



# # print(ratings_df)


# print(rate_test)
# rs = CF(rate_test, k = 30, uuCF = 1)
# rs.fit()


# cursor = sql.connect()


app = FastAPI()



app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


@app.get("/login", response_class=HTMLResponse)
async def login_form(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@app.post("/login", response_class=HTMLResponse)
async def login(request: Request, username: str = Form(...), password: str = Form(...)):
    # Check if the username exists
    print(username,password)
    sql_select = sql.select_user(username)
    user_data = sql.execute_query_fetchone(sql_select)
    print("text")
    
    if user_data:
        sorted_user_id = int(user_data[0])
        stored_username = user_data[1]
        stored_password = str(int(user_data[2]))
        stored_fullname = user_data[3]
    else :
        return JSONResponse(content={"detail": "Username does not exist"}, status_code=401)
   
    print("text1")
    
    if (int(password) == int(user_data[2])):
        array_items = []
    else:
        return JSONResponse(content={"detail": "Invalid password"}, status_code=401)
    
    print("text2")
   
    try: 
        # sql_max_current_user_rated = sql.select_max('user_id', 'ratings')
        # max_current_user_rated = sql.execute_query_fetchone(sql_max_current_user_rated)
        # print(max_current_user_rated)
        sql_check_user_rated = sql.select_rated_user(sorted_user_id)
        print(sql_check_user_rated)
        user_id = sql.execute_query_fetchone(sql_check_user_rated)
        print(user_id)
        # if sorted_user_id > max_current_user_rated[0]:
        if user_id is None:
            conn = sql.connect()
            cursor = conn.cursor()
            for i in range(80):
                sql_select_random = sql.select(float(i))
                a1 = cursor.execute(sql_select_random).fetchone()
                # a1 = sql.execute_query_fetchone(sql_select_random)
                if a1:
                    array_items.append ({
                        "item_id": a1[0],
                        "pro_id": a1[1],
                        "pro_name": a1[2],
                        "pro_price" : a1[3],
                        "pro_image": a1[4],
                        "pro_rating": a1[5],
                        "pro_love_level" : 0,
                    })
            cursor.close()
            print("done")
            return JSONResponse(content={"user_id": sorted_user_id, "user_name": stored_username, "password": stored_password, "full_name": stored_fullname, "array_items": array_items})
        else:
            print ("hehe")
            conn = sql.connect()
            cursor = conn.cursor()
            ratings = cursor.execute(sql.sort_rating_by_user_id()).fetchall()
            # print(len(ratings))
            # ratings = sql.execute_query_fetchall("SELECT * FROM ratings ORDER BY user_id ASC"
            ratings_df = pd.DataFrame([{
                "user_id": int(rating.user_id),
                "item_id": int(rating.item_id),
                "rating": int(rating.rate)
            } for rating in ratings])
            # print(ratings_df.head())

            rate_test = ratings_df.values
            # print(rate_test)
            rs = CF(rate_test, k = 30, uuCF = 1)
            rs.fit()
            recommended_items = rs.print_recommendation(sorted_user_id)
            for i in range(len(recommended_items)):
                sql_select1 = sql.select(round(float(recommended_items[i][1])))
                # a = sql.execute_query_fetchone(sql_select1)
                a = cursor.execute(sql_select1).fetchone()
                if a:
                     array_items.append({
                         "item_id": a[0],
                         "pro_id": a[1],
                         "pro_name": a[2],
                         "pro_price" : a[3],
                         "pro_image": a[4],
                         "pro_rating": a[5],
                         "pro_love_level" : recommended_items[i][0],
                 })
            print(array_items)
            print("dee")
            cursor.close()
            print("done2")
            return JSONResponse(content={"user_id": sorted_user_id, "user_name": stored_username, "password": stored_password, "full_name": stored_fullname, "array_items": array_items})
    except Exception as e:
        return JSONResponse(content={"user_id": sorted_user_id, "user_name": stored_username, "password": stored_password, "full_name": stored_fullname, "array_items": array_items})




@app.get("/", response_class=HTMLResponse)
async def get_home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})



@app.post("/", response_class=JSONResponse)
async def get_product_detail(request: Request,item_id: int = Form(...), user_id: int = Form(...)):
    try:
        sql_select = sql.select(round(float(item_id)))
        a = sql.execute_query_fetchone(sql_select)
        print(a)
        # pro_item_id = a[0]
        product_id = a[1]
        product_name = a[2]
        product_price = a[3]
        product_image = a[4]
        # product_rating = a[5]
        
        
        select_product_rating = sql.average_rating(item_id)
        product_rating = int(sql.execute_query_fetchone(select_product_rating)[0])
        print(product_rating)

        array_users_list = []
        sql_select_rated_user = sql.select_rated_user_by_item(item_id)
        user_list = sql.execute_query_fetchall(sql_select_rated_user)
        
       
        print("done user list")
        
        # print(len(user_list))
        current_user_rate = 0
        for i in range(len(user_list)):
            # print(user_list[i][1], user_list[i][2])
            if (user_list[i][1] == user_id):
                current_user_rate = user_list[i][2]
                print("Current User Rate: ", current_user_rate) 
                break
            else: 
                current_user_rate = 0
                
        print("done user list 1")

              
        for i in range(8):
            if i == len(user_list):
                break
            else:
                sql_select_u = sql.select_user_id(round(float(user_list[i][1])))
                # user_info = cursor.execute(sql_select_u).fetchone()
                user_info = sql.execute_query_fetchone(sql_select_u)
                print ("user", user_info)
                if user_info:
                    array_users_list.append({
                        "user_id": user_info[0],
                        "user_full_name": user_info[3],
                        "rating": user_list[i][2], 
                        })
        print ("users", array_users_list)
        print("Current User Rate - fin: ", current_user_rate)
     
        return JSONResponse(content={"pro_id": item_id,"name": product_name, "price": product_price, "image": product_image, 'rating': product_rating, "current_user_rate": current_user_rate, "user_list": array_users_list})
    except Exception as e:
        # raise HTTPException(status_code=500, detail=str(e))
        return JSONResponse(content={"detail": str(e)}, status_code=404)
    
@app.get("/detail", response_class=HTMLResponse)
async def get_detail(request: Request):
    return templates.TemplateResponse("product_detail.html", {"request": request})


@app.post("/detail", response_class=HTMLResponse)
async def update_rating(request: Request, user_id: int = Form(...), item_id: int = Form(...), rating: int = Form(...)):
    try: 
        select_rate =  sql.select_rate(item_id, user_id)
        # rate = cursor.execute(select_rate).fetchone()
        rate = sql.execute_query_fetchone(select_rate)
        print(rate)
        cursor = sql.connect()
        if rate is None:
            sql_insert = sql.insert__update_rating(user_id, item_id, rating,0)
            cursor.execute(sql_insert)
            cursor.commit()
            cursor.close()
            return JSONResponse(content={"detail": "Insert successfully"}, status_code=201)
        else:
            sql_update = sql.insert__update_rating(user_id, item_id,rating,1)
            cursor.execute(sql_update)
            cursor.commit()
            cursor.close()
            return JSONResponse(content={"detail": "Update successfully"}, status_code=201)
    except Exception as e:
        cursor.rollback()
        raise HTTPException(status_code=500, detail=str(e))

        
@app.get("/signup", response_class=HTMLResponse)
async def get_signup(request: Request):
    return templates.TemplateResponse("signup.html", {"request": request})


@app.post("/signup", response_class=HTMLResponse)
async def get_signup_data(request: Request, username:str = Form(...), password:str = Form(...), password_confirmation : str = Form(...), fullname:str = Form(...)):
    # username = request.form.get("username")
    # password = request.form.get("password")
    # password_confirmation = request.form.get("password_confirm")
    # fullname = request.form.get("fullname")
    
    try:
        if password!= password_confirmation:
            return JSONResponse(content={"detail": "Passwords do not match"}, status_code=400)
        else:
        
            print(float(password))
            # cursor = sql.connect()
            
            sql_select = sql.select_user(username)
            # user_data = cursor.execute(sql_select).fetchone()
            user_data = sql.execute_query_fetchone(sql_select)
            if user_data:
                return JSONResponse(content={"detail": "Username already exists"}, status_code=400)
            else:
                cursor = sql.connect()
                sql_insert = sql.insert_user(username, float(password), fullname)
                cursor.execute(sql_insert)
                cursor.commit()
                cursor.close()
                return JSONResponse(content={"detail": "User created successfully"}, status_code=201)
    except Exception as e:
        # raise HTTPException(status_code=500, detail=str(e))
        cursor.rollback()
        # raise HTTPException(status_code=500, detail=str(e))
        return JSONResponse(content={"detail": str(e)}, status_code=400)



    
@app.post("/search", response_class=HTMLResponse)
async def get_search(request: Request, input_key: str = Form(...)):
    try: 
        if input_key == "":
            print(len(product_list))
            return JSONResponse(content={"detail": "Input key is empty"}, status_code=400)
        else:
            cursor = sql.connect()
            sql_select = sql.select_product_by_name(input_key)
            # product_list = cursor.execute(sql_select).fetchall()
            product_list = sql.execute_query_fetchall(sql_select)
            if product_list:
                array_product_list = []
                for i in range(len(product_list)):
                    product_info = product_list[i]
                    array_product_list.append({
                        "key" : input_key,
                        "pro_id": product_info[0],
                        "pro_name": product_info[2],
                        "pro_image": product_info[4]
                        })
            else :
                array_product_list = []
            print("productlist ", product_list)
            print("2", array_product_list[0])
            return JSONResponse(content={"product_list": array_product_list})
        
    except Exception as e:
        cursor.rollback()
        return JSONResponse(content={"product_list": array_product_list, "key" : input_key})
        # return JSONResponse(content={"detail": str(e)}, status_code=400)

@app.get("/search_page", response_class=HTMLResponse)
async def get_searchPage(request: Request):
    return templates.TemplateResponse("search_page.html", {"request": request})



