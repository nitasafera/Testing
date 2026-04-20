antrian = ["budi","sari","dian","eko"]
#akses satu elemen berdasarkan index           
print("pelanggan pertama :", antrian[0])
#index 0 = depan           
print("pelanggan terakhir :", antrian[-1])
#index -1 = belakang           
print("pelanggan ke-3 :", antrian[2])
#index 2 # akses panjang antrian      
print("jumlah antrian :", len(antrian))
#akses seluruh isi (looping)      
print("\nDaftar antrian:")
for i, nama in enumerate(antrian):
    print(f" [{i}] {nama}")
      
#cek apakah seseorang ada di antrian
print("\nApakah sari ada di antrian?", "sari" in antrian)
print("Apakah tono ada di antrian?", "tono" in antrian)

print(antrian[1:4])
print(antrian[1:3])
      
