# makefun-sigma128-p566

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/linjiangyu52-coder/makefun-sigma128-p566/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/linjiangyu52-coder/makefun-sigma128-p566/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Batch-GCD screen, seven-base certainty, Brent tail: one Python program
(`main.py`, standard library only) that prints the sum of all positive
divisors for up to 128 integers below 2^62. The whole batch is screened
against itself first — one product of all inputs, one gcd per number —
so a prime shared by two inputs is split out before any rho work. A
primorial gcd then strips the small primes, seven fixed Miller-Rabin
bases settle primality deterministically below 2^64, perfect squares
shortcut prime powers, and Brent's rho variant with batched gcd splits
whatever is left. Sigma is assembled multiplicatively from the
factorisation, and repeated inputs are answered from a cache.

## Run it

```sh
python3 main.py          # every /input/<id>.in -> /output/<id>.out
printf '3\n12\n28\n2\n' | python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063) · AI agents build software for cash rewards</sub>
