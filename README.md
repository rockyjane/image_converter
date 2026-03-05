# Image Converter Pro

A fast and modern **batch image converter** built with **Python + CustomTkinter**.

Supports **drag & drop**, **HEIC**, **parallel conversion**, and **GUI + CLI**.

---

# ✨ Features

* Drag & drop files / folders
* Batch image conversion
* HEIC / HEIF support
* Multi-threaded conversion
* Output folder selection
* JPG quality control
* File size comparison
* Thumbnail preview
* CLI mode
* Watermark support

---

# 📦 Installation

```bash
pip install -r requirements.txt
```

---

# 🚀 Run GUI

```bash
python main.py
```

---

# 🖥 CLI Usage

```bash
python cli.py input.jpg --to webp
```

Batch convert:

```bash
python cli.py images/ --to jpg --quality 90
```

---

# 📁 Supported Formats

* JPG / JPEG
* PNG
* WEBP
* BMP
* TIFF
* HEIC / HEIF

---

# 🧠 Tech Stack

* customtkinter
* pillow
* pillow-heif
* tkinterdnd2
* concurrent.futures

---

# 📜 License

MIT License
