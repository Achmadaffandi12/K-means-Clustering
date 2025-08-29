import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from mpl_toolkits.mplot3d import Axes3D

def baca_tabl_per_kolom(file_path):
    with open(file_path, "r") as f:
        lines = [line.strip().split() for line in f if line.strip()]

    # header
    header = lines[0]
    data = lines[1:]

    # buat dictionary
    kolom = {h: [] for h in header}

    # isi dictionary
    for row in data:
        for i, h in enumerate(header):
            nilai = row[i]
            if nilai.isdigit():
                kolom[h].append(int(nilai))
            else:
                kolom[h].append(nilai)
    return kolom


# Baca data
data = "DATA/data3.txt"
hasil = baca_tabl_per_kolom(data)

# Ambil kolom numerik
x = hasil["berat_badan"]
y = hasil["tinggi_badan"]
z = hasil["lingkar_pinggang"]
s = hasil["tekanan_darah"]

# ------------------ NO 2 : SEBARAN DATA ------------------
plt.figure(figsize=(7,5))
plt.scatter(x, y, c='blue', alpha=0.6)
plt.title("Sebaran Data (Berat vs Tinggi)")
plt.xlabel("Berat Badan")
plt.ylabel("Tinggi Badan")
plt.show()

# ------------------ NO 3 : KELOMPOKKAN 4 CLUSTER ------------------
data_points = list(zip(x, y, z, s))
kmeans = KMeans(n_clusters=4, random_state=0)
labels = kmeans.fit_predict(data_points)

# ------------------ NO 4 : DAFTAR ANGGOTA PER KELOMPOK ------------------
kelompok = {i: [] for i in range(4)}
for idx, label in enumerate(labels):
    kelompok[label].append(hasil["nama"][idx])

for k in kelompok:
    print(f"\nKelompok {k+1}:")
    for nama in kelompok[k][:10]: 
        print("-", nama)

# ------------------ NO 5 : GRAFIK 3D ------------------
fig = plt.figure(figsize=(8,6))
ax = fig.add_subplot(111, projection='3d')

ax.scatter(x, y, z, c=labels, cmap="rainbow", s=50)

ax.set_xlabel("Berat Badan")
ax.set_ylabel("Tinggi Badan")
ax.set_zlabel("Lingkar Pinggang")
plt.title("Clustering Data dalam 3D")
plt.show()
