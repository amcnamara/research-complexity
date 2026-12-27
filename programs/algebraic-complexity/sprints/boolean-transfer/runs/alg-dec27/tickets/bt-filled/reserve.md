# From fixed weight to a sparse test by summing completions

A table has a block $x$ of candidate bits, $`k-a`$ fixed ones, and a reserve $y$ of $`a=2^t-1\le k`$ bits. All remaining bits are zero. Let $`t\ge1`$. Assume the reserve can never participate in a witness and every completion below preserves the direct reads in question. The claim about degree is purely algebraic and needs neither assumption.

For a binary cube function $P$ let $`s=|x|`$ and $`c=s\bmod 2^t`$. Define

```math
 (\mathcal A P)(x)=
 \bigoplus_{\substack{y\in\{0,1\}^a\\[0pt]|y|=a-c}}P(x,y).
 \qquad (1)
```

For $`s\le a`$ each completion has weight exactly $k$ in the table. For every $s$ the number of completions is odd. Hence whenever the legal completions give a common reply, (1) recovers it. At larger weights we use the cube function itself without any claim of correctness of those replies.

**Degree and cost.** The degree of (1) after Boolean reduction over $`\mathbb F_2`$ is at most the original reduced degree. For $`\ell`$ tables applying (1) independently costs at most $`2^{a\ell}`$ joint evaluations per setting of all the candidate bits. The same joint settings work for any number of functions and for every row and column of a matrix if the reserves and candidate blocks are fixed across those entries.

To see this, consider a reduced monomial containing $j$ specified reserve bits. Count the $c$ omitted positions, all outside those $j$. Write $`j_b,s_b`$ for binary digits, indexed from zero. The multiplier of the rest of the monomial is

```math
 \binom{a-j}{c}\bmod 2
 = \prod_{\substack{0\le b\lt t\\[0pt]j_b=1}}(1+s_b)
 = \prod_{\substack{0\le b\lt t\\[0pt]j_b=1}}
       (1+e_{2^b}(x)).
 \qquad (2)
```

Indeed $`a-j`$ complements the low $t$ bits of $j$. A binomial coefficient is odd precisely when the lower index uses only one-bits of the upper index. This follows by factoring $`(1+z)^n`$ into the factors $`1+z^{2^b}`$ for one-bits of $n$ in characteristic two, or by [Lucas' theorem, Meštrović Section 2.1, (1)–(3)](https://arxiv.org/pdf/1409.3820#page=5). On weight $s$ the elementary symmetric polynomial $`e_{2^b}`$ evaluates to $`\binom{s}{2^b}\bmod 2=s_b`$, also when its degree exceeds the block length. Thus the added degree is at most $`\sum_{b:j_b=1}2^b=j`$, replacing the $j$ removed variables. The empty product handles constants. Compose on disjoint tables and use linearity.

The supervisor proposed the reserve and the sparse binomial identity, with finite controls through 31 positions and twelve bits. On the sparse range the multiplier also equals $`\binom{a-s}{j}\bmod 2`$ by the same digit test. Taking the reserve size equal to the cap and reducing the omitted count periodically gives actual common evaluation settings for all larger sizes too. This avoids an additional interpolation cost.

**Two adverse tests.** At $`a=3`$ choose the first $`3-s`$ reserve bits deterministically. On three candidate bits the first reserve bit becomes $`1+x_1x_2x_3`$. Also an unrestricted choice of reserve size fails even for constants in (1). For size two, omitting one position gives an even count.

## Verification

[Reserve.lean](Reserve.lean) proves the binomial parity recurrence in (2) for all $s$, the weight-bit binomial identity, constant preservation and the sum of digit costs. The counting interpretation, polynomial degree argument and use across tables are hand proofs. With Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `#print axioms` reports `propext` and `Quot.sound` for `cost_eq`, plus `Classical.choice` for `reserve_parity`, `constants` and `weight_bit`.

[reserve.py](reserve.py) independently checks 87,376 binomial parity cases through 127 positions over four periods, 1,060 counts by enumerating the actual completions through seven positions, and 3,048 full Boolean subset inversions on one to twelve candidate bits. It checks the two adverse tests above. For the inversion control, expanding (2) gives one elementary symmetric polynomial per binary submask of $j$. Indeed a product of the selected distinct weight bits is exactly the binomial parity for their combined index.

From this directory with the repository toolchain and the built sibling mathlib dependencies on `LEAN_PATH` as below, run

```sh
python3 -B reserve.py
proof="$PWD/Reserve.lean"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
~/.elan/bin/lean --trust=0 -DwarningAsError=true "$proof"
```
