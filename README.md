test
====

first repo for test

## Build and test jk-coding

The package requires Python 3.10 or later. Run the following in Bash
from the repository root with Python 3.10 and 3.12 (including venv)
installed. Each version builds a wheel and installs it in a separate
clean environment. Tests use the standard library's unittest module.

```bash
set -eu
repo=$(pwd -P)
for py in python3.10 python3.12; do
  (
    work=$(mktemp -d ../jk-coding.XXXXXXXX)
    work=$(cd "$work" && pwd -P)
    "$py" -V
    "$py" -m venv "$work/build"
    "$work/build/bin/python" -m pip install build
    "$work/build/bin/python" -m build --wheel --outdir "$work/dist" .
    "$py" -m venv "$work/check"
    run="$work/check/bin/python"
    cd "$work"
    "$run" -m pip install dist/*.whl
    "$run" -I -c 'from importlib.metadata import metadata
m = metadata("jk-coding")
print(m["Name"], m["Requires-Python"])
assert m["Name"] == "jk-coding" and m["Requires-Python"] == ">=3.10"'
    "$run" -I -c 'import jk_coding; print(jk_coding.__file__)'
    "$run" -I -m unittest discover -s "$repo/tests" -v
  )
done
```
