import csv
import json
names=["Arun","Priya","Rahul","Divya","Karthik"]
#write names into names.txt
with open("name.txt","w") as file:
    for name in names:
        file.write(name +"\n")
#read names with line numbers
with open("name.txt", "r") as file:
    for line_number , name in enumerate(file, start=1):
        print(line_number,name.strip())
#create and read csv file
students=[{"name":"Arun","marks":85},{"name":"priya","marks":55},{"name":"rahul","marks":72},{"name":"divya","marks":88},{"name":"karthik","marks":45}]
#write student data in csv
with open("students.csv", "w",newline="") as file:
    writer=csv.DictWriter(file,fieldnames=["name","marks"])
    writer.writeheader()
    writer.writerows(students)
#read csv
print("\nstudents with marks above:")
with open("students.csv","r") as file:
    reader=csv.DictReader(file)
    for student in reader:
        if int(student["marks"])>60:
            print(student["name"],student["marks"])
#save and read  json f
with open("students.json","w") as file:
    
    json.dump(students , file ,indent=2)

with open("students.json","r") as file:
    loaded_students = json.load(file)
    print("Loaded from JSON:", loaded_students)
print("\nstudents data from JSON:")
#missing file
try:
    with open("missing.txt", "r") as file:
       data = file.read()
except FileNotFoundError:
    print("missing.txt -> File not found")


#API and JSON
import requests

URL = "https://jsonplaceholder.typicode.com"


def explain_status(code: int) -> str:
    """Return a clear description for common HTTP status codes."""
    status_messages = {
        200: "OK - Request succeeded",
        201: "Created - Resource successfully created",
        400: "Bad Request - Invalid request syntax or parameters",
        401: "Unauthorized - Authentication required or invalid",
        404: "Not found",
        500: "Internal Server Error - Something went wrong on the server",
    }
    return status_messages.get(code, f"Status code {code}")


# 1. GET /users -> print id, name, and email of the first 5 users
users_res = requests.get(f"{URL}/users", timeout=5)
users = users_res.json()
for user in users[:5]:
    print(f"{user['id']} - {user['name']} - {user['email']}")


# 2. POST /posts -> create a new post and print status code (201) and returned id
new_post = {
    "title": "Learning REST APIs",
    "body": "Sending a POST request with requests.post()",
    "userId": 1,
}
post_res = requests.post(f"{URL}/posts", json=new_post, timeout=5)
created_data = post_res.json()
print(f"POST: {post_res.status_code}, id: {created_data.get('id')}")


# 3. PUT, PATCH, and DELETE /posts/1 -> print each status code
put_res = requests.put(
    f"{URL}/posts/1",
    json={"id": 1, "title": "Full Update", "body": "Replaced post", "userId": 1},
    timeout=5,
)
patch_res = requests.patch(
    f"{URL}/posts/1",
    json={"title": "Partial Update"},
    timeout=5,
)
delete_res = requests.delete(f"{URL}/posts/1", timeout=5)

print(
    f"PUT: {put_res.status_code} | "
    f"PATCH: {patch_res.status_code} | "
    f"DELETE: {delete_res.status_code}"
)


# 4. GET /posts/9999 -> handle missing resource (404) with a friendly message
not_found_res = requests.get(f"{URL}/posts/9999", timeout=5)
print(
    f"GET /posts/9999 -> {not_found_res.status_code} "
    f"{explain_status(not_found_res.status_code)}"

) 


