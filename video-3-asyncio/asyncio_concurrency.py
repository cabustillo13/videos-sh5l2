import time
import asyncio


# --------------------------
# Sequential Version
# --------------------------
def call_remote_api(query):
    time.sleep(2)  # Simulated network delay
    return f"Result for {query}"

def process_queries_sequential(queries):
    results = []
    for query in queries:
        result = call_remote_api(query)
        results.append(result)
    return results

queries = ["doc1", "doc2", "doc3"]

start = time.time()
results_seq = process_queries_sequential(queries)
end = time.time()

print("Sequential Results:", results_seq)
print(f"Sequential Time: {end - start:.2f} sec")

# --------------------------
# Async Version
# --------------------------
async def call_remote_api_async(query):
    await asyncio.sleep(2) # Simulated network delay
    return f"Result for {query}"

async def process_queries_async(queries):
    tasks = [call_remote_api_async(q) for q in queries]
    return await asyncio.gather(*tasks, return_exceptions=True)

if __name__ == "__main__":
    start = time.time()
    results_async = asyncio.run(process_queries_async(queries))
    end = time.time()

    print("\nAsync Results:", results_async)
    print(f"Async Time: {end - start:.2f} sec")
