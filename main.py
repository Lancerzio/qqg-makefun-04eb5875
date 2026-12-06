from pathlib import Path

source = Path(__file__).with_name('booklet.py').read_text(encoding='utf-8')
line, = source.splitlines()
Path('/output/entry.txt').write_text(line, encoding='utf-8')
