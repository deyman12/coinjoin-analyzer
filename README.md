# CoinJoin Analyzer

Measure a CoinJoin's privacy from its amounts: equal-output anonymity sets, guessing probability, and exact subset-sum fingerprints that unequal outputs create.

Standard library only. Offline. No dependencies.

## Install

```bash
pip install git+https://github.com/deyman12/coinjoin-analyzer.git
```

## Usage

```bash
echo '{"inputs":[30000,50000,120000,200000],
       "outputs":[100000,100000,100000,100000]}' > tx.json
coinjoin-analyzer tx.json
```

## Notes

- Amounts only: this sees the fingerprint surface chain analysis starts from, not address reuse or timing.
- Subset-sum counting is exponential and capped at 20 inputs; larger transactions still get anonymity-set statistics.

## License

MIT
