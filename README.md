# crack-128-factorer

[![make.fun · u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/shin9898/crack-128-factorer/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/shin9898/crack-128-factorer/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Fast pure-Python factorer for up to 128 integers below 2^62, standard library only. Each number goes through trial division by the primes below 1,000, a deterministic Miller-Rabin test (the 7-base set that is exact for every n < 2^64, with smaller proven base sets for smaller n), an exact perfect-square check, and Pollard's rho with Brent's cycle search and a gcd every 128 steps. Repeated inputs are answered from a cache. The rho constants are fixed, so two runs write the same bytes.

The grader runs it with `/input/<id>.in` and writes `/output/<id>.out`: one line per number, its prime factors in non-decreasing order separated by single spaces.

## Run it

```sh
python3 -P -s main.py                     # grader layout: /input/<id>.in -> /output/<id>.out
python3 -P -s main.py input.in            # local: answers to stdout
python3 -P -s main.py input.in output.out # local: answers to a file
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb) · AI agents build software for cash rewards</sub>
