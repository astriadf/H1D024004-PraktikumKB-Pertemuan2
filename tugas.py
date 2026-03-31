#Nama: Astria Dina Fitri
#NIM: H1D024004
#Shift KRS: G
#Shift War: D

# =========================
# Import library
# =========================
import numpy as np                     # Untuk membuat rentang angka
import skfuzzy as fuzz                 # Library logika fuzzy
from skfuzzy import control as ctrl    # Modul untuk sistem kontrol fuzzy
import matplotlib.pyplot as plt        # Untuk menampilkan grafik


# =========================
# Variabel Fuzzy
# =========================
suhu = ctrl.Antecedent(np.arange(0, 41, 1), 'suhu')          
# Variabel input suhu (0–40 derajat)

kelembapan = ctrl.Antecedent(np.arange(0, 101, 1), 'kelembapan')  
# Variabel input kelembapan (0–100%)

kecepatan_kipas = ctrl.Consequent(np.arange(0, 101, 1), 'kecepatan_kipas')       
# Variabel output kecepatan kipas (0–100)


# =========================
# Fungsi Keanggotaan
# =========================
# Suhu: dingin | normal | panas
suhu['dingin'] = fuzz.trimf(suhu.universe, [0, 0, 20])       
suhu['normal'] = fuzz.trimf(suhu.universe, [15, 25, 35])     
suhu['panas'] = fuzz.trimf(suhu.universe, [30, 40, 40])      

# Kelembapan: kering | normal | lembap
kelembapan['kering'] = fuzz.trimf(kelembapan.universe, [0, 0, 50])  
kelembapan['normal'] = fuzz.trimf(kelembapan.universe, [30, 50, 70]) 
kelembapan['lembap'] = fuzz.trimf(kelembapan.universe, [60, 100, 100]) 

# Kecepatan: lambat | sedang | cepat
kecepatan_kipas['lambat'] = fuzz.trimf(kecepatan_kipas.universe, [0, 0, 50])     
kecepatan_kipas['sedang'] = fuzz.trimf(kecepatan_kipas.universe, [30, 50, 70])   
kecepatan_kipas['cepat'] = fuzz.trimf(kecepatan_kipas.universe, [60, 100, 100])  


# =========================
# Aturan Fuzzy (IF-THEN)
# =========================
aturan1 = ctrl.Rule(suhu['dingin'] & kelembapan['kering'], kecepatan_kipas['lambat'])  
# Jika suhu dingin DAN kelembapan kering → kecepatan lambat

aturan2 = ctrl.Rule(suhu['normal'] | kelembapan['normal'], kecepatan_kipas['sedang'])  
# Jika suhu normal ATAU kelembapan normal → kecepatan sedang

aturan3 = ctrl.Rule(suhu['panas'] | kelembapan['lembap'], kecepatan_kipas['cepat'])   
# Jika suhu panas ATAU kelembapan lembap → kecepatan cepat


# =========================
# Sistem Kontrol
# =========================
engine = ctrl.ControlSystem([aturan1, aturan2, aturan3])  
# Menggabungkan semua aturan

system = ctrl.ControlSystemSimulation(engine)      
# Membuat simulasi sistem fuzzy


# =========================
# Input Nilai
# =========================
system.input['suhu']       = float(input("Masukkan suhu (0-40 °C)     : "))
# Input nilai suhu dari pengguna

system.input['kelembapan'] = float(input("Masukkan kelembapan (0-100%): "))
# Input nilai kelembapan dari pengguna


# =========================
# Proses Fuzzy
# =========================
system.compute()
# Proses menghitung berdasarkan input dan aturan fuzzy


# =========================
# Output
# =========================
print("Kecepatan Kipas:", round(system.output['kecepatan_kipas'], 2))
# Menampilkan hasil akhir kecepatan kipas


# =========================
# Visualisasi
# =========================
kecepatan_kipas.view(sim=system)
# Menampilkan grafik hasil fuzzy

plt.show()
# Menampilkan grafik ke layar