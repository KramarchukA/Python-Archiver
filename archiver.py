import argparse
import time
from compressor.bz2_compressor import Bz2_compressor
from compressor.zstd_compressor import Zst_compressor

def parse_args(argv=None):
    parser = argparse.ArgumentParser( description="Архиватор/распаковщик с поддержкой bz2 и zstd.")
    subparsers = parser.add_subparsers( dest="mode", required=True, help="Режим работы")

    compress = subparsers.add_parser( "compress", help="Архивирование файла или директории")
    compress.add_argument("source", help="Путь к исходному файлу или директории")
    compress.add_argument( "target", help="Путь к целевому архиву .bz2 или .zst")

    decompress = subparsers.add_parser("decompress", help="Распаковка архива")
    decompress.add_argument("source", help="Путь к архиву .bz2 или .zst")
    decompress.add_argument("target", nargs="?", default=None, help="Путь к целевой директории ")

    parser.add_argument(
        "-b", "--benchmark",
        action="store_true",
        help="Показать время выполнения операции"
    )
    return parser.parse_args(argv)

def get_compressor(file):
    if file.endswith(".bz2"):
        return Bz2_compressor()
    elif file.endswith(".zst"):
        return Zst_compressor()
    else:
        raise ValueError("Unsupported format")
    
def main():
    args = parse_args()
    source = args.source
    target = args.target
    if args.benchmark:
        start_time = time.perf_counter()
    try:
        if args.mode == "compress":
            compressor = get_compressor(target)
            compressor.compress(source, target)
        else:
            compressor = get_compressor(source)
            compressor.decompress(source, target)
    except ValueError as e:
        print("Error:", e)
        exit(1)
    finally:
        if args.benchmark and start_time is not None:
            elapsed = time.perf_counter() - start_time
            print(f"Elapsed time: {elapsed:.3f} seconds")
    
if __name__ == "__main__": main()