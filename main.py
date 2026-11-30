import flet as ft

SALDO_MINIMAL_URGENT = 100000

def main(page: ft.Page):
    page.title = "PocketBudget"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.scroll = "auto"
    page.padding = 20

    data = page.client_storage.get("pocketbudget_data") or {"saldo": 0, "riwayat": []}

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
        page.snack_bar = ft.SnackBar(ft.Text(teks, color="white"), bgcolor=warna)
        page.snack_bar.open = True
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

        page.client_storage.set("pocketbudget_data", data)
        input_jumlah.value = ""
        input_ket.value = ""
        perbarui_tampilan()

    def reset_data(e):
        data["saldo"] = 0
        data["riwayat"] = []
        page.client_storage.set("pocketbudget_data", data)
        perbarui_tampilan()
        tampilkan_pesan("Semua data berhasil direset.", "#374151")

    page.add(
        ft.Container(
            content=ft.Column([
                ft.Text("PocketBudget.", size=24, weight="bold", color="white"),
                ft.Text("Proteksi Dana Urgent Min. Rp 100.000", size=12, color="#dbeafe")
            ]),
            bgcolor="#2563eb", padding=20, border_radius=12
        ),
        ft.Container(
            content=ft.Column([
                ft.Text("SALDO SAAT INI", size=12, color="grey"),
                txt_saldo
            ]),
            bgcolor="#f8fafc", padding=16, border_radius=10, border=ft.border.all(1, "#e2e8f0")
        ),
        input_jumlah,
        input_ket,
        ft.Row([
            ft.ElevatedButton("+ Pemasukan", bgcolor="#16a34a", color="white", expand=True,
                              on_click=lambda _: proses_transaksi("Pemasukan")),
            ft.ElevatedButton("- Pengeluaran", bgcolor="#dc2626", color="white", expand=True,
                              on_click=lambda _: proses_transaksi("Pengeluaran")),
        ]),
        ft.TextButton("Reset Semua Data", on_click=reset_data),
        ft.Divider(),
        ft.Text("Riwayat Transaksi", size=16, weight="bold"),
        list_riwayat
    )
    perbarui_tampilan()

ft.app(target=main)