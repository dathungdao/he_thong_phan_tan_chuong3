from multiprocessing import Process, Lock
import time

lock1 = Lock()
lock2 = Lock()

def process_a():
    print("A đang chạy")
    with lock1:
        print("A giữ lock1")
        time.sleep(1)

        if lock2.acquire(timeout=2):
            print("A lấy được lock2")
            lock2.release()
        else:
            print("A timeout → tránh deadlock")

def process_b():
    print("B đang chạy")
    with lock2:
        print("B giữ lock2")
        time.sleep(1)

        if lock1.acquire(timeout=2):
            print("B lấy được lock1")
            lock1.release()
        else:
            print("B timeout → tránh deadlock")

if __name__ == "__main__":
    p1 = Process(target=process_a)
    p2 = Process(target=process_b)

    p1.start()
    p2.start()

    p1.join()
    p2.join()