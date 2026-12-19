import httpx
import asyncio
import time

# url = "https://jsonplaceholder.typicode.com/posts/1"

# headers = {
#     "Content-Type": "application/json",
#     "Authorization": "Bearer YOUR_ACCESS_TOKEN",
#     "x-custom-header": "AI-Engineering-Course"
# }

# payload = {
#     "title": "My first API request",
#     "body": "Learning HTTP with Python",
#     "userId": 1
# }

# response = httpx.get(url, headers=headers)

# print(response.status_code)
# print(response.json())
# print(response.request.headers)

# try:
#     response = httpx.get("https://jsonplaceholder.typicode.com/invalid",
#                          timeout=5)
#     response.raise_for_status()
# except httpx.HTTPStatusError as e:
#     print(f"Error response {e.response.status_code} while requesting {e.request.url}")
# except httpx.TimeoutException as e:
#     print(f"Request timed out while requesting {e.request.url}")
# except httpx.RequestError as e:
#     print(f"An error occurred while requesting {e.request.url}: {e}")

async def get_post(post_id):
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(f"https://jsonplaceholder.typicode.com/posts/{post_id}",
                                        timeout=5)
            response.raise_for_status()
            return response.json()
        except httpx.HTTPStatusError as e:
            print(f"Error response {e.response.status_code} while requesting {e.request.url}")
        except httpx.TimeoutException as e:
            print(f"Request timed out while requesting {e.request.url}")
        except httpx.RequestError as e:
            print(f"An error occurred while requesting {e.request.url}: {e}")

async def main():
    start = time.perf_counter()
    # async version
    results = await asyncio.gather(
        get_post(1),
        get_post(2),
        get_post(3)
    )

    # sync version (sequential requests)
    # results = []
    # results.append(await get_post(1))
    # results.append(await get_post(2))
    # results.append(await get_post(3))
    print(results)
    end = time.perf_counter()
    print(f"Elapsed time: {end - start} seconds")

if __name__ == "__main__":
    asyncio.run(main())