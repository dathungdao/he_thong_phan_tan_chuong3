from multiprocessing import Process, Pipe

def worker(conn, i):
    conn.send(f"Dữ liệu từ process {i}")
    conn.close()

if __name__ == "__main__":
    processes = []
    parent_conns = []

    for i in range(3):
        parent_conn, child_conn = Pipe()
        p = Process(target=worker, args=(child_conn, i))

        processes.append(p)
        parent_conns.append(parent_conn)

        p.start()

    # nhận dữ liệu từ nhiều process
    for conn in parent_conns:
        print("Parent nhận:", conn.recv())

    for p in processes:
        p.join()