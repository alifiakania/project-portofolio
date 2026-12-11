from tkinter import *
import math
import re
from PIL import Image, ImageTk
from fractions import Fraction

# Menyiapkan window Tkinter
self = Tk()
page_check = 0  # variabel nomor halaman

def StartPage():  # fungsi untuk halaman awal
    global page_check  # menyimpan nilai variabel nomor halaman 
    page_check = 0

    # Mengembalikan ke tampilan halaman awal, saat kembali dari halaman lain
    for widget in self.winfo_children():
        widget.destroy()

    # Membuat label, logo pada window, dan mengatur ukuran window
    self.title("Kalkulator Limit")
    self.iconbitmap('./logo.ico')
    self.geometry(f"{600}x{500}")
    self.config(bg="#155ebf")

    # Membuat frame pada halaman awal
    frame1 = Frame(self,bg="white")
    frame1.pack(padx=10, pady=10, fill="both", expand=True)
    
    #Gambar logo
    gambar = Image.open(r"C:/Users/HP/percobaan/PK/logo1.png")  # Menggunakan Image.open
    resized_image = gambar.resize((100, 100), Image.LANCZOS)  # Mengubah ukuran gambar
    photo = ImageTk.PhotoImage(resized_image)  # Menggunakan ImageTk.PhotoImage
    label_gambar = Label(master=frame1, image=photo, bg="white") 
    label_gambar.pack(pady=30) 
    label_gambar.image = photo  # Menyimpan referensi gambar

    # Label untuk halaman awal
    LARGEFONT = ("Verdana", 35, "bold")
    
    label1 = Label(master=frame1, text="Kalkulator Limit", font=LARGEFONT, bg="white", fg="#2B2B2B")
    label1.pack(pady=5)

    # Tombol untuk ke halaman Limit Aljabar
    button2_image = PhotoImage(file='C:/Users/HP/percobaan/PK/UAS/button aljabar.png')
    button2 = Button(master=frame1, image=button2_image, border=0, borderwidth=0, command=LimitAljabar)
    button2.pack(pady=20)
    button2.image = button2_image

    # Tombol untuk ke halaman Limit Trigonometri 
    button1_image = PhotoImage(file='C:/Users/HP/percobaan/PK/UAS/button trigono.png')
    button1 = Button(master=frame1, image=button1_image, border=0, borderwidth=0, command=LimitTrigono)
    button1.pack(pady=20)
    button1.image = button1_image

    label2 = Label(master=frame1, text="-Alkara-", font=("Verdana", 12, "bold", "italic"), bg="white", fg="#2B2B2B")
    label2.pack(pady=20)

def LimitTrigono():
    global page_check
    page_check = 1  # nilai variabel halaman limit trigonometri
    
    for widget in self.winfo_children():
        widget.destroy()

    FONT1 = ("Verdana", 12, "bold")

    # Label pada halaman limit trigonometri
    self.title("Kalkulator Limit Trigonometri")
    self.iconbitmap('./logo.ico')
    self.geometry(f"{600}x{500}")

    # Frame untuk input pembilang dan penyebut
    frame2 = Frame(self,bg="white")
    frame2.pack(padx=10, pady=10, fill="both", expand=True)

    # Input untuk pembilang
    frame_pembilang = Frame(frame2,bg="white")
    frame_pembilang.pack(fill="x", pady=5)
    Label(master=frame_pembilang, text="Masukkan pembilang (contoh: sin(2x)) ", font=FONT1, anchor="w", bg="white").pack(side="left", padx=(0, 10))
    entry_pembilang = Entry(master=frame_pembilang)
    entry_pembilang.pack(side="left", fill="x", expand=True)

    # Input untuk penyebut
    frame_penyebut = Frame(frame2,bg="white")
    frame_penyebut.pack(fill="x", pady=5)
    Label(master=frame_penyebut, text="Masukkan penyebut (contoh: sin(6x)) ", font=FONT1, bg="white").pack(side="left", padx=(0, 10))
    entry_penyebut = Entry(master=frame_penyebut)
    entry_penyebut.pack(side="left", fill="x", expand=True)

    # Fungsi untuk memperbarui label hasil dan menghitung limit
    def update_result():
        pembilang = entry_pembilang.get()
        penyebut = entry_penyebut.get()
        result_label.config(text=f"lim (x -> 0) f(x) = ({pembilang}) / ({penyebut})")
        hasil.delete("1.0", END)  # Kosongkan output area
        hasil.insert("1.0", limit_trigonometri(pembilang, penyebut))

    # tombol untuk menghitung limit trigonometri
    button3_image = PhotoImage(file='C:/Users/HP/percobaan/PK/UAS/button hasil.png')
    calculate_button = Button(master=frame2, image=button3_image, borderwidth=0, command=update_result)
    calculate_button.pack(pady=20)
    calculate_button.image = button3_image

    # Label hasil
    result_label = Label(master=frame2, text="", font=FONT1)
    result_label.pack(pady=(10, 5))

    # Output area
    global hasil
    hasil = Text(master=frame2, height=7)
    hasil.pack(padx=8, pady=5, fill="x")

    # tombol kembali ke halaman awal
    button4_image = PhotoImage(file='C:/Users/HP/percobaan/PK/UAS/button kembali.png')
    back_button = Button(master=frame2, image=button4_image, borderwidth=0, command=StartPage)
    back_button.pack(pady=20)
    back_button.image = button4_image

    label2 = Label(master=frame2, text="-Alkara-", font=("Verdana", 12, "bold", "italic"), bg="white", fg="#2B2B2B")
    label2.pack(pady=5)

