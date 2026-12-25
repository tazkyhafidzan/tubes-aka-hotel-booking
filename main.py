import csv
import os
import random
import sys
import time 
 
import matplotlib.pyplot as plt
 
sys.setrecursionlimit(5000)
 
 
# ========== 1. DATA ==========
def baca_data():
    data = []
    with open("data/hotel_bookings.csv", encoding="utf-8") as file:
        nomor = 0
        for baris in csv.DictReader(file):
            nomor += 1
            malam = int(baris["stays_in_weekend_nights"]) + int(baris["stays_in_week_nights"])
            tarif = float(baris["adr"])
            if baris["is_canceled"] == "0" and malam > 0 and tarif > 0:
                data.append((tarif * malam, nomor))
    return data
 
 
# ========== 2. ALGORITMA ==========
def partition(arr, low, high, pivot_acak):
    if pivot_acak:
        p = random.randint(low, high)
        arr[p], arr[high] = arr[high], arr[p]
 
    pivot = arr[high]
    i = low
    for j in range(low, high):
        if arr[j] > pivot:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
    arr[i], arr[high] = arr[high], arr[i]
    return i
 
 
def quickselect_iteratif(arr, k, pivot_acak):
    low = 0
    high = len(arr) - 1
    while low < high:
        p = partition(arr, low, high, pivot_acak)
        if p == k - 1:
            break
        elif p < k - 1:
            low = p + 1
        else:
            high = p - 1
 
 
def quickselect_rekursif(arr, low, high, k, pivot_acak):
    if low < high:
        p = partition(arr, low, high, pivot_acak)
        if p < k - 1:
            quickselect_rekursif(arr, p + 1, high, k, pivot_acak)
        elif p > k - 1:
            quickselect_rekursif(arr, low, p - 1, k, pivot_acak)


# ========== 3. FITUR ==========
def minta_angka(pesan, maksimum):
    while True:
        jawab = input(f"{pesan} (1-{maksimum}): ")
        if jawab.isdecimal() and 1 <= int(jawab) <= maksimum:
            return int(jawab)
        print("Input tidak valid")


def ukur_waktu(data, k, metode, pivot_acak):
    arr = data.copy()
    mulai = time.perf_counter()
    if metode == "iteratif":
        quickselect_iteratif(arr, k, pivot_acak)
    else:
        quickselect_rekursif(arr, 0, len(arr) - 1, k, pivot_acak)
    selesai = time.perf_counter()
    return (selesai - mulai) * 1000, arr[:k]

def cari_top_k(data):
    print("1. iteratif\n2. rekursif")
    if minta_angka("Pilih metode", 2) == 1 :
        metode = "iteratif"
    else:
        metode = "rekursif"
    n = minta_angka("Input size", len (data))
    k = minta_angka("Top-K", min(n, 100))

    waktu, hasil = ukur_waktu(data[:n], k, metode, True)

    hasil.sort(reverse = True)
    for nilai, nomor in hasil:
        print(f"Booking #{nomor} : {nilai:,.2f}")
    print(f"Waktu {metode}: {waktu:.4f} ms")

def bandingkan (data, worst):
    if worst: 
        maksimum = 2000
    else:
        maksimum = len(data)
    jumlah = minta_angka("Mau uji berapa ukuran", 10)
    ukuran = []
    for i in range(jumlah):
        ukuran.append(minta_angka(f"Ukuran ke-{i + 1}", maksimum))
    ukuran.sort()

    waktu_iteratif = []
    waktu_rekursif = []
    ulang = 10

    print(f"\n{'n':>8} | {'Iteratif (ms)':>14} | {'Rekursif (ms)':>14}")
    print("-" * 42)
    for n in ukuran :
        random.seed(42)
        sampel = random.sample(data, n)
        k = min(10, n)
        if worst :
            sampel.sort(reverse=True)
            k = 1

        total_iteratif = 0
        total_rekursif = 0 
        for i in range(ulang):
            random.seed(i)
            total_iteratif += ukur_waktu(sampel, k, "iteratif", not worst)[0]
            random.seed(i)
            total_rekursif += ukur_waktu(sampel, k, "rekursif", not worst)[0]

        waktu_iteratif.append(total_iteratif / ulang)
        waktu_rekursif.append(total_rekursif / ulang)
        print(f"{n:>8} | {waktu_iteratif[-1]:>14.4f} | {waktu_rekursif[-1]:>14.4f}")

    folder_proyek = os.path.dirname(os.path.abspath(__file__))
    
    if worst:
        judul = "Worst Case"
        nama_file = os.path.join(folder_proyek, "worst_case.png")
    else:
        judul = "Average Case"
        nama_file = os.path.join(folder_proyek, "average_case.png")

    plt.plot(ukuran, waktu_iteratif, marker="o", label="Iteratif")
    plt.plot(ukuran, waktu_rekursif, marker="x", label="Rekursif")
    plt.title(judul)
    plt.xlabel("Input size (n)")
    plt.ylabel("Waktu (ms)")
    plt.legend()

    plt.savefig(nama_file, dpi=300, bbox_inches="tight")
    print(f"Grafik tersimpan di: {nama_file}")

    plt.grid()
    plt.show()


# ========== 4. MENU ==========
def main():
    data = baca_data()
    while True:
        print("\n=== HOTEL TOP-K BOOKING ===")
        print("1. Cari Top-K booking")
        print("2. Bandingkan (average case)")
        print("3. Bandingkan (worst case)")
        print("0. Keluar")
        pilihan = input("Pilih: ")

        if pilihan == "1":
            cari_top_k(data)
        elif pilihan == "2":
            bandingkan(data, False)
        elif pilihan == "3":
            bandingkan(data, True)
        elif pilihan == "0":
            break
        else:
            print("Pilihan tidak tersedia.")

if __name__ == "__main__":
    main()