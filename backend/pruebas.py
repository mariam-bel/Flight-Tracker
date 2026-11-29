try:
    int("abc")
except Exception:
    print("A")
except ValueError:
    print("B")