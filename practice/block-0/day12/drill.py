from pathlib import Path
here = Path(__file__).parent

log_dir = here / "logs"
log_file = log_dir / "run.txt"

log_dir.mkdir(exist_ok=True)
print(log_dir)
print(log_dir.exists())

log_file.write_text("im very happy i joined in the big mnc i dream of with 24 lpa package")

print(log_file.read_text())

print(len(log_file.read_text()))