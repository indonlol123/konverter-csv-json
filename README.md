# Konverter Csv Json

CLI Python konverter file CSV menjadi JSON rapi untuk kebutuhan administrasi data.

Dibuat dengan Python standard library saja, tanpa dependensi eksternal.

## Cara pakai

```bash
printf 'nama,kota\nBudi,Pare\n' > data.csv && python3 main.py data.csv
```

Lihat semua opsi:

```bash
python3 main.py --help
```

## Tes

```bash
python3 -m unittest
```

## Lisensi

MIT
