def tambah(a, b):
    return a + b

def kurang(a, b):
    return a - b

def kali(a, b):
    return a * b

def bagi(a, b):
    if b == 0:
        return "Error: Pembagian dengan nol!"
    return a / b

def main():
    print("=== Kalkulator Sederhana ===")
    print("Pilih operasi:")
    print("1. Tambah")
    print("2. Kurang")
    print("3. Kali")
    print("4. Bagi")
    
    operasi = input("Masukkan pilihan (1/2/3/4): ")
    
    try:
        a = float(input("Masukkan angka pertama: "))
        b = float(input("Masukkan angka kedua: "))
    except ValueError:
        print("Input harus berupa angka!")
        return

    if operasi == "1":
        print("Hasil:", tambah(a, b))
    elif operasi == "2":
        print("Hasil:", kurang(a, b))
    elif operasi == "3":
        print("Hasil:", kali(a, b))
    elif operasi == "4":
        print("Hasil:", bagi(a, b))
    else:
        print("Pilihan tidak valid.")

if __name__ == "__main__":
    main()