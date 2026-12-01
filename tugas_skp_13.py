import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Set seed agar hasil simulasi konsisten dan dapat direproduksi
np.random.seed(42)

# Direktori kerja saat ini (tempat file CSV dan grafik disimpan)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ==============================================================================
# SOAL 1: Membuat Data Simulasi FPS ke dalam File CSV
# ==============================================================================
# Konfigurasi base FPS sesuai tabel pada soal (halaman 5 & 6)
konfigurasi_fps = {
    "NVIDIA RTX 4090 (DLSS)": {
        "Ultra Performance": 235,
        "DLAA": 48,
        "Balanced": 118,
    },
    "Intel Arc A770 (XeSS)": {
        "Quality": 76,
        "Balanced": 98,
        "Ultra Performance": 192,
    },
    "AMD Radeon RX 7800 XT (FSR)": {
        "Quality": 71,
        "Native AA": 51,
        "Performance": 121,
    },
}

durasi_detik = 180  # 3 menit = 180 detik (interval 1 detik)
std_fluktuasi_fps = 25  # Fluktuasi np.random.normal() 25 FPS

rows_fps = []
for vendor, presets in konfigurasi_fps.items():
    waktu_kumulatif = 0
    for preset, base_fps in presets.items():
        # Generate 180 sampel FPS dengan distribusi normal (mean=base_fps, std=25)
        sampel_fps = np.random.normal(loc=base_fps, scale=std_fluktuasi_fps, size=durasi_detik)
        # Pastikan FPS tidak bernilai negatif dan bulatkan 1 angka di belakang koma
        sampel_fps = np.round(np.clip(sampel_fps, 0, None), 1)

        for detik in range(1, durasi_detik + 1):
            waktu_kumulatif += 1
            rows_fps.append({
                "Vendor": vendor,
                "Preset": preset,
                "Waktu_Detik": detik,
                "Waktu_Kumulatif_Detik": waktu_kumulatif,
                "FPS": sampel_fps[detik - 1],
            })

df_fps = pd.DataFrame(rows_fps)
csv_fps_path = os.path.join(BASE_DIR, "benchmark_fps.csv")
df_fps.to_csv(csv_fps_path, index=False)
print(f"[SOAL 1] Data simulasi FPS berhasil disimpan ke: {csv_fps_path}")
print(f"Total baris data: {len(df_fps)} (9 preset x {durasi_detik} detik)\n")

# ==============================================================================
# SOAL 2: Membaca CSV & Membuat 3 Figure Line Chart (1 Figure per Vendor)
# ==============================================================================
df_fps_read = pd.read_csv(csv_fps_path)

for vendor, presets in konfigurasi_fps.items():
    fig, axes = plt.subplots(nrows=3, ncols=1, figsize=(11, 9), sharex=True)
    fig.suptitle(f"Perbandingan FPS - {vendor} (3 Menit / Preset)", fontsize=14, fontweight="bold")

    colors = ["#1f77b4", "#ff7f0e", "#2ca02c"]
    for idx, preset in enumerate(presets.keys()):
        data_preset = df_fps_read[
            (df_fps_read["Vendor"] == vendor) & (df_fps_read["Preset"] == preset)
        ]
        axes[idx].plot(
            data_preset["Waktu_Detik"],
            data_preset["FPS"],
            color=colors[idx],
            linewidth=1.3,
            label=f"Preset: {preset}",
        )
        axes[idx].set_title(f"Preset: {preset}", fontsize=11, loc="left")
        axes[idx].set_ylabel("FPS")
        axes[idx].grid(True, linestyle="--", alpha=0.5)
        axes[idx].legend(loc="upper right")

    axes[-1].set_xlabel("Waktu (Detik)")
    plt.tight_layout(rect=[0, 0, 1, 0.96])

    # Simpan gambar grafik agar bisa dilihat/dilampirkan juga
    safe_name = vendor.split("(")[0].strip().lower().replace(" ", "_")
    chart_path = os.path.join(BASE_DIR, f"chart_fps_{safe_name}.png")
    fig.savefig(chart_path, dpi=150)
    print(f"[SOAL 2] Grafik disimpan: {chart_path}")

# ==============================================================================
# SOAL 3: Menghitung Rata-Rata FPS Tiap Preset pada Masing-Masing Vendor
# ==============================================================================
print("\n" + "=" * 65)
print("[SOAL 3] RATA-RATA FPS PER VENDOR DAN PRESET")
print("=" * 65)
for vendor, presets in konfigurasi_fps.items():
    print(f"\n{vendor}:")
    for preset in presets.keys():
        subset = df_fps_read[
            (df_fps_read["Vendor"] == vendor) & (df_fps_read["Preset"] == preset)
        ]
        rata_rata = subset["FPS"].mean()
        print(f"  - {preset}: {rata_rata:.1f} FPS")

# ==============================================================================
# SOAL 4: Filter FPS pada Rentang 150 - 240 FPS
# ==============================================================================
print("\n" + "=" * 65)
print("[SOAL 4] FILTER FPS RENTANG 150 - 240 FPS")
print("=" * 65)
for vendor, presets in konfigurasi_fps.items():
    print(f"\n{vendor}:")
    for preset in presets.keys():
        subset = df_fps_read[
            (df_fps_read["Vendor"] == vendor) & (df_fps_read["Preset"] == preset)
        ]
        filtered = subset[(subset["FPS"] >= 150) & (subset["FPS"] <= 240)]["FPS"].tolist()
        if len(filtered) == 0:
            print(f"  - {preset}: 0")
        else:
            angka_str = "; ".join(f"{val:.1f}" for val in filtered)
            print(f"  - {preset} ({len(filtered)} data): {angka_str}")

