import os
secret = os.environ.get("MY_NAME")

if secret is None:
    raise RuntimeError("key is missing")


print(secret)