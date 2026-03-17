from multiprocessing import Pool
import time
#ham tinh so nguyen to
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

def sum_prime_chunk(data):
    return sum(x for x in data if is_prime(x))

# Hàm xử lý mỗi chunk
def chunk_sum(data):
    return sum(data)

if __name__ == "__main__":
    data = list(range(1_000_000))

    # 👇 cho user chọn số process
    n_process = int(input("Nhập số process: "))

    # Chia dữ liệu
    chunk_size = len(data) // n_process
    chunks = [data[i:i+chunk_size] for i in range(0, len(data), chunk_size)]

    start = time.time()

    with Pool(n_process) as pool:
        results = pool.map(sum_prime_chunk, chunks)

    total = sum(results)

    end = time.time()

    print("\nMulti-process:")
    print("Total:", total)
    print("Time:", end - start)
