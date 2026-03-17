import threading
import time
import random

# cho phép tối đa 3 luồng
semaphore = threading.Semaphore(3)

def worker(i):
    print(f"User {i} đang chờ...")

    with semaphore:  # acquire + release tự động
        print(f"User {i} vào hệ thống")

        time.sleep(random.randint(1, 3))  # giả lập xử lý

        print(f"User {i} rời hệ thống")

threads = []

# tạo 10 luồng
for i in range(10):
    t = threading.Thread(target=worker, args=(i,))
    threads.append(t)
    t.start()

# đợi tất cả xong
for t in threads:
    t.join()