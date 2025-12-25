 Архиватор (bz2 / zstd)
=======================
CLI-утилита для архивирования и распаковки файлов и директорий
с поддержкой алгоритмов bzip2 (.bz2) и Zstandard (.zst). Выбор работы происходит автоматически

Синтаксис команды
-----------------
```bash
python3.14 archiver.py -h
usage: archiver.py [-h] [-b] {compress,decompress} ...
positional arguments:
  {compress,decompress}
                        Режим работы
    compress            Архивирование файла или директории
    decompress          Распаковка архива

options:
  -h, --help            show this help message and exit
  -b, --benchmark       Показать время выполнения операции

```   

Архивация файлов и папок
------------------------
```bash
python3.14 archiver.py  compress -h
usage: archiver.py compress [-h] source target

positional arguments:
  source      Путь к исходному файлу или директории
  target      Путь к целевому архиву .bz2 или .zst

options:
  -h, --help  show this help message and exit
```
### Пример архивации файла в .bz2:
![Архивация файла в .bz2](Screenshots/FileToBz2.png)
Резльтат:
![Результат архивации файла в .bz2](Screenshots/res_FileToBz2.png)
### Пример архивации директории в .zst:
![Архивация директории в .zst](Screenshots/DirToZst.png)
Результат:
![Результат архивации директории в .zst](Screenshots/res_DirToZst.png)
### Пример распаковки .bz2:
![Распаковка файла .bz2](Screenshots/bz2ToFile.png)
Резльтат:
![Результат распаковки файла .bz2](Screenshots/res_bz2ToFile.png)
### Пример распаковки .zst:
![Распаковка файла .zst](Screenshots/zstToDir.png)
Резльтат:
![Результат распаковки файла .zst](Screenshots/res_zstToDir.png)

