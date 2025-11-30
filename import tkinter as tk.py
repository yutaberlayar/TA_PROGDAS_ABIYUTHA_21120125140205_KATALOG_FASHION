import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

# Kelas Kasir menggunakan OOP
class KasirApp:
    def __init__(self, root):
        # Inisialisasi root
        self.root = root
        self.root.title("Program Kasir Menu Makanan dan Minuman")
        self.root.geometry("400x550")
        
        # Membuat Canvas sebagai background
        self.canvas = tk.Canvas(root, width=400, height=550)
        self.canvas.pack(fill="both", expand=True)

        # Menambahkan gambar background
        self.bg_image = Image.open("money1.jpg")  # Ganti dengan path gambar Anda
        self.bg_image = self.bg_image.resize((400, 550), Image.Resampling.LANCZOS)
        self.bg_photo = ImageTk.PhotoImage(self.bg_image)
        self.canvas.create_image(0, 0, image=self.bg_photo, anchor=tk.NW)

        # Daftar menu makanan dan minuman beserta harganya
        self.menu_items = {
            "Nasi Goreng Rp. 25.000": 25000,
            "Mie Goreng Rp. 20.000": 20000,
            "Ayam Penyet Rp. 30.000": 30000,
            "Es Teh Rp. 5000": 5000,
            "Kopi Rp. 15.000": 15000,
            "Jus Jeruk Rp. 12.000": 12000
        }
        
        # Tipe data untuk menyimpan item yang dipilih dan harga
        self.selected_items = []
        self.item_prices = []

        # Komponen GUI di atas Canvas
        self.create_widgets()

        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
       
    def create_widgets(self):
        # Label untuk pilih menu
        label_pilih_menu = tk.Label(self.root, text="Pilih Menu", bg='white')
        label_pilih_menu.place(x=10, y=10, anchor="nw", width=380, height=30)

        # OptionMenu untuk memilih menu makanan dan minuman
        self.menu_var = tk.StringVar()
        self.menu_var.set(list(self.menu_items.keys())[0])  # Set default menu
        self.menu_option = tk.OptionMenu(self.root, self.menu_var, *self.menu_items.keys())
        self.menu_option.place(x=10, y=50, width=380, height=30)

        # Label untuk jumlah
        label_jumlah = tk.Label(self.root, text="Jumlah", bg='white')
        label_jumlah.place(x=10, y=90, width=380, height=30)

        # Spinbox untuk memilih jumlah
        self.quantity = tk.Spinbox(self.root, from_=1, to=10, width=5)
        self.quantity.place(x=10, y=130, width=380, height=30)

        # Tombol Tambah Menu
        self.button_add = tk.Button(self.root, text="Tambah Menu", command=self.add_item)
        self.button_add.place(x=10, y=170, width=380, height=40)

        # Tombol Hapus Menu yang dipilih
        self.button_remove = tk.Button(self.root, text="Hapus Menu yang Dipilih", command=self.remove_item)
        self.button_remove.place(x=10, y=220, width=380, height=40)

        # Label untuk daftar menu
        label_daftar_menu = tk.Label(self.root, text="Daftar Menu Makanan dan Minuman", bg='white')
        label_daftar_menu.place(x=10, y=270, width=380, height=30)
        
        self.text_items = tk.Listbox(self.root, height=10, width=40, selectmode=tk.SINGLE)
        self.text_items.place(x=10, y=310, width=380, height=100)

        # Tombol Total dan Reset
        self.button_total = tk.Button(self.root, text="Hitung Total", command=self.calculate_total)
        self.button_total.place(x=10, y=420, width=180, height=40)

        self.button_reset = tk.Button(self.root, text="Reset", command=self.reset)
        self.button_reset.place(x=210, y=420, width=180, height=40)

        # Label untuk menampilkan total harga
        self.label_total = tk.Label(self.root, text="Total: Rp 0", bg='white')
        self.label_total.place(x=10, y=470, width=380, height=30)

    # Method untuk menambah menu ke daftar belanja
    def add_item(self):
        item = self.menu_var.get()  # Mendapatkan menu yang dipilih
        try:
            quantity = int(self.quantity.get())  # Mendapatkan jumlah yang dipilih
        except ValueError:
            messagebox.showerror("Error", "Masukkan jumlah yang valid!")
            return
        
        if item and quantity > 0:
            total_price = self.menu_items[item] * quantity  # Menghitung total harga untuk item
            # Menampilkan item dengan total harga
            self.selected_items.append(f"{item}: Rp {total_price:,.0f}")
            self.item_prices.append(total_price)
            self.update_item_list()
        else:
            messagebox.showerror("Error", "Nama menu dan jumlah tidak boleh kosong atau negatif!")

    # Method untuk memperbarui daftar menu
    def update_item_list(self):
        self.text_items.delete(0, tk.END)  # Menghapus semua item di listbox
        for item in self.selected_items:
            self.text_items.insert(tk.END, item)  # Menambah item ke listbox

    # Method untuk menghitung total belanja
    def calculate_total(self):
        if not self.item_prices:
            messagebox.showinfo("Info", "Daftar menu kosong!")
            return
        total = sum(self.item_prices)
        self.label_total.config(text=f"Total: Rp {total:,.0f}")

    # Method untuk mereset aplikasi
    def reset(self):
        self.selected_items.clear()
        self.item_prices.clear()
        self.text_items.delete(0, tk.END)
        self.label_total.config(text="Total: Rp 0")
        self.quantity.delete(0, tk.END)
        messagebox.showinfo("Info", "Aplikasi telah direset!")
    def remove_item(self):
        try:
            selected_index = self.text_items.curselection()  # Mendapatkan index item yang dipilih
            if selected_index:
                selected_index = selected_index[0]  # Mengambil index pertama dari selection
                del self.selected_items[selected_index]
                del self.item_prices[selected_index]
                self.update_item_list() 
                messagebox.showinfo("Info", "Menu telah dihapus!")
            else:
                messagebox.showerror("Error", "Pilih menu yang ingin dihapus terlebih dahulu!")
        except Exception as e:
            messagebox.showerror("Error", f"Terjadi kesalahan: {str(e)}")
       
            # Spinbox untuk memilih jumlah
    
    def on_closing(self):
        result = messagebox.askyesno("Konfirmasi", "Apakah Anda yakin ingin menutup aplikasi?")
        if result:
            self.root.quit()  
        else:
            pass  


# Main Program
if __name__ == "__main__":
    root = tk.Tk()
    app = KasirApp(root) 
    root.mainloop()