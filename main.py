from pathlib import Path

base_dir = Path("simulasi_dataset")
(base_dir / "januari").mkdir(parents=True, exist_ok=True)
(base_dir / "februari").mkdir(parents=True, exist_ok=True)

(base_dir / "januari" / "sales_01.csv").write_text("id,total\n1, 50000", encoding="utf-8")
(base_dir / "januari" / "catatan.txt").write_text("log jan", encoding="utf-8")
(base_dir / "februari" / "sales_02.csv").write_text("id,total\n2, 75000", encoding="utf-8")

# glob() v .rglob()
print("Hasil .glob() di root simulasi_dataset:")
print(list(base_dir.glob("*.csv")))

print("\nHasil .rglob('*.csv') (rekursi ke semua sub-folder):")
for file_path in base_dir.rglob("*.csv"):
    print(f"Full Path : {file_path}")
    print(f"Nama File : {file_path.name}")
    print(f"Nama Inti : {file_path.stem}")
    print(f"Ekstensi  : {file_path.suffix}")
    print(f"Folder    : {file_path.parent.name}")
    print("-" * 35)