def LimitAljabar():
    global page_check
    page_check = 2
    FONT1 = ("Verdana", 12, "bold")

    for widget in self.winfo_children():
        widget.destroy()

    self.title("Kalkulator Limit Aljabar")
    self.iconbitmap('./logo.ico')
    self.geometry(f"{600}x{500}")

    frame3 = Frame(self, bg="white")
    frame3.pack(padx=10, pady=10, fill="both", expand=True)

    # Frame untuk memasukkan input nilai x
    frame_x1 = Frame(frame3, bg="white")
    frame_x1.pack(fill="x", pady=5)
    Label(master=frame_x1, text="Masukkan nilai x: ", font=FONT1, anchor="nw", bg="white").pack(side="left", padx=(0, 10))
    entry_x = Entry(master=frame_x1)
    entry_x.pack(side="left", fill="x", expand=True)
    
    frame_pembilang1 = Frame(frame3)
    frame_pembilang1.pack(fill="x", pady=5)
    Label(master=frame_pembilang1, text="Masukkan pembilang (contoh: 2x^2) ", font=FONT1, anchor="w", bg="white").pack(side="left", padx=(0, 10))
    entry_pembilang1 = Entry(master=frame_pembilang1)
    entry_pembilang1.pack(side="left", fill="x", expand=True)

    frame_penyebut1 = Frame(frame3)
    frame_penyebut1.pack(fill="x", pady=5)
    Label(master=frame_penyebut1, text="Masukkan penyebut (contoh: x^2) ", font=FONT1, bg="white").pack(side="left", padx=(0, 10))
    entry_penyebut1 = Entry(master=frame_penyebut1)
    entry_penyebut1.pack(side="left", fill="x", expand=True)

    # Fungsi untuk memperbarui label hasil dan menghitung limit
    def update_result():
        pembilang = entry_pembilang1.get()
        penyebut = entry_penyebut1.get()
        x = entry_x.get()
        result_label.config(text=f"lim (x -> {x}) f(x) = ({pembilang}) / ({penyebut})")
        hasil.delete("1.0", END)  # Kosongkan output area
        hasil.insert("1.0", limit_aljabar(x,pembilang, penyebut))

    # tombol untuk menghitung limit trigonometri
    button3_image = PhotoImage(file='C:/Users/HP/percobaan/PK/UAS/button hasil.png')
    calculate_button = Button(master=frame3, image=button3_image, borderwidth=0, command=update_result)
    calculate_button.pack(pady=20)
    calculate_button.image = button3_image

    # Label hasil
    result_label = Label(master=frame3, text="", font=FONT1)
    result_label.pack(pady=(10, 5))

    # Output area
    global hasil
    hasil = Text(master=frame3, height=5)
    hasil.pack(padx=8, pady=5, fill="x")

    # tombol kembali ke halaman awal
    button4_image = PhotoImage(file='C:/Users/HP/percobaan/PK/UAS/button kembali.png')
    back_button = Button(master=frame3, image=button4_image, borderwidth=0, command=StartPage)
    back_button.pack(pady=20)
    back_button.image = button4_image

    label2 = Label(master=frame3, text="-Alkara-", font=("Verdana", 12, "bold", "italic"), bg="white", fg="#2B2B2B")
    label2.pack(pady=5)

