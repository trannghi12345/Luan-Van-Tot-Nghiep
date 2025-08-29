import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from scipy import sparse
# import front
# from models import sql
from sklearn.model_selection import train_test_split

import sql


class CF(object):
    """docstring for CF"""


    def __init__(self, Y_data, k, dist_func=cosine_similarity, uuCF=1):
        self.uuCF = uuCF  # user-user (1) or item-item (0) CF
        self.Y_data = Y_data if uuCF else Y_data[:, [1, 0, 2]]
        self.k = k  # number of neighbor points
        self.dist_func = dist_func
        self.Ybar_data = None
        # number of users and items. Remember to add 1 since id starts from 0
        self.n_users = int(np.max(self.Y_data[:, 0])) + 1
        self.n_items = int(np.max(self.Y_data[:, 1])) + 1

    def add(self, new_data):
     
        self.Y_data = np.concatenate((self.Y_data, new_data), axis=0)

    def normalize_Y(self):
        users = self.Y_data[:, 0]  # all users - first col of the Y_data
        self.Ybar_data = self.Y_data.copy()
        self.mu = np.zeros((self.n_users,))
        for n in range(self.n_users):
            # row indices of rating done by user n
            # since indices need to be integers, we need to convert
            ids = np.where(users == n)[0].astype(np.int32)
            # indices of all ratings associated with user n
            item_ids = self.Y_data[ids, 1]
            # and the corresponding ratings
            ratings = self.Y_data[ids, 2]
            # take mean
            m = np.mean(ratings)
            if np.isnan(m):
                m = 0  # to avoid empty array and nan value
            # normalize
            self.Ybar_data[ids, 2] = ratings - self.mu[n]
        self.Ybar = sparse.coo_matrix((self.Ybar_data[:, 2],
                                       (self.Ybar_data[:, 1], self.Ybar_data[:, 0])), (self.n_items, self.n_users))
        self.Ybar = self.Ybar.tocsr()

    def similarity(self):
        self.S = self.dist_func(self.Ybar.T, self.Ybar.T)

    def refresh(self):
        self.normalize_Y()
        self.similarity()

    def fit(self):
        self.refresh()

    def __pred(self, u, i, normalized=1):
       
        ids = np.where(self.Y_data[:, 1] == i)[0].astype(np.int32)
      
        users_rated_i = (self.Y_data[ids, 0]).astype(np.int32)
        
        sim = self.S[u, users_rated_i]
       
        a = np.argsort(sim)[-self.k:]
       
        nearest_s = sim[a]
      
        r = self.Ybar[i, users_rated_i[a]]
        if normalized:
            # add a small number, for instance, 1e-8, to avoid dividing by 0
            return (r * nearest_s)[0] / (np.abs(nearest_s).sum() + 1e-8)

        return (r * nearest_s)[0] / (np.abs(nearest_s).sum() + 1e-8) + self.mu[u]

    def pred(self, u, i, normalized=1):
        """
        predict the rating of user u for item i (normalized)
        if you need the un
        """
        if self.uuCF: return self.__pred(u, i, normalized)
        return self.__pred(i, u, normalized)

    def recommend(self, u, normalized=1):
       
        ids = np.where(self.Y_data[:, 0] == u)[0]
        items_rated_by_u = self.Y_data[ids, 1].tolist()
        recommended_items = []
        rating_items = []
        items = []
        fin = []

        for i in range(self.n_items):
            if i not in items_rated_by_u:
                rating = self.__pred(u, i)
                # if rating > 4.0:
                #     rating_items.append(rating)
                #     recommended_items.append(i)
                rating_items.append(rating)
                recommended_items.append(i)

        for x in range(len(rating_items)):
            items.append([rating_items[x], recommended_items[x]])

        sort = sorted(items, reverse=True)
        
        for x in range(80):
            # fin.append(sort[x][1])
            fin.append(sort[x])

        # print(sort)

        return fin

    def avg_movie(self, list, item):
        s = 0.00
        count = 0
        for i in range(len(list)):
            if ((list[i][1] == item)):
                s += list[i][2]
                count += 1

        return s/count
    # data_sample = "6"
    def print_recommendation(self, data):
        """
        print all items which should be recommended for each user
        """
        # global data_sample
        data = int(data)
        print('Recommendation: ')

        recommended_items = self.recommend(data)

        if self.uuCF:
            print('    Recommend item(s):', recommended_items, 'to user', data)
        else:
            print('    Recommend item', data, 'to user(s) : ', recommended_items)
        return recommended_items

# r_cols = ['user_id', 'movie_id', 'rating', 'unix_timestamp']
# ratings_base = pd.read_csv('ml-100k/ub.base', sep='\t', names=r_cols, encoding='latin-1')
# ratings_test = pd.read_csv('ml-100k/ub.test', sep='\t', names=r_cols, encoding='latin-1')
# rate_train = ratings_base.values
# rate_test = ratings_test.values

# print(rate_test)

# rate_train[:, :2] -= 1
# rate_test[:, :2] -= 1
# print(rate_test[:, :2])
# rs = CF(rate_test, k = 30, uuCF = 1)
# rs.fit()
# rating = pd.concat([ratings_base, ratings_test], axis=0)
# # rate = rating.values
# # print(rate)
# result = rs.print_recommendation(1)
conn = sql.connect()
cursor = conn.cursor()
cursor.execute("SELECT * FROM ratings")
# cursor1 = cursor.cursor()

column_names = [column[0] for column in cursor.description]

df = pd.DataFrame(cursor.fetchall(), columns=column_names)


# Assuming 'rating' is the column you want to predict
X = df.drop('rating', axis=1)
y = df['rating']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Convert to numpy arrays
rate_train = X_train.values
rate_test = X_test.values

print(rate_test)

# array_items = []
# for i in range(len(result)):
# 	sql_select = sql.select(result[i][1])
# 	x = cursor.execute(sql_select)
# 	a = x.fetchone()
# 	array_items.append(a)
# print(array_items[0])
# print(array_items[0][0])
# print(result[0][0])


  

