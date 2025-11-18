import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Baca dataset
data = pd.read_csv('nilai_siswa.csv', sep=';')

# 2. Informasi dataset
print("=== INFO DATA ===")
print(data.info())

# 3. Tampilkan 5 data pertama
print("\n=== 5 DATA PERTAMA ===")
print(data.head())

# 4. Statistik deskriptif
print("\n=== STATISTIK DESKRIPTIF ===")
print(data.describe())

# 5. Rata-rata, Median, Modus
print("\n=== UKURAN PEMUSATAN ===")
print("Rata-rata:", data["Nilai"].mean())
print("Median:", data["Nilai"].median())
print("Modus:", data["Nilai"].mode()[0])

# 6. Nilai per mata pelajaran
matematika = data[data['Matpel'] == 'Matematika']
b_indonesia = data[data['Matpel'] == 'Bahasa Indonesia']
b_inggris = data[data['Matpel'] == 'Bahasa Inggris']
produktif = data[data['Matpel'] == 'Produktif']

print("\n=== NILAI MATEMATIKA ===")
print(matematika)

print("\n=== NILAI BAHASA INDONESIA ===")
print(b_indonesia)

print("\n=== NILAI BAHASA INGGRIS ===")
print(b_inggris)

print("\n=== NILAI PRODUKTIF ===")
print(produktif)

# 7. Nilai max & min per mapel
print("\n=== NILAI MAX & MIN PER MAPEL ===")
print(data.groupby('Matpel')['Nilai'].agg(['max', 'min']))

# 8. Grafik batang rata-rata nilai per mapel
rata = data.groupby('Matpel')['Nilai'].mean()
rata.plot(kind='bar')
plt.title('Rata-Rata Nilai per Mapel')
plt.xlabel('Mata Pelajaran')
plt.ylabel('Nilai Rata-Rata')
plt.show()

# 9. Grafik boxplot
sns.boxplot(x='Matpel', y='Nilai', data=data)
plt.title('Sebaran Nilai per Mata Pelajaran')
plt.show()
