from multiprocessing import Process, Pipe

def child(conn):
    conn.send("Hello từ child")

if __name__ == "__main__":
    parent_conn, child_conn = Pipe()

    p = Process(target=child, args=(child_conn,))
    p.start()

    print("Parent nhận:", parent_conn.recv())

    p.join()