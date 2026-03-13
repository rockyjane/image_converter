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
* opencv-python
* requests
* concurrent.futures

---

# image-converter/
├─ main.py                  # GUI 主程式
├─ cli.py                   # CLI 工具
├─ converter.py             # 核心轉檔邏輯
├─ formats.py               # 支援格式
├─ watermark.py             # 浮水印功能
├─ gpu_accel.py             # GPU 轉檔
├─ updater.py               # 自動更新
├─ utils.py                 # 共用工具
├─ requirements.txt
├─ plugins/                 # 插件
│   ├─ __init__.py
│   └─ sample_plugin.py
└─ ui/
    ├─ thumbnail.py
    └─ dragdrop.py

---

# 📜 License

MIT License
