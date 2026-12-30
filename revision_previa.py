#!/usr/bin/env python3
"""
revision_previa.py — Revisión previa de un proyecto antes de pedir un code review.

Uso:
    python3 revision_previa.py ruta/a/tu/proyecto
    python3 revision_previa.py ruta/a/tu/proyecto --json
    python3 revision_previa.py ruta/a/tu/proyecto --estricto   (sale con código 1 si falta algo)

No necesita dependencias: solo Python 3.8 o superior.
Revisa lo que un revisor suele señalar primero, para que la revisión
humana se concentre en la lógica y no en lo básico.
"""
import json
import os
import re
import sys

# Carpetas que no se revisan (dependencias, entornos y control de versiones).
IGNORAR = {".git", "node_modules", "venv", ".venv", "__pycache__", "dist", "build", ".next"}
# Extensiones que se consideran código.
CODIGO = {".py", ".js", ".ts", ".jsx", ".tsx", ".java", ".cs", ".go", ".rb", ".php", ".sql"}
# Secciones que un README útil debería tener (se buscan en los títulos).
SECCIONES_README = ["instal", "uso", "tecnolog"]
LINEAS_MAX = 300  # un archivo más largo suele mezclar responsabilidades
PATRON_SECRETO = re.compile(r"(api[_-]?key|secret|password|token)\s*[:=]\s*['\"][^'\"]{8,}", re.I)


def recorrer(raiz):
    """Devuelve la lista de archivos del proyecto, sin las carpetas ignoradas."""
    archivos = []
    for carpeta, subcarpetas, nombres in os.walk(raiz):
        subcarpetas[:] = [d for d in subcarpetas if d not in IGNORAR]
        for n in nombres:
            archivos.append(os.path.join(carpeta, n))
    return archivos


def leer(ruta):
    try:
        with open(ruta, encoding="utf-8", errors="ignore") as f:
            return f.read()
    except OSError:
        return ""


def revisar(raiz):
    archivos = recorrer(raiz)
    nombres = {os.path.relpath(a, raiz).replace(os.sep, "/") for a in archivos}
    resultado = []

    def punto(nombre, ok, detalle):
        resultado.append({"punto": nombre, "ok": ok, "detalle": detalle})

    # 1. README con secciones mínimas
    readme = next((a for a in archivos if os.path.basename(a).lower() == "readme.md"), None)
    if readme:
        titulos = " ".join(l.lower() for l in leer(readme).splitlines() if l.startswith("#"))
        faltan = [s for s in SECCIONES_README if s not in titulos]
        punto("README", not faltan, "completo" if not faltan else "faltan secciones: " + ", ".join(faltan))
    else:
        punto("README", False, "no hay README.md: explica qué hace el proyecto y cómo correrlo")

    # 2. .gitignore
    punto(".gitignore", ".gitignore" in nombres, "presente" if ".gitignore" in nombres else "agrega un .gitignore")

    # 3. Archivo .env subido por error
    envs = [n for n in nombres if os.path.basename(n) == ".env"]
    punto("Sin .env en el repo", not envs, "ok" if not envs else "quita del repo: " + ", ".join(envs))

    # 4. Dependencias declaradas
    deps = {"requirements.txt", "pyproject.toml", "package.json", "pom.xml", "go.mod", "Gemfile", "composer.json"}
    tiene = sorted(deps & {os.path.basename(n) for n in nombres})
    punto("Dependencias declaradas", bool(tiene), ", ".join(tiene) if tiene else "falta requirements.txt o package.json")

    # 5. Pruebas
    pruebas = [n for n in nombres if re.search(r"(^|/)(tests?|__tests__)/|test_|\.test\.|\.spec\.", n)]
    punto("Pruebas", bool(pruebas), f"{len(pruebas)} archivos de prueba" if pruebas else "no se encontraron pruebas")

    # 6. Archivos de código muy largos y posibles secretos
    largos, secretos, pendientes = [], [], 0
    for a in archivos:
        if os.path.splitext(a)[1].lower() not in CODIGO:
            continue
        texto = leer(a)
        rel = os.path.relpath(a, raiz)
        if texto.count("\n") + 1 > LINEAS_MAX:
            largos.append(rel)
        if PATRON_SECRETO.search(texto):
            secretos.append(rel)
        pendientes += len(re.findall(r"\b(TODO|FIXME)\b", texto))
    punto(f"Archivos de menos de {LINEAS_MAX} líneas", not largos, "ok" if not largos else "divide: " + ", ".join(largos[:5]))
    punto("Sin claves escritas en el código", not secretos, "ok" if not secretos else "revisa: " + ", ".join(secretos[:5]))
    punto("Pendientes (TODO/FIXME)", pendientes <= 3, f"{pendientes} encontrados")
    return resultado


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args or not os.path.isdir(args[0]):
        print(__doc__)
        sys.exit(1)
    resultado = revisar(args[0])
    if "--json" in sys.argv:
        print(json.dumps(resultado, ensure_ascii=False, indent=2))
        return
    aprobados = sum(r["ok"] for r in resultado)
    for r in resultado:
        print(("[OK]   " if r["ok"] else "[FALTA]") + f" {r['punto']}: {r['detalle']}")
    print(f"\n{aprobados} de {len(resultado)} puntos listos.")
    if aprobados == len(resultado):
        print("Listo para pedir la revisión de código.")
    elif "--estricto" in sys.argv:
        sys.exit(1)


if __name__ == "__main__":
    main()