def evaluate_trigono(func_str, x_val): 
    # Ubah format input menjadi sesuai dengan module math
    func_str = func_str.replace('^', '**')  # Pangkat
    func_str = func_str.replace('sin', 'math.sin').replace('cos', 'math.cos').replace('tan', 'math.tan')  # Fungsi trigono
    
    # Tambahkan tanda perkalian 
    func_str = re.sub(r'(\d)([a-zA-Z])', r'\1*\2', func_str)
    
    try:
        # Evaluasi fungsi dengan x = 0
        return eval(func_str, {"math": math, "x": x_val})
    except Exception as e:
        # Tampilkan error di log atau output
        print(f"Error in evaluate_trigono: {e}")
        return f"Error evaluating function: {e}"

# fungsi untuk menghitung limit trigonometri
def limit_trigonometri(pembilang_str, penyebut_str, delta=1e-10):  # delta digunakan sebagai nilai kecil yang digunakan untuk mendekati nol dari kiri dan kanan
    # Evaluasi fungsi di titik x = 0 dari kiri dan kanan
    try:
        left_limit = evaluate_trigono(f"({pembilang_str})/({penyebut_str})", -delta)
        right_limit = evaluate_trigono(f"({pembilang_str})/({penyebut_str})", delta)
    except Exception as e:
        hasil.delete(1.0, END)
        hasil.insert(END, f"Error in limit calculation: {e}")
        return

    hasil.delete(1.0, END)
    
    if isinstance(left_limit, str) or isinstance(right_limit, str):
        hasil.insert(END, "Error in limit calculation")
        return

    # Ubah hasil menjadi pecahan jika mungkin
    try:
        left_limit_frac = Fraction(left_limit).limit_denominator()
        right_limit_frac = Fraction(right_limit).limit_denominator()
    except Exception as e:
        hasil.insert(END, f"Error converting to fraction: {e}")
        return

    # Bandingkan limit kiri dan kanan
    if math.isclose(float(left_limit_frac), float(right_limit_frac), rel_tol=1e-9):
        hasil.insert(END, f"Limit: {right_limit_frac}")
    else:
        hasil.insert(END, "Limit does not exist")

def evaluate_aljabar(expr, value):
    expr = re.sub(r'(\w+)\^(\w+)', r'math.pow(\1, \2)', expr)

    # Tambahkan operator '*' antara angka dan variabel
    expr = re.sub(r'(\d)([a-zA-Z])', r'\1*\2', expr)

    try:
        # Mengganti 'x' dengan nilai yang diberikan
        return eval(expr.replace('x', str(value)))
    except Exception as e:
        return str(e)

def limit_aljabar(x_str, pembilang_str1, penyebut_str1):
    try:
        x = float(x_str)  # Mengonversi input x menjadi float
    except ValueError:        
        hasil.delete(1.0, END)
        hasil.insert(END, "Masukkan nilai x yang valid")
        return

    delta = 1e-10
    left_limit = evaluate_aljabar(f"({pembilang_str1})/({penyebut_str1})", x - delta)
    right_limit = evaluate_aljabar(f"({pembilang_str1})/({penyebut_str1})", x + delta)

    # Clear previous results
    hasil.delete(1.0, END)

    if isinstance(left_limit, str) or isinstance(right_limit, str):
        hasil.insert(END, "Error in limit calculation")
        return

    # Convert results to fractions
    left_limit_frac = Fraction(left_limit).limit_denominator()
    right_limit_frac = Fraction(right_limit).limit_denominator()

    if math.isclose(float(left_limit_frac), float(right_limit_frac), rel_tol=1e-9):
        hasil.insert(END, f"Limit: {right_limit_frac}")
    else:
        hasil.insert(END, "Limit does not exist")

# Run the application
StartPage()  # Menampilkan halaman awal saat aplikasi dijalankan
self.mainloop()
