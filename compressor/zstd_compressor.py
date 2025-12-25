import os
from compression import zstd
from .base import BaseCompressor

class Zst_compressor(BaseCompressor):

    def _compress_file(self, src: str, dst: str):
        print("Compressing to zst...")
        self._start_progress(os.path.getsize(src))
        with open(src, "rb") as f_in, zstd.open(dst, "wb") as f_out:
            while (chunk := f_in.read(self.buffer_size)):
                f_out.write(chunk)
                self._update_progress(len(chunk))
        self._finish_progress()
        print("Done")
        return True

    def _decompress_file(self, src: str, dst: str):
        print("Decompressing zst...")
        filename = os.path.basename(src)
        if filename.endswith(".zst"):
            filename = filename[:-4]  
        output_path = os.path.join(dst, filename)
        self._start_progress(os.path.getsize(src))
        decompressor = zstd.ZstdDecompressor()

        with open(src, "rb") as f_in, open(output_path, "wb") as f_out:
            while True:
                chunk = f_in.read(self.buffer_size)
                if not chunk:
                    break
                decompressed = decompressor.decompress(chunk)
                f_out.write(decompressed)
                self._update_progress(len(chunk))
        self._finish_progress()
        print("Done")
        return output_path