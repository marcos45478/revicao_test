import traceback
import importlib

try:
    m = importlib.import_module('app.main')
    print('IMPORT_OK', getattr(m, 'app', None))
except Exception:
    traceback.print_exc()
    import sys
    print('ERROR_STR:', str(sys.exc_info()[1]))
