# Reproducing the finite checks

Python 3.10 or later, standard library. Run from the project root.

```sh
python3 verification/check.py
```

Each depth and maximal run are printed for all parallel SWAP schedules on eight sites. The second check exhausts the middle 2m mask positions for fair losses through m=6. Arbitrary gates are covered by the rank argument.

Expected output, allowing rounding in the last digits where applicable

```text
1 1
2 2
3 3
mask count verified
```

[Read the argument](../science/moving-cut.md) · [Overview](../README.md)
