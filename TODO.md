# TODO: Gelombang 2 MechUNRI Lab Development

## Overview
Implementasi modul baru untuk Gelombang 2: FluidLab, HeatExchangerLab, MaterialLab, Dashboard KPI, Compare Runs. Tambahan skeleton ThermoLab dan BucklingLab.

## Prioritas Modul
1. **FluidLab**
   - [x] Implementasi head loss (Darcy-Weisbach, Hazen-Williams)
   - [x] Diagram Moody Chart untuk friction factor
   - [x] Simulasi pump vs system curve
   - [x] Output: grafik, tabel, export CSV/Word

2. **HeatExchangerLab**
   - [x] Metode ε-NTU dan LMTD
   - [x] Grafik distribusi temperatur (T-profile)
   - [x] Output effectiveness, tabel, export CSV/Word

3. **MaterialLab**
   - [x] Stress-strain curve dengan input material properties
   - [x] Perhitungan yield strength dan ultimate strength
   - [x] Visualisasi Mohr’s circle
   - [x] Export hasil (grafik, tabel, Word/CSV)

4. **Dashboard KPI**
   - [ ] Modul khusus menampilkan hasil penting dari tiap lab
   - [ ] Visualisasi dengan card/plot ringkas
   - [ ] Export summary

5. **Compare Runs**
   - [ ] Fitur menyimpan beberapa skenario input-output
   - [ ] Opsi membandingkan hasil antar skenario (grafik side-by-side)

## Tambahan Skeleton
6. **ThermoLab**
   - [x] Skeleton render() dengan "Under development"

7. **BucklingLab**
   - [x] Skeleton render() dengan "Under development"

## General Tasks
- [ ] Update main.py dengan integrasi sidebar ke modul baru
- [ ] Tambahkan unit tests di tests/ untuk solvers baru
- [ ] Update README.md dengan fitur terbaru
- [ ] Pastikan branding dan catatan pengembang di setiap modul
- [ ] Integrasi session_state login gimmick di laporan
- [ ] Export CSV/Word di semua modul

## Progress Tracking
- [x] Rencana detail dibuat dan disetujui
- [x] FluidLab: solver dan UI lengkap dengan head loss, Moody chart, pump vs system
- [x] Update main.py dengan integrasi FluidLab
- [x] HeatExchangerLab: solver dan UI lengkap dengan ε-NTU, LMTD, temperature profile
- [x] MaterialLab: solver dan UI lengkap dengan stress-strain curve, Mohr's circle
- [x] ThermoLab: skeleton render() dengan "Under development"
- [x] BucklingLab: skeleton render() dengan "Under development"
