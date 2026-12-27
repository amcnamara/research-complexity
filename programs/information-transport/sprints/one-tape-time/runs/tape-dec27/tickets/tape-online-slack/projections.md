# Rank on many small sets of supplied pairs

ONLINE · [Online obligation](../../../../../../OBLIGATIONS.md) · Candidate projection bounds

Use the [honest graph and accepted enlargement](boundary.md) of size at most $`2^{n+\Delta}`$. Take $`n\ge2`$. In this note use the **ceiling** $`p=\lceil\log_2 n\rceil`$ so the lags $`2^j`$ for $`0\le j\lt p`$ cover every possible term even at non-dyadic lengths. For a nonempty set $S$ of positions let

```math
b(S)=\mathrm{rank}_{\mathbb F_2}\, A[S,\bar S],\qquad
d(S)=\log_2 |P_S H|=|S|+b(S).
```

The projection $`P_S`$ retains both coordinates of every pair in $S$. The second term counts the rank of the claims after the data in $S$ are fixed. Only information entering $S$ is used here.

## The product for an arbitrary partition

Let $`\mathcal P`$ partition the positions into parts of size at most $h$. Define the extra bits required for the full product of honest projections,

```math
R(\mathcal P)=\sum_{S\in\mathcal P} b(S).
```

Then

```math
R(\mathcal P)\ \ge\space
n-\frac{\sum_{S\in\mathcal P}|S|\log_2|S|+2^p-1}{p}
\ \ge\ K_h:=n-\frac{n\log_2 h+2^p-1}{p}.
\qquad (5)
```

In particular for $`h\le n^\alpha`$ the full product has at least $`2^{(2-\alpha-2/p)n}`$ words. The proof works for an arbitrary partition, even one chosen after observing an input. The path argument must still account for the choices of donors and records.

### A minor at each lag

Put $`l=2^j`$. Group the members of $S$ by residue modulo $l$. In each group split by the next bit, equivalently by the two residues modulo $`2l`$. Let $`m_j(S)`$ be the sum over groups of the smaller child size. Keep a largest child in each group, breaking ties arbitrarily. From these candidates remove rows $`i\lt l`$ and rows with $`i-l\in S`$. Each predecessor in the latter test belongs to the discarded child of the same group. Different rows charge different predecessors. Thus at least

```math
|S|-2m_j(S)-|S\cap[0,l)|
\qquad (6)
```

rows remain. Use exactly these rows, in increasing order, and the columns $`i-l`$ in the corresponding order. The columns are distinct and outside $S$. The diagonal entries are one. For retained rows $`i\gt t`$, a nonzero entry in row $i$, column $`t-l`$ would require

```math
i+l=t+2^k,\qquad k\gt j .
```

This implies $`i\equiv t\pmod l`$ but $`i\not\equiv t\pmod{2l}`$, impossible in a retained child. Thus the minor is unit upper triangular. In particular $`b(S)`$ is at least (6) for **each** lag. The estimates are averaged, since a minor at one lag may use the same physical positions as another.

### Loss over all lags

The low-digit groups form a binary tree, splitting by successively higher bits, with empty or singleton leaves at depth $p$. At a split with counts $a,b$, binary entropy dominates the two line segments from the endpoints to its midpoint by concavity. With $`0\log_2 0=0`$ this gives

```math
2\min(a,b)\le (a+b)\log_2(a+b)-a\log_2 a-b\log_2 b .
```

Sum down the tree to get $`2\sum_j m_j(S)\le |S|\log_2 |S|`$. At lag $l$ the initial losses $`|S\cap[0,l)|`$ sum to exactly $l$ over the partition. Summing (6) over all parts and lags and dividing by $p$ proves (5).

## A single common record

Take a nonempty class $C$ of honest words that can all donate on **one** partition $`\mathcal P`$. Write $`D=n-\log_2|C|`$. If every product choice from their projections is accepted, then

```math
n+\Delta\ \ge\ \sum_{S\in\mathcal P}\log_2|P_S C|
\ \ge\ n+R(\mathcal P)-(p+1)D .
\qquad (7)
```

There is also a bound with the number of parts in place of $`p+1`$, since a restriction to $C$ loses at most $D$ bits in any one linear projection. In particular taking the smaller of these factors is valid. The first inequality in (7) needs simultaneous compatibility. The second holds on its own for every nonempty $C$ and fixed partition.

**Proof.** Draw $X$ uniformly from the data underlying $C$. Write $`U_S`$ for $S$ together with all data positions used in its claims. Each index occurs in at most $`p+1`$ such sets, since it supplies its own data and at most one label per lag. Every fibre of the map from the bits in $`U_S`$ to the pairs in $S$ has size at most $`2^{|U_S|-d(S)}`$. Thus

```math
d(S)-\log_2|P_S C|\le |U_S|-H(X_{U_S}).
```

Here entropy is in bits. By the chain rule in a fixed order the right side is at most $`\sum_{i\in U_S}(1-H(X_i\mid X_{\lt i}))`$, since conditioning on fewer earlier bits cannot reduce entropy. Sum and use the multiplicity bound. The result is at most $`(p+1)(n-H(X))=(p+1)D`$. This is the uniform-reference case of [Gavinsky, Lovett, Saks and Srinivasan, Corollary 2.8](https://arxiv.org/pdf/1205.1478#page=5).

In particular it would be unsafe to pay the log deficit only once in (7). For example, at four pairs take the singleton partition and fix the first data bit to zero. Its own pair and the next pair each lose one bit, while $`D=1`$. The second loss is the same bit supplied as a claim. For a general word length and the same restriction, put each power of four $`i\lt n`$ in a separate part with the positive indices $`i-2^j`$ for $`2^j\lt i`$. These parts are disjoint, as the extra indices lie in $`[i/2,i)`$. Put the remaining positions in singletons. Each designated part recovers the first data bit from its own claim and other data. A fixed first bit therefore causes a loss of at least one in every such projection, giving order $p$ total loss from a one-bit restriction. This is a limit on the uniform multiplier of $D$ in (7), independent of any tape construction.

## Verification

[The finite checks](projections.py) cover 32,764 individual subsets through fourteen positions, 26,441 partitions through nine and 984,333 partition and nonempty donor-class combinations through four. They compare (5)–(7) by integer inequalities and do not require a tape interpretation. Run `python3 -B projections.py` in this directory.

* [Pivots.lean](Pivots.lean) proves `TapeSlack.no_larger_lag` and `TapeSlack.pivot_rank`. Given the next-bit condition, unit diagonal and tap support, the minor has full rank.
* [Minority.lean](Minority.lean) proves `TapeSlack.trie_bound` for any such binary tree by convexity of $`t\log t`$.

For the pinned Lean 4.19.0 and sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run from the checkout root.

```sh
D="$PWD/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-online-slack"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
  "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$D/Pivots.lean" &&
  "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$D/Minority.lean")
```

The axiom reports list `propext`, `Classical.choice` and `Quot.sound`. The choice and count of retained rows, assembly of the partition estimate, entropy argument and application to machine paths are hand proofs. No independent verification or priority claim is made.
