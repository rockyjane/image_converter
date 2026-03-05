import argparse
import os
from converter import convert_image
from formats import is_supported_file


def process_path(path, target_format, quality, overwrite):

    if os.path.isfile(path):

        if is_supported_file(path):
            convert_image(path, target_format, quality=quality, overwrite=overwrite)

    elif os.path.isdir(path):

        for root, _, files in os.walk(path):

            for f in files:

                file_path = os.path.join(root, f)

                if is_supported_file(file_path):

                    convert_image(
                        file_path,
                        target_format,
                        quality=quality,
                        overwrite=overwrite
                    )


def main():

    parser = argparse.ArgumentParser(description="Image Converter Pro CLI")

    parser.add_argument("input", help="file or folder")
    parser.add_argument("--to", required=True, help="target format")
    parser.add_argument("--quality", type=int, default=90)
    parser.add_argument("--overwrite", action="store_true")

    args = parser.parse_args()

    process_path(
        args.input,
        args.to,
        args.quality,
        args.overwrite
    )


if __name__ == "__main__":
    main()