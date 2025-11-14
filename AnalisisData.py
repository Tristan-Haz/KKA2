import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv('nilai_siswa.csv')
print("Info")
print(data.info())
print()

print("Head")
print(data.head())
print()

print("Describe")
print(data.describe())
print()

print("Rata-Rata Nilai")
print("Rata-rata:", data['Nilai'].mean())
print()

print("Median Nilai")
print("Median:", data['Nilai'].median())
print()

print("Modus Nilai")
print ("Modus:", data['Nilai'].mode()[0])
print()

print("Nilai Matematika")
matematika = data[data['Mapel'] == 'Matematika']
print(matematika)
print()

print("Nilai Bahasa Inggris")
binggris = data[data['Mapel'] == 'Bahasa Inggris']
print(binggris)
print()

print("Nilai Bahasa Indonesia")
bindonesia = data[data['Mapel'] == 'Bahasa Indonesia']
print(bindonesia)
print()

print("Nilai Produktif")
produktif = data[data['Mapel'] == 'Produktif']
print(produktif)
print()

print("Nilai Maksimum dan Minimum per Mata Pelajaran")
print(data.groupby('Mapel')['Nilai'].agg(['max','min']))
print()

rata = data.groupby('Mapel')['Nilai'].mean()
rata.plot(kind='bar')
plt.title('Rata-Rata Nilai per Mapel')
plt.xlabel('Mata Pelajaran')
plt.ylabel('Nilai Rata-Rata')
plt.show()

sns.boxplot(x='Mapel', y='Nilai', data=data)
plt.title('Sebaran Nilai per Mata Pelajaran')
plt.show()