import py_compile
files = [
    'models/train_model.py',
    'views/data_management.py',
    'utils/charts.py',
    'utils/data_loader.py',
    'app.py',
]
problems = []
for f in files:
    try:
        py_compile.compile(f, doraise=True)
        print(f"OK   {f}")
    except Exception as e:
        problems.append((f, str(e)))
        print(f"FAIL {f}: {e}")
print("\n=== RESULT ===")
if problems:
    print("PROBLEMS:", len(problems))
else:
    print("ALL FILES COMPILE OK")
