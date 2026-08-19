import io, sys, json
from pathlib import Path
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

base = Path(r"c:\Users\Batman\Documents\Estudio DS4B\Casos Practicos\Caso 2\Material Descargable Caso2")
nbs = sorted(base.rglob("*.ipynb"))
for nb_path in nbs:
    nb = json.loads(nb_path.read_text(encoding="utf-8", errors="replace"))
    print(f"\n{'='*60}")
    print(f"NOTEBOOK: {nb_path.relative_to(base)}")
    print('='*60)
    for i, cell in enumerate(nb["cells"]):
        src = "".join(cell.get("source", []))
        ctype = cell["cell_type"]
        if ctype == "markdown":
            print(f"\n[MD {i}]\n{src[:3000]}")
        elif ctype == "code":
            print(f"\n[CODE {i}] {src[:200].replace(chr(10),' | ')[:180]}")
            for o in cell.get("outputs", []):
                if o.get("output_type") == "stream":
                    t = "".join(o.get("text", []))
                    if t.strip():
                        print(f"  OUT: {t[:1500]}")
                elif o.get("output_type") in ("execute_result","display_data"):
                    t = "".join(o.get("data",{}).get("text/plain",[]))
                    if t.strip() and "iVBOR" not in t and not t.startswith("<Figure"):
                        print(f"  OUT: {t[:1500]}")
