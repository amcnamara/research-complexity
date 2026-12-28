# Seven omissions break the last-row coefficient comparison

**MINIMALITY · decoder · candidate hand proof.** A whole family can be negative at seven omissions, and for **each** $d\ge7$ even the sum over **all unions** can be negative at one fixed frequency on a feasible spanning prefix. The required last-row product inequality still holds on the balanced examples for every list of counts. There is no reversal of the full probability comparison here.

## Reading the partition

At [the pinned revision](../sb-finite-counts/six.md#include-the-neighboring-unions) `df119fd2fc0e330fb09f51723a5083789e7e2e12` each named family fixes a support $W$, additional positions in a plane, and **three** independent cosets modulo the plane. It includes every choice of one or two positions in each represented coset.

* If the number of cosets stays exactly three, the sums are always nonnegative. Their label rank is five, so their contributions are zero above six omissions. Such families leave other unions uncovered.
* Keeping that same grouping rule with an arbitrary number of independent cosets gives a sharp transition. The [exact family sum](family.md#sum-over-actual-positions) is nonnegative through six omissions and can be negative at seven. This extension to four or more cosets is explicit. It does not change any claimed case of the parent.
* For any interpretation that partitions **all** the unions at a fixed frequency, the [negative total](total.md#full-cross-difference-by-counting-subsets) forces at least one negative part. Even combining the entire remainder outside the original triples cannot restore a universal sign.

## One witness

Use $N=33,K=26$ and consider the last row. In a six-dimensional binary space take a basis $x,z_1,\ldots,z_5$. Label the 32 prefix positions by two copies of $x$ and three copies each of $z_i,z_i+x$ for each $i$. The columns of the spanning prefix are a basis of the label matrix's kernel. Use the two $x$ positions as $W$. A minimum receiver can sample a row basis inside the prefix. This is one attainable exposure on the prescribed sampling law.

Fix two copies of $z_1$ and one of $z_1+x$ as the additional plane positions. From each of the other four classes take any one or two of its six positions. This gives $21^4=194481$ unions. Every repetition is retained by position. The scales are those of the parent, with both tables multiplied by two.

| Prescribed quantity at seven omissions | Value |
|---|---|
| Positive term summed over that family | $60466176$ |
| Term subtracted over that family | $61585920$ |
| Whole family | $-1119744$ |
| All unions together at $W$ | $-80621568$ |

The [direct rank checks](total.md#direct-rank-replay) include the six-omission control with family sum $96$ and the $N=23,K=16$ case with family sum $-8192$ but positive total $2279424$. For the general construction at $s=d-2\ge5$ classes the [normalized total](total.md#full-cross-difference-by-counting-subsets) is

```math
\frac{\sum_U G_d(U)}{2\cdot36^s}
=-\frac23-\frac{(s-5)(21s+32)}{24}.
```

## What the loss means

The experiment uses one list of $N$ independent uniform binary rows of dimension $K$. Receivers independently sample uniform subsets of their prescribed sizes $m_i$, independently of the list. All must span. The redraw keeps the $J$ positions common to **all** receivers shared and independently replaces every other received occurrence. The values cost $NK$ and $K(J+\sum_i(m_i-J))$ fair bits respectively. Both models use the same mask law and no feedback. Extra signs in the proof represent the existing final uniform row.

The negative sum compares two normalized character magnitudes when the omission count increases by one. It rules out proving the required order by compensating losses across unions at a fixed frequency. The [product proof](product.md) instead conditions first on magnitudes of sign sums. At each step all remaining factors are nonincreasing in a common scalar. This proves the positive product comparison at these prefixes even for arbitrary multiplicities. For the two neighboring counts $K,K+1$, the [two-count argument](product.md#the-model-comparison) also proves the true averaged spanning probability is at least the redraw probability across all prefixes.

The unrestricted fixed-count comparison remains open here, as does the general erasure-averaged sign. The [source audit](prior.md) separates the published erasure assertion, earlier failures of stronger tests, and nearby matroid counting results. Priority is open. For the [decoder obligation](../../../../../../OBLIGATIONS.md) these results delimit a method for one random linear representation. Optimizing a common deterministic decoder over all first-message partitions at equal first budget remains necessary. No class consequence follows.

## Verification and next decision

[family.py](family.py) checks 1635 individual formulas and nine complete families with the parent's kernel program. [prefix.cpp](prefix.cpp) independently eliminates retained rows on seven prefixes and directly counts ordered omission pairs. It passed with undefined-behavior checking. [scores.py](scores.py) checks full score distributions by direct sampling-set enumeration on three small prefixes, then tests exact reciprocal and repeated-count products on six larger parameter choices. [Union.lean](Union.lean) checks the two negative signs after counting and the centered scalar product step at trust zero. Only `propext`, `Classical.choice` and `Quot.sound` appear in the reported axioms. The family enumeration identities, probabilistic interpretation and reduction to scalar comparisons are hand proofs. No independent review or end-to-end formalization is claimed.

I recommend retiring the universal single-frequency order above six omissions. A test of the conditional product should allow contributions at different frequencies to interact. Review should check the forced plane positions in row B, the count of nullity-one extensions in the full sum, and the conditional symmetries of the sign sums.

For replay from this directory use Python with assertions enabled, Clang with C++20 and the pinned Lean toolchain with the project's adjacent math dependencies built.

```sh
set -e
python3 -B family.py
python3 -B scores.py
out="$(mktemp -d)/prefix"
clang++ -O3 -std=c++20 -Wall -Wextra -Werror prefix.cpp -o "$out"
"$out"
clang++ -O2 -std=c++20 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=undefined prefix.cpp -o "$out"
"$out"
ticket="$PWD"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
"$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$ticket/Union.lean"
```
