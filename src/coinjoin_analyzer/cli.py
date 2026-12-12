"""CoinJoin Analyzer CLI.

Input: JSON file {"inputs": [sat, ...],
"outputs": [sat, ...]}. Reports equal-output
anonymity sets and subset-sum fingerprints.
"""
import argparse
import json
import sys
from collections import Counter
from itertools import combinations

from coinjoin_analyzer.coinjoin import (anonymity_bits,
                                        guess_probability)


def analyze(inputs: list, outputs: list) -> dict:
    groups = Counter(outputs)
    equal = {amount: count for amount, count in
             groups.items() if count > 1}
    largest = max(equal.values(), default=1)
    # exact subset-sum fingerprints, capped for size
    fingerprints = {}
    if len(inputs) <= 20:
        for amount in sorted(set(outputs)):
            exact = sum(
                1 for size in range(1, len(inputs) + 1)
                for combo in combinations(inputs, size)
                if sum(combo) == amount)
            fingerprints[str(amount)] = exact
    return {
        "inputs": len(inputs),
        "outputs": len(outputs),
        "equal_output_groups": {
            str(k): v for k, v in sorted(equal.items())},
        "largest_anonymity_set": largest,
        "anonymity_bits": round(anonymity_bits(largest), 2)
        if largest > 1 else 0,
        "guess_probability": guess_probability(largest),
        "exact_subset_matches_per_output": fingerprints,
        "unequal_outputs": sum(
            1 for amount, count in groups.items()
            if count == 1),
    }


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="coinjoin-analyzer")
    parser.add_argument("file",
                        help='JSON {"inputs": [...], '
                             '"outputs": [...]} in sat')
    args = parser.parse_args(argv)
    try:
        with open(args.file) as f:
            data = json.load(f)
        result = analyze(data["inputs"], data["outputs"])
    except (OSError, ValueError, KeyError) as exc:
        print(f"bad input: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2))
    if result["unequal_outputs"]:
        print("warning: unequal outputs can fingerprint "
              "their owners by subset-sum",
              file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
