from abc import ABC, abstractmethod
import os
import sys
import tarfile
import tempfile
class BaseCompressor(ABC):
    buffer_size = 1024 * 1024
    def __init__(self):
        self._progress_total = 0
        self._progress_done = 0

    def compress(self, src: str, dst: str):
        if not os.path.exists(src):
            raise ValueError(f"Source '{src}' does not exist")
        if os.path.isdir(src):
            print("Compressing directory to tar...", end="")
            with tempfile.TemporaryDirectory() as tmpdir:
                tar_path = os.path.join(tmpdir, os.path.basename(src) + ".tar")
                tmp_file = self._create_tar(tar_path, src)
                self._compress_file(tmp_file, dst)
        else:
            self._compress_file(src, dst)
        print(f"File {src} compressed to {dst}")

    def decompress(self, src: str, dst: str):
        if not os.path.exists(src):
            raise ValueError(f"Source '{src}' does not exist") 
        src = os.path.abspath(src)
        if dst is None:
            dst = os.path.dirname(src)
        dst = os.path.abspath(dst)

        os.makedirs(dst, exist_ok=True)
        if tarfile.is_tarfile(src):
            with tempfile.TemporaryDirectory() as tmpdir:
                dec_file = self._decompress_file(src, tmpdir)
                with tarfile.open(dec_file, "r:*") as tar:
                    self._tar_extract(tar, dst)
        else:
            dec_file = self._decompress_file(src, dst)
        print(f"File {src} decompressed to {dst}")


    @abstractmethod
    def _compress_file(self, src: str, dst: str):
        pass
    
    @abstractmethod
    def _decompress_file(self, src: str, dst: str):
        pass

    @staticmethod
    def _tar_extract(tar, path):
        for member in tar.getmembers():
            member_path = os.path.join(path, member.name)
            if not os.path.realpath(member_path).startswith(os.path.realpath(path)):
                raise Exception("Path traversal detected in tar archive")
        tar.extractall(path)
    
    @staticmethod
    def _create_tar(tar_path, source_dir):
        with tarfile.open(tar_path, "w") as tar:
            tar.add(source_dir, arcname=os.path.basename(source_dir))
            print(" Done")
        return tar_path
    
    def _start_progress(self, total_size):
        self._progress_total = total_size
        self._progress_done = 0

    def _update_progress(self, chunk_size):
        self._progress_done += chunk_size
        if self._progress_total == 0:
            return
        width = 40
        percent = min(self._progress_done / self._progress_total, 1.0)
        filled = int((width-6) * percent)
        bar = "=" * filled + f" {int(percent*100):3d}% " + "-" * (width - 6 - filled)
        sys.stdout.write(f"\r[{bar}] ")
        sys.stdout.flush()

    def _finish_progress(self):
        if self._progress_total > 0:
            width = 40
            bar_width = width - 6
            bar = ( "=" * bar_width + " 100% ")
            sys.stdout.write(f"\r[{bar}]")
        sys.stdout.write("\n")
        sys.stdout.flush()
    