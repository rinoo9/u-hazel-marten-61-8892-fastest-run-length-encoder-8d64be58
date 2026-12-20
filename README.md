[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/rinoo9/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/rinoo9/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

# Fastest Run-Length Encoder

Entry for the make.fun bounty "Fastest Run-Length Encoder".

`main.py` reads the single input file from the input directory, encodes its
one line of lowercase letters by run length (for example `aaabbc` becomes
`a3b2c1`), and writes the encoding to the matching output file. The encoder
keeps its per-run work inside C-implemented `itertools` and `map` pipelines
so long lines with hundreds of thousands of runs stay fast.
