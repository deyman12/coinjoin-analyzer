import sys
sys.path.insert(0, "src")
from coinjoin_analyzer.cli import analyze


def test_equal_outputs_hide():
    result = analyze([100000] * 50, [99000] * 50)
    assert result["largest_anonymity_set"] == 50
    assert result["guess_probability"] == 0.02
    assert result["unequal_outputs"] == 0


def test_unequal_outputs_fingerprint():
    result = analyze([30000, 50000, 120000, 200000],
                     [200000, 100000, 99000])
    assert result["unequal_outputs"] == 3
    assert result["exact_subset_matches_per_output"][
        "200000"] >= 1


if __name__ == "__main__":
    import traceback
    failed = 0
    for _name, _fn in sorted(globals().items()):
        if _name.startswith("test_") and callable(_fn):
            try:
                _fn()
                print(f"PASS {_name}")
            except Exception:
                failed += 1
                traceback.print_exc()
    raise SystemExit(1 if failed else 0)
