import flet as ft
import json
import os

SALDO_MINIMAL_URGENT = 100000
FILE_DATA = "pocketbudget_data.json"

def muat_data():
    if os.path.exists(FILE_DATA):
        try:
            with open(FILE_DATA, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {"saldo": 0, "riwayat": []}

def simpan_data(data):
    try:
        with open(FILE_DATA, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except Exception:
        pass

def main(page: ft.Page):
    page.title = "PocketBudget"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.scroll = "auto"
    page.padding = 20

    data = muat_data()

    txt_saldo = ft.Text(f"Rp {data['saldo']:,.0f}", size=28, weight="bold", color="#1e3a8a")
    input_jumlah = ft.TextField(label="Jumlah (Rp)", keyboard_type=ft.KeyboardType.NUMBER)
    input_ket = ft.TextField(label="Keterangan / Keperluan")
    list_riwayat = ft.Column(spacing=8)

    def perbarui_tampilan():
        txt_saldo.value = f"Rp {data['saldo']:,.0f}"
        list_riwayat.controls.clear()
        for item in reversed(data["riwayat"]):
            warna = "#16a34a" if item["jenis"] == "Pemasukan" else "#dc2626"
            tanda = "+" if item["jenis"] == "Pemasukan" else "-"
            list_riwayat.controls.append(
                ft.Container(
                    content=ft.Row([
                        ft.Column([
                            ft.Text(item["keterangan"], weight="bold", size=14),
                            ft.Text(item["jenis"], size=12, color="grey")
                        ], expand=True),
                        ft.Text(f"{tanda} Rp {item['jumlah']:,.0f}", color=warna, weight="bold")
                    ]),
                    padding=12,
                    border=ft.border.all(1, "#e5e7eb"),
                    border_radius=8
                )
            )
        page.update()

    def tampilkan_pesan(teks, warna):
        page.overlay.clear()
        sb = ft.SnackBar(ft.Text(teks, color="white"), bgcolor=warna, open=True)
        page.overlay.append(sb)
        page.update()

    def proses_transaksi(jenis):
        raw = (input_jumlah.value or "").replace(".", "").replace(",", "").strip()
        ket = (input_ket.value or "").strip() or "Tanpa keterangan"

        try:
            jumlah = float(raw)
            if jumlah <= 0:
                raise ValueError
        except ValueError:
            tampilkan_pesan("Masukkan nominal angka yang valid!", "#dc2626")
            return

        if jenis == "Pemasukan":
            data["saldo"] += jumlah
            data["riwayat"].append({"jenis": "Pemasukan", "jumlah": jumlah, "keterangan": ket})
            tampilkan_pesan(f"Pemasukan Rp {jumlah:,.0f} berhasil dicatat.", "#16a34a")
        else:
            sisa = data["saldo"] - jumlah
            if sisa < SALDO_MINIMAL_URGENT:
                tampilkan_pesan(f"Ditolak! Minimal saldo Rp {SALDO_MINIMAL_URGENT:,.0f} harus disisakan untuk URGENT.", "#dc2626")
                return
            if sisa == SALDO_MINIMAL_URGENT:
                tampilkan_pesan("PERINGATAN: Saldo pas Rp 100.000 (Batas Urgent)!", "#d97706")
            else:
                tampilkan_pesan(f"Pengeluaran Rp {jumlah:,.0f} berhasil dicatat.", "#16a34a")

            data["saldo"] = sisa
            data["riwayat"].append({"jenis": "Pengeluaran", "jumlah": jumlah, "keterangan": ket})

        simpan_data(data)
        input_jumlah.value = ""
        input_ket.value = ""
        perbarui_tampilan()

    def reset_data(e):
        data["saldo"] = 0
        data["riwayat"] = []
        simpan_data(data)
        perbarui_tampilan()
        tampilkan_pesan("Semua data berhasil direset.", "#374151")

    page.add(
        ft.Text("PocketBudget", size=22, weight="bold", color="#1e3a8a"),
        ft.Container(
            content=ft.Column([
                ft.Text("Saldo Saat Ini", size=14, color="grey"),
                txt_saldo,
                ft.Text(f"Batas Aman Urgent: Rp {SALDO_MINIMAL_URGENT:,.0f}", size=12, color="#d97706")
            ]),
            padding=16,
            bgcolor="#eff6ff",
            border_radius=12
        ),
        input_jumlah,
        input_ket,
        ft.Row([
            ft.Button("+ Pemasukan", bgcolor="#16a34a", color="white", expand=True,
                      on_click=lambda _: proses_transaksi("Pemasukan")),
            ft.Button("- Pengeluaran", bgcolor="#dc2626", color="white", expand=True,
                      on_click=lambda _: proses_transaksi("Pengeluaran")),
        ]),
        ft.TextButton("Reset Semua Data", on_click=reset_data),
        ft.Divider(),
        ft.Text("Riwayat Transaksi", size=16, weight="bold"),
        list_riwayat
    )
    perbarui_tampilan()

ft.run(main)