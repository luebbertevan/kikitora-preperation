#!/usr/bin/env bash
set -euo pipefail

# Absolute project root
PROJECT_ROOT="/Users/evan/fractal-bootcamp/sandbox/kikitora-prep"
VENV_DIR="$PROJECT_ROOT/.venv"

# Prefer a modern Python for latest scientific stack
choose_python() {
  for py in python3.12 python3.11 python3.10 python3; do
    if command -v "$py" >/dev/null 2>&1; then
      echo "$py"
      return 0
    fi
  done
  echo "python3" # fallback
}

PYTHON_BIN="$(choose_python)"
PY_VERSION="$($PYTHON_BIN -c 'import sys; print("%d.%d"%sys.version_info[:2])')"
echo "Using $PYTHON_BIN (Python $PY_VERSION)"

# Recreate venv if missing or bound to an older Python
if [ -d "$VENV_DIR" ]; then
  VENV_PY="$VENV_DIR/bin/python"
  if [ -x "$VENV_PY" ]; then
    VENV_VERSION="$($VENV_PY -c 'import sys; print("%d.%d"%sys.version_info[:2])')"
  else
    VENV_VERSION="unknown"
  fi
  if [ "$VENV_VERSION" != "$PY_VERSION" ]; then
    echo "Recreating venv for Python $PY_VERSION (was $VENV_VERSION)" 
    rm -rf "$VENV_DIR"
  fi
fi

if [ ! -d "$VENV_DIR" ]; then
  "$PYTHON_BIN" -m venv "$VENV_DIR"
fi

source "$VENV_DIR/bin/activate"

python -m pip install --upgrade pip wheel setuptools
python -m pip install -r "$PROJECT_ROOT/requirements.txt"

# Register Jupyter kernel (optional)
python -m ipykernel install --user --name kikitora-prep --display-name "Python (kikitora-prep)"

echo "\nSetup complete. Activate with: source $VENV_DIR/bin/activate"
