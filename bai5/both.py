from multiprocessing import Process, Pipe

def child(conn):
    msg = conn.recv()
    print("Child nhận:", msg)

    conn.send("Hello parent")

if __name__ == "__main__":
    parent_conn, child_conn = Pipe()

    p = Process(target=child, args=(child_conn,))
    p.start()

    parent_conn.send("Hi child")

    print("Parent nhận:", parent_conn.recv())

    p.join()