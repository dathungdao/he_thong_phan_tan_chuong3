import threading

counter = 0
lock = threading.Lock()

def increase():
    global counter
    for _ in range(100000):
        with lock:   # 🔒 khóa
            counter += 1

threads = []

for _ in range(5):
    t = threading.Thread(target=increase)
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Counter Lock:", counter)