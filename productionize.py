from pathlib import Path
p=Path(r"F:\Projects\ARQOVERA\frontend\src\App.tsx")
s=p.read_text(encoding="utf-8-sig")
s=s.replace("const API='http://127.0.0.1:8000/api';","const API=import.meta.env.VITE_API_BASE_URL||'http://127.0.0.1:8000/api';")
s=s.replace("['01','The quiet power of natural materials','MATERIAL STUDIES · 6 MIN',photos.material,","['01','The quiet power of natural materials','MATERIAL STUDIES · 6 MIN',photos.detail,")
p.write_text(s,encoding="utf-8")
