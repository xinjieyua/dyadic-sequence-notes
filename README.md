# Dyadic sequence notes / 二进制递推札记

Two mathematical notes with runnable verification scripts. These notes are not a claim of priority or independent peer review.

| Problem | Result | Report (Chinese) | Verification |
| --- | --- | --- | --- |
| [OEIS A373183, Conjecture 5](https://oeis.org/A373183) | The printed identity has a counterexample at (n,k,m,q) = (0,2,1,0): 4 versus 2. The note proves a corrected identity for 0 ≤ q < 2^m. | [PDF](oeis-a373183-conjecture-5.pdf) | [Python](verify_oeis_5_6.py) |
| [MathOverflow 434911](https://mathoverflow.net/questions/434911/closed-form-for-a2m2n-2p-1) | A proof for all stated integer parameters, and a simpler double-sum expression. | [PDF](mathoverflow-434911.pdf) | [Python](verify_mo_434911.py) |

The scripts require Python 3.9+ and use only the standard library:

```sh
python3 verify_oeis_5_6.py
python3 verify_mo_434911.py
```

Finite verification supplements the proofs in the PDFs; it is not a substitute for them. The repository contains the notes and verification code under the [MIT License](LICENSE); cited sources remain under their own terms.
