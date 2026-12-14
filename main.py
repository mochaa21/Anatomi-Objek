from pathlib import Path

base_dir = Path("simulasi_dataset")
(base_dir / "januari").mkdir(parents=True, exist_ok=True)
(base_dir / "februari").mkdir(parents=True, exist_ok=True)

(base_dir / "januari" / "sales_01.csv").write_text("id,total\n1, 50000", encoding="utf-8")
(base_dir / "januari" / "catatan.txt").write_text("log jan", encoding="utf-8")
(base_dir / "februari" / "sales_02.csv").write_text("id,total\n2, 75000", encoding="utf-8")