# cli.py
import argparse
import os
from converter import convert_image
from formats import is_supported_file

def process_path(path, target_format, quality, overwrite, watermark, gpu):
    if os.path.isfile(path):
        if is_supported_file(path):
            convert_image(path, target_format, quality=quality, overwrite=overwrite, watermark=watermark, use_gpu=gpu)
    elif os.path.isdir(path):
        for root, _, files in os.walk(path):
            for f in files:
                full = os.path.join(root, f)
                if is_supported_file(full):
                    convert_image(full, target_format, quality=quality, overwrite=overwrite, watermark=watermark, use_gpu=gpu)

def main():
    parser = argparse.ArgumentParser(description="Image Converter Pro CLI")
    parser.add_argument("input")
    parser.add_argument("--to", required=True)
    parser.add_argument("--quality", type=int, default=90)
    parser.add_argument("--overwrite", action="store_true")
    parser.add_argument("--watermark", action="store_true")
    parser.add_argument("--gpu", action="store_true")
    args = parser.parse_args()
    process_path(args.input, args.to, args.quality, args.overwrite, args.watermark, args.gpu)

if __name__ == "__main__":
    main()