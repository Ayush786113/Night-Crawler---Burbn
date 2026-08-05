import time, requests, json

from database import Database
from instagram import Instagram

from exceptions import DeadNodeException

from dotenv import load_dotenv

load_dotenv()

import os

sessionid = os.getenv("sessionid")
csrftoken = os.getenv("csrftoken")
user_id = os.getenv("id")

database = Database()
instagram = Instagram(sessionid, csrftoken, user_id)


# database.save_user("47467665", "Ayush Ghosal", "__pole___star__", False, True)

# database.get_user("458748768")

# database.delete_users()
# database.delete_followings()

# id = "7624337921"
# users, followings = instagram.get_following(id)

# database.save_users(users)
# database.save_followings(followings)

# visited = ('548764265846', int(time.time()), int(time.time()), 1)
# database.save_visited(visited)

# visited = database.get_visited()
# id, visit, revisit, count = visited

# print(datetime.datetime.fromtimestamp(visit))
# print(datetime.datetime.fromtimestamp(revisit))
# print(count)


# queue = [(35654656563,), (45654635635656,), (535364746767,)]
# database.save_queue(queue)

# while id := database.get_next_id():
#     print(id[0])
#     database.detele_next_id()

# database.save_queue([(7624337921,)])

# users = [
#     ('5453656', 'sfgsddh', 'rgthtdh', 'sgsgshhd', False, False),
#     ('5446656', 'sfgsddh', 'rgthtdh', 'sgsgshhd', False, False),
#     ('5487656', 'sfgsddh', 'rgthtdh', 'sgsgshhd', True, True),
#     ('5423656', 'sfgsddh', 'rgthtdh', 'sgsgshhd', True, False),
#     ('5482656', 'sfgsddh', 'rgthtdh', 'sgsgshhd', False, True),
# ]

# _user = [(user[0],) for user in users if not user[4] and not user[5]]
# print(_user)

# print(database.is_visited(('7624337921',)))


# deads = database.get_deads()
# print("deads loaded", len(deads))

# # For dead account processing

# for id in deads:
#     print("working on dead id", id)

#     if database.is_visited(id):
#         print("false positive", id)
#         database.save_visited((id, int(time.time()), int(time.time()), 1))
#         database.delete_dead(id)
#         continue

#     try:
#         users, followings = instagram.get_following(id)
        
#         database.save_users(users)
#         database.save_followings(followings)
        
#         database.save_queue([(user[0],) for user in users if not user[4] and not user[5]])
#         database.save_visited((id, int(time.time()), int(time.time()), 1))

#         database.delete_dead(id)

#         print("resurrected", id)

#     except DeadNodeException:
#         database.save_dead(id)
#         print("truly dead node found at", id)

# exit(0)


# For new accounts

while id := database.get_next_id():

    print("processing id", id)

    if database.is_visited(id):
        # print("recording visited", id)
        # database.save_visited((id, int(time.time()), int(time.time()), 1))
        database.detele_next_id()
        continue

    try:
        users, followings = instagram.get_following(id)
            
        database.save_users(users)
        database.save_followings(followings)
            
        database.save_queue([(user[0],) for user in users if not user[4] and not user[5]])
        database.save_visited((id, int(time.time()), int(time.time()), 1))
            
        database.detele_next_id()

        print("processed", id)

    except DeadNodeException:
        database.save_dead(id)
        database.detele_next_id()
        print("truly dead node found at", id)