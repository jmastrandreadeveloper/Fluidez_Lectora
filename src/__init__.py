import os
import sys

# Agregar la raíz del proyecto al sys.path para que los imports funcionen
# desde cualquier lugar del proyecto
_PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if _PROJECT_ROOT not in sys.path:
    sys.path.insert(0, _PROJECT_ROOT)
