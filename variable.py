import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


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
users_res = requests.get(f"{BASE_URL}/users", timeout=5)
users = users_res.json()
for user in users[:5]:
    print(f"{user['id']} - {user['name']} - {user['email']}")


# 2. POST /posts -> create a new post and print status code (201) and returned id
new_post = {
    "title": "Learning REST APIs",
    "body": "Sending a POST request with requests.post()",
    "userId": 1,
}
post_res = requests.post(f"{BASE_URL}/posts", json=new_post, timeout=5)
created_data = post_res.json()
print(f"POST: {post_res.status_code}, id: {created_data.get('id')}")


# 3. PUT, PATCH, and DELETE /posts/1 -> print each status code
put_res = requests.put(
    f"{BASE_URL}/posts/1",
    json={"id": 1, "title": "Full Update", "body": "Replaced post", "userId": 1},
    timeout=5,
)
patch_res = requests.patch(
    f"{BASE_URL}/posts/1",
    json={"title": "Partial Update"},
    timeout=5,
)
delete_res = requests.delete(f"{BASE_URL}/posts/1", timeout=5)

print(
    f"PUT: {put_res.status_code} | "
    f"PATCH: {patch_res.status_code} | "
    f"DELETE: {delete_res.status_code}"
)


# 4. GET /posts/9999 -> handle missing resource (404) with a friendly message
not_found_res = requests.get(f"{BASE_URL}/posts/9999", timeout=5)
print(
    f"GET /posts/9999 -> {not_found_res.status_code} "
    f"{explain_status(not_found_res.status_code)}"
)
