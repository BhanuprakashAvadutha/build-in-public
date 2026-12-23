import httpx

url1 = httpx.get("https://jsonplaceholder.typicode.com/users/10")
print(url1.status_code)

url2 = httpx.get("https://jsonplaceholder.typicode.com/users/11")
print(url2.status_code)

print("agent still running")
# Ask for user 10 and print the status code.
# Ask for user 11 and print the status code.
# On the last line, print agent still running.