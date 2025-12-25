import bz2
import os
from .base import BaseCompressor

class Bz2_compressor(BaseCompressor):
    def _compress_file(self, src: str, dst: str):
            print("Compressing to bz2...")
            self._start_progress(os.path.getsize(src))
            with open(src, "rb") as f_in, bz2.open(dst, "wb") as f_out:
                while (chunk := f_in.read(self.buffer_size)):
                    f_out.write(chunk)
                    self._update_progress(len(chunk))
            self._finish_progress()
            print("Done")
            return True

    def _decompress_file(self, src: str, dst_dir: str):
        print("Decompressing bz2...") 
        filename = os.path.basename(src)
        if filename.endswith(".bz2"):
            filename = filename[:-4]
        output_path = os.path.join(dst_dir, filename)
        self._start_progress(os.path.getsize(src))

        with bz2.open(src, "rb") as f_in, open(output_path, "wb") as f_out:
            while (chunk := f_in.read(self.buffer_size)):
                f_out.write(chunk)
                self._update_progress(len(chunk))
        self._finish_progress()
        print("Done")
        return output_path