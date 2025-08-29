import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from scipy import sparse
# import front
# from models import sql
from sklearn.model_selection import train_test_split
import sql


conn = sql.connect()
cursor = conn.cursor()
cursor.execute("SELECT * FROM ratings")
# cursor1 = cursor.cursor()

# print(column[0] for column in cursor.description)
# print([column[0] for column in cursor.description])


# column_names = [column[0] for column in cursor.description]


# print("column_names: " ,column_names)

# df = pd.DataFrame(cursor.fetchall(), columns=column_names)



# Fetch all rows
ratings = cursor.fetchall()
print("First 5 Rows:", ratings[:5])


ratings_df = pd.DataFrame([{
    "user_id": rating.user_id,
    "item_id": rating.item_id,
    "rating": rating.rate
} for rating in ratings])
print(ratings_df.head())

# Check if the shape of rows matches column names
# if len(rows) > 0 and len(rows[0]) == len(column_names):
#     # Create DataFrame
#     df = pd.DataFrame(rows, columns=column_names)
#     print(df.head())
# else:
#     print("Mismatch in column names and row shape.")



# Assuming 'rating' is the column you want to predict
# X = df[['item', 'user_id', 'rating']]
# y = df['rating']

# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# # Convert to numpy arrays
# rate_train = X_train.values
# rate_test = X_test.values

# print(rate_test)