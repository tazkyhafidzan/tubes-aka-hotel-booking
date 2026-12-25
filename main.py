import csv
import random
import sys
 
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