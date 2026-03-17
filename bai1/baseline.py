import time

data = list(range(1_000_000))

start = time.time()
total = sum(data)
end = time.time()

print("Single process:")
print("Total:", total)
print("Time:", end - start)