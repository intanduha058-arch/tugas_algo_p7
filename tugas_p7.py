def fibonacci(n):
    a, b = 1, 1
    hasil = []
    for i in range(n):
        hasil.append(a)
        a, b = b, a + b
    return hasil

while True:
    print("\nNIM Genap")
    print("Menu Pilihan")
    print("1. Barisan Fibonacci")
    print("2. M Kali N")
    print("0. Keluar")

    pilih = int(input("Pilih Menu: "))

    if pilih == 1:
        n = int(input("Masukkan Jumlah Suku: "))
        hasil = fibonacci(n)
        print("Barisan fibonacci sebanyak", n, "suku :", end=" ")
        print(*hasil)

    elif pilih == 2:
        m = int(input("Masukkan Suatu Bilangan Bulat: "))
        n = int(input("Masukkan Suatu Bilangan Pengali: "))
        print(m, "x", n, "=", m * n)

    elif pilih == 0:
        print("Program selesai")
        break

    else:
        print("Pilihan tidak tersedia")