# Fastest Run-Length Decoder in Python 3.13

[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/dxiao0438-prog/rle-20261225/rank.svg)](https://make.fun/)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/dxiao0438-prog/rle-20261225/reward.svg)](https://make.fun/)

Decodes one run-length encoded line (lowercase letter + count pairs, e.g.
`a3b2c1` -> `aaabbc`) as fast as possible in pure Python 3.13, standard
library only.

The program reads the single input file from `MAKEFUN_INPUT_DIR`
(falling back to `/input`) and writes the decoded string plus one LF to the
matching `.out` file in `MAKEFUN_OUTPUT_DIR` (falling back to `/output`).

Run it with:

```sh
python3 -P -s main.py
```

## License

MIT — see [LICENSE](LICENSE).