# ==============================================================================
# SOAL 6: Simulasi & Analisis Core Clock dan Memory Clock (AMD RX 7800 XT)
# ==============================================================================
print("\n" + "=" * 65)
print("[SOAL 6] ANALISIS FREKUENSI (CLOCK) AMD RADEON RX 7800 XT (NATIVE AA)")
print("=" * 65)

base_core_clock = 1600  # MHz
base_memory_clock = 1800  # MHz
std_fluktuasi_clock = 200  # MHz

waktu_detik_clock = np.arange(1, durasi_detik + 1)
core_clock = np.round(
    np.clip(np.random.normal(loc=base_core_clock, scale=std_fluktuasi_clock, size=durasi_detik), 0, None),
    1,
)
memory_clock = np.round(
    np.clip(np.random.normal(loc=base_memory_clock, scale=std_fluktuasi_clock, size=durasi_detik), 0, None),
    1,
)

df_clock = pd.DataFrame({
    "Waktu_Detik": waktu_detik_clock,
    "Core_Clock_MHz": core_clock,
    "Memory_Clock_MHz": memory_clock,
})

csv_clock_path = os.path.join(BASE_DIR, "benchmark_clock.csv")
df_clock.to_csv(csv_clock_path, index=False)
print(f"File CSV clock berhasil disimpan ke: {csv_clock_path}")

# Baca kembali CSV clock menggunakan Pandas untuk analisis
df_clock_read = pd.read_csv(csv_clock_path)

# Hitung mean dan max menggunakan Pandas
core_mean = df_clock_read["Core_Clock_MHz"].mean()
core_max = df_clock_read["Core_Clock_MHz"].max()
mem_mean = df_clock_read["Memory_Clock_MHz"].mean()
mem_max = df_clock_read["Memory_Clock_MHz"].max()

print(f"\nStatistik Core Clock (MHz)   -> Mean: {core_mean:.2f} MHz | Max: {core_max:.2f} MHz")
print(f"Statistik Memory Clock (MHz) -> Mean: {mem_mean:.2f} MHz | Max: {mem_max:.2f} MHz")

# Grafik 6a: Line Chart Terpisah (atas-bawah) untuk Core Clock dan Memory Clock
fig_sep, (ax1, ax2) = plt.subplots(nrows=2, ncols=1, figsize=(11, 7), sharex=True)
fig_sep.suptitle("Frekuensi GPU AMD RX 7800 XT (Native AA) - Terpisah", fontsize=14, fontweight="bold")

ax1.plot(df_clock_read["Waktu_Detik"], df_clock_read["Core_Clock_MHz"], color="#d62728", linewidth=1.3)
ax1.set_title("Core Clock (MHz)", loc="left")
ax1.set_ylabel("Frekuensi (MHz)")
ax1.grid(True, linestyle="--", alpha=0.5)

ax2.plot(df_clock_read["Waktu_Detik"], df_clock_read["Memory_Clock_MHz"], color="#9467bd", linewidth=1.3)
ax2.set_title("Memory Clock (MHz)", loc="left")
ax2.set_xlabel("Waktu (Detik)")
ax2.set_ylabel("Frekuensi (MHz)")
ax2.grid(True, linestyle="--", alpha=0.5)

plt.tight_layout(rect=[0, 0, 1, 0.95])
chart_clock_sep_path = os.path.join(BASE_DIR, "chart_clock_terpisah.png")
fig_sep.savefig(chart_clock_sep_path, dpi=150)
print(f"Grafik clock terpisah disimpan: {chart_clock_sep_path}")

# Grafik 6b: Line Chart Gabungan (satu grafik)
fig_comb, ax_comb = plt.subplots(figsize=(11, 5))
ax_comb.plot(
    df_clock_read["Waktu_Detik"],
    df_clock_read["Core_Clock_MHz"],
    color="#d62728",
    linewidth=1.3,
    label="Core Clock (MHz)",
)
ax_comb.plot(
    df_clock_read["Waktu_Detik"],
    df_clock_read["Memory_Clock_MHz"],
    color="#9467bd",
    linewidth=1.3,
    label="Memory Clock (MHz)",
)
ax_comb.set_title("Perbandingan Core Clock vs Memory Clock - AMD RX 7800 XT (Native AA)", fontsize=13, fontweight="bold")
ax_comb.set_xlabel("Waktu (Detik)")
ax_comb.set_ylabel("Frekuensi (MHz)")
ax_comb.grid(True, linestyle="--", alpha=0.5)
ax_comb.legend(loc="upper right")

plt.tight_layout()
chart_clock_comb_path = os.path.join(BASE_DIR, "chart_clock_gabungan.png")
fig_comb.savefig(chart_clock_comb_path, dpi=150)
print(f"Grafik clock gabungan disimpan: {chart_clock_comb_path}")

# Tampilkan semua figure (akan muncul jendela grafik saat dijalankan interaktif)
plt.show()
