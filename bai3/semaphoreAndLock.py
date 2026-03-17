import threading

semaphore = threading.Semaphore(1)  # chỉ 1 thread ghi

def write_file(i):
    with semaphore:
        with open("output.txt", "a") as f:
            f.write(f"Thread {i} ghi file\n")

threads = []

for i in range(10):
    t = threading.Thread(target=write_file, args=(i,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()