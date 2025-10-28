import sys
import shutil
import subprocess


def check_pkg(name):
    try:
        mod = __import__(name)
        version = getattr(mod, "__version__", "unknown")
        print(f"OK: {name} {version}")
        return True
    except Exception as exc:
        print(f"MISSING/ERROR: {name} ({exc})")
        return False


def check_blender():
    blender_path = shutil.which("blender")
    if not blender_path:
        print("Blender: not found in PATH. If you need bpy, install Blender 4.x or bpy wheel.")
        return False
    try:
        out = subprocess.run([blender_path, "--version"], capture_output=True, text=True, timeout=5)
        ver = out.stdout.strip().splitlines()[0] if out.stdout else out.stderr.strip().splitlines()[0]
        print(f"OK: {ver}")
        return True
    except Exception as exc:
        print(f"Blender check error: {exc}")
        return False


def main():
    print("Checking core packages...")
    core = [
        "numpy",
        "scipy",
        "pandas",
        "matplotlib",
        "trimesh",
        "pygltflib",
        "transforms3d",
        "tqdm",
    ]
    ok = all(check_pkg(n) for n in core)

    print("\nChecking optional bpy module (skip if using system Blender)...")
    try:
        import bpy  # type: ignore
        print(f"OK: bpy {getattr(sys.modules['bpy'], '__version__', 'unknown')}")
    except Exception as exc:
        print(f"bpy not importable (expected if not installed as wheel): {exc}")

    print("\nChecking system Blender availability...")
    check_blender()

    print("\nEnvironment verification", "PASSED" if ok else "COMPLETED WITH WARNINGS")


if __name__ == "__main__":
    main()
