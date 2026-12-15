import asyncio

async def get_data(service_name: str, delay: int) -> str:
    print(f"Getting data for service: {service_name}")

    await asyncio.sleep(delay)  # Simulate an async operation

    if service_name == "example_service2":
        raise ValueError(f"Failed to get data for service: {service_name}")
    print(f"Data retrieved for service: {service_name}")
    return f"Data from {service_name}"

async def main():
    try:
        results = await asyncio.wait_for(
            asyncio.gather(
                get_data("example_service1", 1),
                get_data("example_service2", 5),
                get_data("example_service3", 1),
                return_exceptions=True
            ),
            timeout=4
        )
        # await get_data("example_service1")
        # await get_data("example_service2")
        # await get_data("example_service3")
        print(results)
    except asyncio.TimeoutError:
        print("Service request timed out!")
    except ValueError as e:
        print(e)

# async def main():
#     try:
#         result = await asyncio.wait_for(
#             get_data("example_service1", 5),
#             timeout=2
#         )
#         print(result)

#     except TimeoutError:
#         print("Service request timed out!")
#     except ValueError as e:
#         print(e)

if __name__ == "__main__":
    asyncio.run(main())
