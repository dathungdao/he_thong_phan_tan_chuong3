from multiprocessing import Process, Pipe

def child(conn):
    data = conn.recv()  # nhận dữ liệu
    print("Child nhận:", data)
    conn.close()

if __name__ == "__main__":
    parent_conn, child_conn = Pipe()

    p = Process(target=child, args=(child_conn,))
    p.start()

    parent_conn.send("Hello từ parent")  # gửi dữ liệu

    p.join()