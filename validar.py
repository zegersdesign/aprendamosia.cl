"""validar.py — revisa una edición y actualiza indice.json.
Uso:  python3 validar.py AAAA-MM-DD
Si algo falla, no toca indice.json y termina con código 1."""
import json, re, sys, unicodedata
from datetime import date, datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
SECCIONES = ("empresas", "chips", "seguridad", "gobiernos", "modelos", "ciencia", "robots", "sociedad", "latam")
DIAS_SIN_REPETIR = 14
PRIVADO = re.compile(r"[\w.+-]+@[\w-]+\.\w+|tus? proyectos?|tus juegos|DojoLabs|que ya te cont[ée]", re.I)


def plano(texto):
    texto = unicodedata.normalize("NFD", texto).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", texto).strip()


def parecidos(a, b):
    a, b = ({p for p in plano(t).split() if len(p) > 3} for t in (a, b))
    return len(a) > 2 and len(b) > 2 and len(a & b) / min(len(a), len(b)) >= 0.75


def errores_de(edicion, dia, anteriores):
    e = []
    if edicion.get("fecha") != dia:
        e.append(f"'fecha' debe ser {dia}")
    try:
        if datetime.fromisoformat(edicion["actualizado"]).tzinfo is None:
            e.append("'actualizado' necesita zona horaria")
    except (KeyError, ValueError):
        e.append("'actualizado' no es una fecha ISO")
    lista = edicion.get("noticias", [])
    if not 15 <= len(lista) <= 50:
        e.append(f"hay {len(lista)} noticias: deben ser entre 15 y 50")
    if [n.get("lugar") for n in lista].count("principal") != 1 or lista[0].get("lugar") != "principal":
        e.append("la primera noticia, y solo ella, lleva lugar 'principal'")
    if not 4 <= [n.get("lugar") for n in lista].count("portada") <= 8:
        e.append("deben ir entre 4 y 8 noticias con lugar 'portada'")
    vistas_url, vistos = {}, []
    for n in anteriores:
        for f in n["fuentes"]:
            vistas_url[f["url"]] = "una edición anterior"
        vistos.append((n["titulo"], "una edición anterior"))
    for i, n in enumerate(lista, 1):
        t = n.get("titulo", "")
        if n.get("seccion") not in SECCIONES:
            e.append(f"{i}: sección inválida '{n.get('seccion')}'")
        if n.get("lugar") not in (None, "principal", "portada"):
            e.append(f"{i}: lugar inválido")
        if not 15 <= len(t) <= 140 or (t.endswith(".") and not t.endswith("EE.UU.")):
            e.append(f"{i}: el título debe tener entre 15 y 140 letras y no terminar en punto")
        if not 40 <= len(n.get("resumen", "")) <= 480:
            e.append(f"{i}: el resumen debe tener entre 40 y 480 letras")
        if PRIVADO.search(t + " " + n.get("resumen", "")):
            e.append(f"{i}: contiene una nota personal o un correo")
        if not n.get("fuentes"):
            e.append(f"{i}: sin fuentes")
        for f in n.get("fuentes", []):
            if not f.get("nombre") or not re.match(r"https://[^\s\"'<>]+$", f.get("url", "")):
                e.append(f"{i}: fuente inválida {f}")
            elif f["url"] in vistas_url:
                e.append(f"{i}: enlace repetido, ya está en {vistas_url[f['url']]}: {f['url']}")
            else:
                vistas_url[f["url"]] = f"la noticia {i}"
        for otro, donde in vistos:
            if parecidos(t, otro):
                e.append(f"{i}: '{t}' se parece a '{otro}' ({donde})")
        vistos.append((t, f"la noticia {i}"))
    return e


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    dia = date.fromisoformat(sys.argv[1]).isoformat()
    leer = lambda p: json.loads(p.read_text(encoding="utf-8"))
    edicion = leer(RAIZ / "ediciones" / f"{dia}.json")
    previas = [p for p in sorted((RAIZ / "ediciones").glob("*.json"), reverse=True) if p.stem < dia
               and (date.fromisoformat(dia) - date.fromisoformat(p.stem)).days <= DIAS_SIN_REPETIR]
    errores = errores_de(edicion, dia, [n for p in previas for n in leer(p)["noticias"]])
    if errores:
        print("❌ Edición con problemas:", *errores, sep="\n  - ")
        return 1
    indice = [{"fecha": p.stem, "titular": (d := leer(p))["noticias"][0]["titulo"], "total": len(d["noticias"])}
              for p in sorted((RAIZ / "ediciones").glob("*.json"), reverse=True)]
    (RAIZ / "indice.json").write_text(json.dumps({"ediciones": indice}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"✅ Edición {dia}: {len(edicion['noticias'])} noticias. Índice con {len(indice)} ediciones.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
