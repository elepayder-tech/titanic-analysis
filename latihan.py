import pandas as pd
import matplotlib.pyplot as plt
#1.load data
df=pd.read_csv("tested.csv")
print("=== ANALISIS DATA TITANIC ===")
print(f"Total penumpang: {len(df)}")
#2. Data cleansing
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Fare"]=df["Fare"].fillna(df["Fare"].mean())
df["Cabin"]= df["Cabin"].fillna("Unknown")
print("Data berhasil dibersihkan!")
#3.Satistik dasar
print(f"\nTingkat keselamatan:{df['Survived'].mean()*100:.1f}%")
print(f"rata-rata umur : {df['Age'].mean():.1f} tahun")
print(f"Rata-rata harga tiket:${df['Fare'].mean():.2f}")
#4.Visualisasi
fig,axes=plt.subplots(1,2, figsize=(12,5))
#Grafik 1 - Selamat vs Tidak
survived = df["Survived"].value_counts()
axes[0].bar(["Tidak Selamat","selamat"],survived.values,color=["red","green"])
axes[0].set_title("Selamat vs Tidak selamat")
axes[0].set_ylabel("Jumlah")

#Grafik 2 - Per Kelas
kelas = df.groupby("Pclass")["Survived"].mean()*100
axes[1].bar(["Kelas 1","Kelas 2","kelas 3"],kelas.values,color=["gold","silver","brown"])
axes[1].set_title("% Selamat per Kelas")
axes[1].set_ylabel("% Selamat")
plt.suptitle("Analisis Data Titanic")
plt.tight_layout()
plt.savefig("analisis_titanic.png",dpi=150)
print("\nGrafik disimpan!")