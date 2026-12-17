"""CLI Python konverter file CSV menjadi JSON rapi untuk kebutuhan administrasi data."""
import argparse,csv,json,sys
def csv_ke_json(teks):
    baris=list(csv.DictReader(teks.splitlines()))
    return json.dumps(baris,ensure_ascii=False,indent=2)
def main():
    p=argparse.ArgumentParser(description="Konversi CSV ke JSON"); p.add_argument("file"); a=p.parse_args()
    with open(a.file,encoding="utf-8") as f: print(csv_ke_json(f.read()))
if __name__=="__main__": main()
