import redis
import uuid

r = redis.Redis(
    host="localhost",
    port=6379,
    db=0,
    decode_responses=True
) 

# # SET KEY
# r.set("mykey", "hello from Windows")

# # GET KEY
# value = r.get("mykey")
# print(value)

# # DECODE
# # print(value.decode("utf-8"))

# amount = len(r.keys())
# print(amount)

# r.delete("mykey")

# print()
# amount = len(r.keys())
# print(amount)



###### SESSIONS ########

def key(user_id):
    key = f"user:{user_id}:session"
    return key


def store_user_session(user_id) -> str:
    s_key = key(user_id)
    token = str(uuid.uuid4())
    r.set(s_key, token)
    return token

def get_user_session(user_id):
    s_key = key(user_id)
    token = r.get(s_key)
    return token if token else None

def delete_user_session(user_id):
   s_key = key(user_id)
   r.delete(s_key)
   return f"Deleted session for {user_id}"

session_token = store_user_session(1001)
print(f"Stored session token: {session_token}")

retrieved_token = get_user_session(1001)
print(f"Retrieved session token: {retrieved_token}")

delete_user_session(1001)
print(f"Session after delete: {get_user_session(1001)}")

#######################################################



######## LISTS #######
r.lpush("task queue", "task1")

r.rpush("task queue", "task 2")