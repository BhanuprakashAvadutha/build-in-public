import os

print(len(os.environ))             # how many notes are in the bag?
print(os.environ["USERNAME"])      # who is logged in?
print(os.environ["TEMP"])  
     # where do temp files go?


from dotenv import load_dotenv

print("before:", len(os.environ))
load_dotenv()
print("after:", len(os.environ))

print("API_KEY already in bag?", "API_KEY" in os.environ)