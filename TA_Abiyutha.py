import tkinter as tk  #GUI
from tkinter import ttk, messagebox
from typing import List, Dict, Optional
from PIL import Image, ImageTk, ImageDraw
import os

    #OOP 2: Inheritance + Polymorphism
class FashionItem:
    def __init__(self, name: str, category: str, price: float, stock: int, image_path: Optional[str] = None):
        self.name, self.category, self.price, self.stock, self.image_path = name, category, price, stock, image_path
    def get_info(self) -> str:
        return f"{self.name} ({self.category}) - Rp {self.price:,.0f}"
    def get_image_path(self) -> Optional[str]:
        return self.image_path

class PremiumItem(FashionItem):
    def __init__(self, name: str, category: str, price: float, stock: int, discount: float, image_path: Optional[str] = None):
        super().__init__(name, category, price, stock, image_path)
        self.discount = discount
    def get_info(self) -> str:
        return f"{self.name} ({self.category}) - Rp {self.price * (1 - self.discount):,.0f} [DISKON {self.discount*100:.0f}%]"

# Stack dan Queue
class HistoryStack:
    def __init__(self):
        self.stack: List[str] = []
    def push(self, item: str):
        self.stack.append(item)
    def peek_all(self) -> List[str]:
        return list(reversed(self.stack))

class WishlistQueue:
    def __init__(self):
        self.queue: List[str] = []
    def enqueue(self, item: str):
        self.queue.append(item)
    def dequeue(self) -> Optional[str]:
        return self.queue.pop(0) if self.queue else None
    def get_all(self) -> List[str]:
        return self.queue.copy()

class LoginWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Login Fashion App")
        self.root.geometry("300x200")
        tk.Label(root, text="Username").pack()
        self.username_entry = tk.Entry(root)
        self.username_entry.pack()
        tk.Label(root, text="Password").pack()
        self.password_entry = tk.Entry(root, show="*")
        self.password_entry.pack()
        tk.Button(root, text="Login", command=self.check_login).pack(pady=5)
        self.correct_username, self.correct_password = "RiotVeil", "Pope123"
    
        # Pengkondisian
    def check_login(self):
        if self.username_entry.get() == self.correct_username and self.password_entry.get() == self.correct_password:
            self.root.destroy()
            FashionApp(tk.Tk()).root.mainloop()
        else:
            messagebox.showerror("Error", "Username atau password salah!")
class FashionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Platform Fashion")
        self.root.geometry("800x600")
        self.cart_items: List[Dict] = []
        self.fashion_items: List[FashionItem] = []
        self.history_stack = HistoryStack()
        self.wishlist_queue = WishlistQueue()
        self.total_price = 0.0
        self.base_dir = os.path.dirname(os.path.abspath(__file__))
        self.setup_ui()
        self.load_items()
    
    def setup_ui(self):
        tk.Label(self.root, text="🛍️ Platform Fashion", font=("Arial", 16)).pack(pady=10)
        main_frame = tk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        left_frame = tk.Frame(main_frame)
        left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=5)
        
        tk.Label(left_frame, text="Pilih Item").pack(pady=5)
        self.item_var = tk.StringVar()
        self.item_combo = ttk.Combobox(left_frame, textvariable=self.item_var, state="readonly", width=30)
        self.item_combo.pack(pady=5)
        self.item_combo.bind("<<ComboboxSelected>>", self.on_item_selected)
        
        tk.Label(left_frame, text="Jumlah").pack(pady=5)
        self.quantity_entry = tk.Entry(left_frame, width=15)
        self.quantity_entry.pack(pady=5)
        self.quantity_entry.insert(0, "1")
        
        tk.Button(left_frame, text="Tambah Cart", command=self.add_to_cart).pack(pady=3, fill=tk.X)
        tk.Button(left_frame, text="Tambah Wishlist", command=self.add_to_wishlist).pack(pady=3, fill=tk.X)
        tk.Button(left_frame, text="Hitung Total", command=self.calculate_total).pack(pady=3, fill=tk.X)
        tk.Button(left_frame, text="History", command=self.show_history).pack(pady=3, fill=tk.X)
        tk.Button(left_frame, text="Show Wishlist", command=self.show_wishlist).pack(pady=3, fill=tk.X)
        
        tk.Label(left_frame, text="Keranjang", font=("Arial", 12, "bold")).pack(pady=(10, 5))
        self.cart_listbox = tk.Listbox(left_frame, height=10, width=35)
        self.cart_listbox.pack(pady=5)
        self.total_label = tk.Label(left_frame, text="Total: Rp 0", font=("Arial", 10, "bold"))
        self.total_label.pack(pady=5)
        
        right_frame = tk.Frame(main_frame, relief=tk.SUNKEN, borderwidth=2)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=5)
        tk.Label(right_frame, text="Preview", font=("Arial", 12)).pack(pady=5)
        self.image_label = tk.Label(right_frame, text="Pilih item", bg="white")
        self.image_label.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    def load_items(self):
        image_dir = "images"
        if not os.path.exists(image_dir):
            os.makedirs(image_dir)
        self.fashion_items = [
            FashionItem("Jaket Denim", "Outerwear", 450000, 10, os.path.join("images", "Jaket Denim.png")),
            FashionItem("Kemeja Formal", "Shirt", 350000, 15, os.path.join("images", "Kemeja Formal.jpg")),
            FashionItem("Tas Kulit", "Bag", 550000, 5, os.path.join("images", "Tas Kulit.jpg")),
            PremiumItem("Dress Premium", "Dress", 800000, 3, 0.20, os.path.join("images", "Dress Premium.jpg")),
        ]
        self.item_combo['values'] = [item.get_info() for item in self.fashion_items]
    
    def on_item_selected(self, event=None):
        item_index = self.item_combo.current()
        if 0 <= item_index < len(self.fashion_items):
            self.display_image(self.fashion_items[item_index])
    
    def display_image(self, item: FashionItem):
        try:
            image_path = item.get_image_path()
            if image_path:
                full_path = os.path.join(self.base_dir, image_path)
                if os.path.exists(full_path):
                    img = Image.open(full_path)
                    img.thumbnail((400, 400), Image.Resampling.LANCZOS)
                    photo = ImageTk.PhotoImage(img)
                    self.image_label.config(image=photo, text="")
                    self.image_label.image = photo
                else:
                    img = Image.new("RGB", (200, 200), "#ccc")
                    draw = ImageDraw.Draw(img)
                    draw.text((10, 10), f"{item.name}\n{item.category}\n(Gambar tidak ditemukan)", fill="black")
                    photo = ImageTk.PhotoImage(img)
                    self.image_label.config(image=photo, text="")
                    self.image_label.image = photo
            else:
                img = Image.new("RGB", (200, 200), "#ccc")
                draw = ImageDraw.Draw(img)
                draw.text((10, 10), f"{item.name}\n{item.category}\n(Tidak ada gambar)", fill="black")
                photo = ImageTk.PhotoImage(img)
                self.image_label.config(image=photo, text="")
                self.image_label.image = photo
        except Exception as e:
            self.image_label.config(image="", text=f"{item.name}\n{item.category}\n(Error: {str(e)})")
    
    def add_to_cart(self):
        selected = self.item_var.get()
        if not selected:
            messagebox.showwarning("Warning", "Pilih item!")
            return
        quantity_str = self.quantity_entry.get().strip()
        if not quantity_str:
            messagebox.showerror("Error", "Masukkan jumlah!")
            return
        try:
            quantity = int(quantity_str)
            if quantity <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Jumlah harus angka positif!")
            return
        item_index = self.item_combo.current()
        if not (0 <= item_index < len(self.fashion_items)):
            messagebox.showerror("Error", "Item tidak valid!")
            return
        selected_item = self.fashion_items[item_index]
        if quantity > selected_item.stock:
            messagebox.showerror("Error", f"Stock tidak cukup! Tersedia: {selected_item.stock}")
            return
        final_price = selected_item.price * (1 - getattr(selected_item, 'discount', 0))
        total = final_price * quantity
        
            # Variabel / Tipe Data & Array (List)
        self.cart_items.append({'name': selected_item.name, 'total': total})
        self.history_stack.push(f"{selected_item.name} x{quantity} - Rp {total:,.0f}")
        self.cart_listbox.insert(tk.END, f"{selected_item.name} x{quantity} = Rp {total:,.0f}")
        self.quantity_entry.delete(0, tk.END)
        self.update_total()
        messagebox.showinfo("Success", "Ditambahkan!")
    
    def update_total(self):
        self.total_price = sum(item['total'] for item in self.cart_items)
        self.total_label.config(text=f"Total: Rp {self.total_price:,.0f}", font=("Arial", 12, "bold"))
    
    def calculate_total(self):
        if not self.cart_items:
            messagebox.showwarning("Warning", "Cart kosong!")
            return
        self.update_total()
        messagebox.showinfo("Total", f"Total belanja: Rp {self.total_price:,.0f}")
    
    def add_to_wishlist(self):
        selected = self.item_var.get()
        if not selected:
            messagebox.showwarning("Warning", "Pilih item!")
            return
        item_index = self.item_combo.current()
        if not (0 <= item_index < len(self.fashion_items)):
            messagebox.showerror("Error", "Item tidak valid!")
            return
        item = self.fashion_items[item_index]
        self.wishlist_queue.enqueue(item.get_info())
        messagebox.showinfo("Success", "Ditambahkan ke wishlist!")
    
    def show_history(self):
        history = self.history_stack.peek_all()
        msg = "History:\n" + "\n".join(history) if history else "Kosong"
        messagebox.showinfo("History", msg)
    
    def show_wishlist(self):
        wishlist = self.wishlist_queue.get_all()
        msg = "Wishlist:\n" + "\n".join(wishlist) if wishlist else "Kosong"
        messagebox.showinfo("Wishlist", msg)

if __name__ == "__main__":
    root = tk.Tk()
    LoginWindow(root)
    root.mainloop()
