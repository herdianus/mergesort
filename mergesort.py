def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    tengah = len(arr)//2

    kiri = merge_sort(arr[:tengah])
    kanan = merge_sort(arr[tengah:])

    return merge(kiri, kanan)

def merge(kiri, kanan):
    hasil = []
    i = j = 0

    while i < len(kiri) and j < len(kanan):
        # UNTUK BESAR KE KECIL
        if kiri[i] > kanan[j]:
            hasil.append(kiri[i])
            i += 1
        else:
            hasil.append(kanan[j])
            j += 1

    hasil.extend(kiri[i:])
    hasil.extend(kanan[j:])

    return hasil


data = [12, 45, 5, 67, 32, 66, 78, 10, 17, 9]

print("Data Awal :", data)
print("MergeSort :", merge_sort(data))