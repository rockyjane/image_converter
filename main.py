import os
import customtkinter as ctk
from tkinter import filedialog, messagebox
from tkinterdnd2 import DND_FILES, TkinterDnD
from PIL import Image, ImageTk
from concurrent.futures import ThreadPoolExecutor

from formats import SUPPORTED_FORMATS, is_supported_file
from converter import convert_image

ctk.set_appearance_mode("dark")


class ImageConverterPro:

    def __init__(self, root):

        self.root = root
        self.root.title("Image Converter Pro 3.1")
        self.root.geometry("1000x650")

        self.files = []
        self.output_dir = None

        self.target_format = ctk.StringVar(value="jpg")
        self.quality = ctk.IntVar(value=90)
        self.overwrite = ctk.BooleanVar(value=False)

        # Thread pool (平行處理)
        self.executor = ThreadPoolExecutor(max_workers=4)

        self.build_ui()

    # ================= UI =================

    def build_ui(self):

        self.left = ctk.CTkFrame(self.root)
        self.left.pack(side="left", fill="both", expand=True, padx=10, pady=10)

        self.left.drop_target_register(DND_FILES)
        self.left.dnd_bind("<<Drop>>", self.drop_files)

        self.scroll_frame = ctk.CTkScrollableFrame(self.left)
        self.scroll_frame.pack(fill="both", expand=True)

        self.right = ctk.CTkFrame(self.root, width=300)
        self.right.pack(side="right", fill="y", padx=10, pady=10)

        ctk.CTkLabel(self.right, text="目標格式").pack(pady=5)

        ctk.CTkOptionMenu(
            self.right,
            variable=self.target_format,
            values=list(SUPPORTED_FORMATS.keys())
        ).pack(pady=5)

        ctk.CTkLabel(self.right, text="JPG 品質").pack(pady=5)
        ctk.CTkEntry(self.right, textvariable=self.quality).pack()

        ctk.CTkCheckBox(self.right, text="覆蓋原檔", variable=self.overwrite).pack(pady=5)

        ctk.CTkButton(self.right, text="選擇輸出資料夾",
                      command=self.choose_output_dir).pack(pady=5)

        self.progress = ctk.CTkProgressBar(self.right)
        self.progress.pack(pady=15)
        self.progress.set(0)

        ctk.CTkButton(self.right, text="開始轉換",
                      command=self.start_convert).pack(pady=10)

        ctk.CTkButton(self.right, text="清空清單",
                      command=self.clear_files).pack(pady=5)

    # ================= 拖曳 =================

    def drop_files(self, event):

        files = self.root.tk.splitlist(event.data)

        for item in files:

            if os.path.isdir(item):

                for root, _, filenames in os.walk(item):
                    for f in filenames:
                        self.add_file(os.path.join(root, f))

            else:
                self.add_file(item)

    def add_file(self, path):

        if not is_supported_file(path):
            return

        if path not in self.files:
            self.files.append(path)
            self.show_thumbnail(path)

    # ================= 縮圖 =================

    def show_thumbnail(self, path):

        try:

            with Image.open(path) as img:

                img.thumbnail((120, 120))
                photo = ImageTk.PhotoImage(img)

            frame = ctk.CTkFrame(self.scroll_frame)
            frame.pack(pady=5, fill="x")

            ctk.CTkLabel(frame, image=photo, text="").pack(side="left")
            ctk.CTkLabel(frame, text=os.path.basename(path)).pack(side="left", padx=10)

            ctk.CTkButton(
                frame,
                text="移除",
                width=50,
                command=lambda: self.remove_file(path, frame)
            ).pack(side="right", padx=5)

            frame.image = photo

        except:
            pass

    def remove_file(self, path, frame):

        if path in self.files:
            self.files.remove(path)
            frame.destroy()

    # ================= 轉換 =================

    def start_convert(self):

        if not self.files:
            messagebox.showwarning("提示", "請先加入圖片")
            return

        self.progress.set(0)

        self.root.after(100, self.convert_all)

    def convert_all(self):

        total = len(self.files)
        success = 0

        futures = []

        for file_path in self.files:

            future = self.executor.submit(
                convert_image,
                file_path,
                self.target_format.get(),
                self.output_dir,
                self.quality.get(),
                self.overwrite.get()
            )

            futures.append(future)

        for i, future in enumerate(futures):

            ok, data = future.result()

            if ok:
                success += 1

            progress = (i + 1) / total

            self.root.after(
                0,
                lambda p=progress: self.progress.set(p)
            )

        messagebox.showinfo("完成", f"成功轉換 {success} 張圖片")

    # ================= 其他 =================

    def choose_output_dir(self):

        folder = filedialog.askdirectory()

        if folder:
            self.output_dir = folder

    def clear_files(self):

        self.files.clear()

        for widget in self.scroll_frame.winfo_children():
            widget.destroy()

        self.progress.set(0)


if __name__ == "__main__":

    root = TkinterDnD.Tk()

    app = ImageConverterPro(root)

    root.mainloop()