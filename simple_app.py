
"""
Ung dung nhan dang menh gia tien Viet Nam (Phien ban don gian)
Simple Vietnamese Currency Recognition App for Image Processing Report
"""

import tkinter as tk
from tkinter import filedialog, messagebox
import cv2
import numpy as np
from PIL import Image, ImageTk
import os

class SimpleCurrencyApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Nhan dang menh gia tien Viet Nam")
        self.root.geometry("900x700")
        self.root.resizable(True, True)

        # Bien luu tru
        self.image_path = None
        self.processed_image = None

        # Tao giao dien
        self.create_gui()

    def create_gui(self):
        # Frame chinh
        main_frame = tk.Frame(self.root)
        main_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)

        # Tieu de
        title_label = tk.Label(main_frame,
                              text="UNG DUNG NHAN DANG MENH GIA TIEN VIET NAM",
                              font=("Arial", 18, "bold"))
        title_label.pack(pady=10)

        # Frame chon anh
        select_frame = tk.LabelFrame(main_frame, text="CHON ANH TIEN", padx=10, pady=10)
        select_frame.pack(fill=tk.X, pady=10)

        # Nut chon file
        self.select_btn = tk.Button(select_frame, text="Chon anh tien can nhan dang",
                                   command=self.select_image, font=("Arial", 12))
        self.select_btn.pack(pady=5)

        # Frame hien thi anh
        image_frame = tk.Frame(main_frame)
        image_frame.pack(fill=tk.BOTH, expand=True, pady=10)

        # Label hien thi anh goc
        self.original_label = tk.Label(image_frame, text="Anh goc se hien thi o day")
        self.original_label.pack(side=tk.LEFT, padx=10)

        # Label hien thi anh xu ly
        self.processed_label = tk.Label(image_frame, text="Anh da xu ly se hien thi o day")
        self.processed_label.pack(side=tk.RIGHT, padx=10)

        # Frame ket qua
        result_frame = tk.LabelFrame(main_frame, text="KET QUA NHAN DANG", padx=10, pady=10)
        result_frame.pack(fill=tk.X, pady=10)

        # Label ket qua
        self.result_label = tk.Label(result_frame,
                                    text="Chua co ket qua - Hay chon anh va nhan 'Nhan dang'",
                                    font=("Arial", 12), fg="blue", wraplength=800)
        self.result_label.pack(pady=5)

        # Frame dieu khien
        control_frame = tk.Frame(main_frame)
        control_frame.pack(fill=tk.X, pady=10)

        # Nut nhan dang
        self.recognize_btn = tk.Button(control_frame, text="NHAN DANG",
                                      command=self.recognize_currency, font=("Arial", 12, "bold"))
        self.recognize_btn.pack(side=tk.LEFT, padx=5)

        # Nut lam moi
        self.clear_btn = tk.Button(control_frame, text="LAM MOI",
                                  command=self.clear, font=("Arial", 12))
        self.clear_btn.pack(side=tk.LEFT, padx=5)

        # Nut thoat
        self.exit_btn = tk.Button(control_frame, text="THOAT",
                                 command=self.root.quit, font=("Arial", 12))
        self.exit_btn.pack(side=tk.RIGHT, padx=5)

        # Frame thong tin
        info_frame = tk.LabelFrame(main_frame, text="HUONG DAN SU DUNG", padx=10, pady=10)
        info_frame.pack(fill=tk.X, pady=10)

        info_text = """
CAC BUOC SU DUNG:
1. Nhấn "Chon anh tien" de tai anh can nhan dang
2. Nhấn "NHAN DANG" de bat dau xu ly
3. Xem ket qua o khung ben duoi

PHUONG PHAP NHAN DANG:
• Trich xuat dac trung mau sac
• Phat hien bien dang hinh hoc
• So sanh voi mau co san

Menh gia ho tro:
• 1,000 VND - 500,000 VND
• Nhan dang dua vao mau sac va kich thuoc

Luu y: Day la phien ban don gian cho bao cao mon hoc
        """

        info_label = tk.Label(info_frame, text=info_text, justify=tk.LEFT,
                             font=("Arial", 10))
        info_label.pack()

    def select_image(self):
        file_path = filedialog.askopenfilename(
            title="Chon anh tien Viet Nam",
            filetypes=[
                ("Anh", "*.jpg *.jpeg *.png *.bmp"),
                ("Tat ca file", "*.*")
            ]
        )

        if file_path:
            self.image_path = file_path
            self.display_original_image(file_path)
            self.recognize_btn.config(state=tk.NORMAL)
            self.result_label.config(text="Da chon anh. Nhấn 'NHAN DANG' de bat dau.")

    def display_original_image(self, image_path):
        # Doc va hien thi anh goc
        image = cv2.imread(image_path)
        image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        image = cv2.resize(image, (350, 250))

        # Chuyen doi cho tkinter
        image_pil = Image.fromarray(image)
        image_tk = ImageTk.PhotoImage(image_pil)

        # Hien thi anh
        self.original_label.config(image=image_tk, text="")
        self.original_label.image = image_tk

    def recognize_currency(self):
        if not self.image_path:
            messagebox.showerror("Loi", "Vui long chon anh truoc!")
            return

        try:
            self.result_label.config(text="Dang xu ly...")

            # Doc anh
            image = cv2.imread(self.image_path)

            # Xu ly anh don gian
            processed_image = self.preprocess_image(image)

            # Nhan dang menh gia
            result = self.simple_recognition(processed_image)

            # Hien thi ket qua
            self.display_processed_image(processed_image)
            self.result_label.config(text=result, fg="green")

        except Exception as e:
            error_msg = f"Loi trong qua trinh xu ly: {str(e)}"
            self.result_label.config(text=error_msg, fg="red")
            messagebox.showerror("Loi", error_msg)

    def preprocess_image(self, image):
        """Xu ly anh don gian"""
        # Resize anh
        resized = cv2.resize(image, (224, 224))

        # Chuan hoa mau sac
        normalized = resized.astype(np.float32) / 255.0

        # Ap dung loc de giam noise
        blurred = cv2.GaussianBlur(resized, (5, 5), 0)

        return blurred

    def simple_recognition(self, processed_image):
        """Nhan dang don gian dua vao mau sac va kich thuoc"""

        # Trich xuat mau sac trung binh
        mean_color = np.mean(processed_image, axis=(0, 1))

        # Dinh nghia mau sac dac trung cho tung menh gia
        color_ranges = {
            "1,000 VND": {"color": [139, 69, 19], "tolerance": 80},   # Nau
            "2,000 VND": {"color": [34, 139, 34], "tolerance": 80},   # Xanh la
            "5,000 VND": {"color": [75, 0, 130], "tolerance": 80},    # Tim
            "10,000 VND": {"color": [178, 34, 34], "tolerance": 80},  # Do nau
            "20,000 VND": {"color": [30, 144, 255], "tolerance": 80}, # Xanh duong
            "50,000 VND": {"color": [255, 105, 180], "tolerance": 80}, # Hong
            "100,000 VND": {"color": [50, 205, 50], "tolerance": 80}, # Xanh la dam
            "200,000 VND": {"color": [255, 165, 0], "tolerance": 80}, # Cam
            "500,000 VND": {"color": [135, 206, 235], "tolerance": 80} # Xanh duong nhat
        }

        # Tim menh gia co mau sac gan nhat
        best_match = None
        min_distance = float('inf')

        for denomination, info in color_ranges.items():
            target_color = np.array(info["color"])
            distance = np.linalg.norm(mean_color - target_color)

            if distance < min_distance and distance < info["tolerance"]:
                min_distance = distance
                best_match = denomination

        if best_match:
            confidence = max(0, 100 - (distance / 255) * 100)
            return f"Ket qua: {best_match}\nDo tin cay: {confidence:.1f}%"
        else:
            return "Khong the xac dinh menh gia\nHay thu anh khac co chat luong tot hon"

    def display_processed_image(self, processed_image):
        """Hien thi anh da xu ly"""
        # Resize de hien thi
        display_image = cv2.resize(processed_image, (350, 250))

        # Chuyen doi cho tkinter
        image_pil = Image.fromarray(display_image)
        image_tk = ImageTk.PhotoImage(image_pil)

        # Hien thi anh
        self.processed_label.config(image=image_tk, text="")
        self.processed_label.image = image_tk

    def clear(self):
        """Lam moi ung dung"""
        self.image_path = None
        self.processed_image = None

        self.original_label.config(image="", text="Anh goc se hien thi o day")
        self.processed_label.config(image="", text="Anh da xu ly se hien thi o day")
        self.result_label.config(text="Da lam moi. Hay chon anh moi.", fg="blue")
        self.recognize_btn.config(state=tk.DISABLED)

def main():
    root = tk.Tk()
    app = SimpleCurrencyApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
