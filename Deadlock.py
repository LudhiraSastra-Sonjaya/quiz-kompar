import threading
import time

laptop = threading.Lock()
drawing_tablet = threading.Lock()

def designer_1():
    print("Desainer A: Mengambil Laptop untuk mulai desain...")
    laptop.acquire()
    print("Desainer A: Sedang memakai Laptop")

    time.sleep(1)

    print("Desainer A: Menunggu Drawing Tablet...")
    drawing_tablet.acquire()
    print("Desainer A: Sekarang memakai Laptop dan Drawing Tablet")

    drawing_tablet.release()
    laptop.release()

def designer_2():
    print("Desainer B: Mengambil Drawing Tablet untuk ilustrasi...")
    drawing_tablet.acquire()
    print("Desainer B: Sedang memakai Drawing Tablet")

    time.sleep(1)

    print("Desainer B: Menunggu Laptop...")
    laptop.acquire()
    print("Desainer B: Sekarang memakai Drawing Tablet dan Laptop")

    laptop.release()
    drawing_tablet.release()

print("=== SIMULASI DEADLOCK DESAINER DIMULAI ===")

# Thread
t1 = threading.Thread(target=designer_1)
t2 = threading.Thread(target=designer_2)

t1.start()
t2.start()

t1.join()
t2.join()