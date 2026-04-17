"""
Script de setup inicial: verifica dependencias y estructura.
Uso: python setup_check.py
"""
import sys
from pathlib import Path


def check_python_version():
    v = sys.version_info
    if v.major != 3 or v.minor < 9:
        print(f"❌ Python {v.major}.{v.minor}. Se requiere Python 3.9+")
        return False
    print(f"✅ Python {v.major}.{v.minor}.{v.micro}")
    return True


def check_package(name, import_name=None):
    try:
        mod = __import__(import_name or name)
        version = getattr(mod, "__version__", "?")
        print(f"✅ {name} {version}")
        return True
    except ImportError:
        print(f"❌ {name} no instalado")
        return False


def check_structure():
    root = Path(__file__).parent
    required = [
        "src/preprocessing",
        "src/segmentation",
        "src/features",
        "src/classifiers",
        "src/utils",
        "notebooks",
        "webapp/backend",
        "webapp/frontend",
        "data",
    ]
    ok = True
    for r in required:
        if (root / r).exists():
            print(f"✅ {r}/")
        else:
            print(f"❌ {r}/ no existe")
            ok = False
    return ok


def check_dataset():
    root = Path(__file__).parent
    candidates = [
        "data/raw/garbage-classification",
        "data/raw/trashnet",
    ]
    for c in candidates:
        if (root / c).exists():
            n_classes = len([d for d in (root / c).iterdir() if d.is_dir()])
            print(f"✅ Dataset: {c} ({n_classes} clases)")
            return True
    print("⚠️  Dataset no encontrado. Ver data/README.md para descargar")
    return False


def main():
    print("=" * 60)
    print("SETUP CHECK — Clasificador de Residuos")
    print("=" * 60)

    print("\n[1] Python")
    ok_py = check_python_version()

    print("\n[2] Dependencias")
    packages = [
        ("numpy", None),
        ("opencv-python", "cv2"),
        ("scikit-image", "skimage"),
        ("scikit-learn", "sklearn"),
        ("matplotlib", None),
        ("pandas", None),
        ("fastapi", None),
    ]
    ok_pkg = all(check_package(name, imp) for name, imp in packages)

    print("\n[3] Estructura")
    ok_struct = check_structure()

    print("\n[4] Dataset")
    ok_data = check_dataset()

    print("\n" + "=" * 60)
    if ok_py and ok_pkg and ok_struct:
        print("✅ Setup básico OK. Listo para codear.")
        if not ok_data:
            print("⚠️  Recuerda descargar el dataset antes de entrenar.")
    else:
        print("❌ Revisa los problemas arriba.")
    print("=" * 60)


if __name__ == "__main__":
    main()
