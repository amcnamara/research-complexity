# Which layers can share their factors?

**RED · [Faces](../../../../../../OBLIGATIONS.md) · Author results.** Compare [the full numerical bound](corner.md) at `c2506c30696fa60e1dabd346623b332c766a899a` with the following restrictions. In layer $k$, both bank words have exactly $k$ zeros, where $`1\le k\lt m`$. Matched tests have exactly $k$ prescribed zeros per label. Keep both orientations, independently at every label, and every common sign matrix. All costs refer to one simultaneous nonnegative factorization of the stated entries.

| Columns and tests at $p=m$ | Lower | Upper |
|---|---:|---:|
| Layer $k=1,2,3,4$ separately, at least $k$ prescribed zeros per label | $`\Omega(m^2)`$ | $`O(m^{8/3})`$ |
| Layer $k$ with $k/m$ bounded away from zero and one, matched tests | $`\Omega(m^3/\ln^2 m)`$ | $`O(m^3)`$ |
| All retained columns and all tests | $`\Omega(m^3/\ln^2 m)`$ | $`3m^3+O(m^2)`$ |

The first row includes matched tests and prescriptions with more zeros. Its upper bound needs the stated test restriction. For instance at $k=1$ it omits rows prescribing all ones at even one label. The last row uses the proof for the entire matrix. Neither adding lower bounds on disjoint submatrices nor extending the first construction to unmatched tests is needed for that proof.

The ordinary rank is exactly $`p(2m-1)+(m-1)^2`$ on **every** such single layer, already on matched tests. Indeed the span contains every bank single restricted to a label. Take the difference of two sign prices differing at one entry, then vary a prescribed bit at just that label by a swap. Apply both orientations. The sums of singles give the label indicator since $`m-k\gt0`$. Sign differences now supply the common products, and these functions span all rows. On a slice either bank has affine dimension $m-1$ by one-position swaps. Choose a basis consisting of the constant and $m-1$ singles on each bank. Products give a basis of their tensor product on the Cartesian product. Only the $`(m-1)^2`$ products of two nonconstant basis elements are shared across labels in this count.

## 1. Fixed proportions already give the lower bound

Write $`t=\min(k,m-k)`$. Choose $t$ disjoint pairs of positions, placing one zero per pair in either order and filling the rest by fixed bits to give exactly $k$ zeros. Use independent uniform choices on each pair when drawing the prescriptions. Use the same family of opposite words, indexed by their first bits $`z\in\{0,1\}^t`$ on the pairs.

Use winners and the neighbors obtained by swapping a prescribed pair. The price now has mean $2m$ and maximum at most $4m$. Taking the first sign moments on the **first** line of the changed pair and the first entries of the opposite pairs still gives exactly $`\sigma z`$. The other changed line has zero cross moments there. Keep $`R_i\le128Bm`$ in the notation of [the sign averages](corner.md#1-statement-and-weights). The discarded weight at each word is at most $1/32$.

Use [the rounded records](corner.md#2-information-on-a-line) at scale $h=32m/t$. Equal records give inner product differences of at most $t/(64m)$ on the kept list. The Hamming distance is at most $`4m\cdot t/(64m)+2t/32=t/8`$. Thus the entropy is at least $t/8$, while (6) there bounds each individual entropy by $`24000(m/t)^2`$ times the corresponding squared length. The sum of squared lengths on each list is at least $`t^3/(192000m^2)`$. Swapping one pair preserves the law exactly. The [label count](corner.md#3-sharing-across-both-sides-and-labels) now costs at most $`\log_2(1+t)`$, with each physical sign charged in at most two directions. Summing over $pt$ lists proves

```math
          p t^4\le 768000 B m^2\ln(128Bm)\log_2(1+t).
```

This proves the second lower bound in the table by restricting the full upper construction. The argument uses the same fixed zero **count** on both sides, without assigning a separate factorization to each choice of the zero positions.

## 2. Sparse layers and the common coefficients

Fix $`1\le k\le4`$ and $`k\lt m`$. Write $U,V$ for the sets of zeros in the two actual words. In a calculation at one label put the prescribed side first, transposing $H$ and interchanging $U,V$ if necessary. The prescription has zero set $Q$ of size $`r\ge k`$. Write $`d_i`$ for the number of negative signs in row $i$ and $`e_b`$ for the corresponding column count. Define

```math
 \alpha_i=\tfrac12\mathbf1_{d_i\gt0},\qquad\space
 \beta_b=\tfrac12\mathbf1_{e_b\gt0},\qquad\space
 C_{ib}=H_{ib}+\alpha_i+\beta_b+1/4 .
```

Then $`1/4\le C_{ib}\le9/4`$ since a negative sign makes both offsets positive. The same $C$ serves both sides in physical coordinates. Write $`C_i(V)=\sum_{b\in V} C_{ib}`$, $`C(U,V)=\sum_{i\in U} C_i(V)`$, and use the same sum convention for other matrices. Put

```math
 \begin{aligned}
 D(V)&=\sum_{b\in V}(\beta_b+1/4),&\space
 P_i&=2d_i-k\alpha_i,\\[0pt]
 Q_i(V)&=2(m-d_i)-\sum_{b\in V} H_{ib}-D(V),&\space
 F_i&=C_i(V)+Q_i(V)=2(m-d_i)+k\alpha_i .
 \end{aligned}
```

The $`P_i`$ are nonnegative because $`k\le4`$. Each $`Q_i(V)`$ is a nonnegative combination of literals on $V$, since it equals $`\sum_{b\in V}(3/4-\beta_b)+2\sum_{b\notin V}\mathbf1_{H_{ib}=1}`$. Also $`P_i+F_i=2m`$. The exact price is

```math
 S=C(U,V)+\sum_{i\in U}P_i+\sum_{a\in Q}Q_a(V)\space
       +(r-k)D(V)-2m|U\cap Q| .                                         \qquad (1)
```

Indeed the cost for an actual zero against a prescribed one is $`2d_i+\sum_{b\in V}H_{ib}`$. For an actual one against a prescribed zero it is $`2(m-d_i)-\sum_{b\in V}H_{ib}`$. Charging both on the intersection overcounts by exactly $2m$.

Call a prescription large if $`r\ge4k`$. Here $`S\ge(r-k)k`$ since each mismatch costs at least the number of opposite zeros. Thus $`S-C(U,V)\ge0`$ by the upper bound on $C$. By (1) this difference is a constant plus separate linear functions of the two sets. It is a nonnegative combination of the $4m$ literals. To see this, subtract the minimum of each separate function and leave the nonnegative minimum of the sum as a constant. For a linear function on a $k$-set, subtract its $k$-th smallest coefficient from all coefficients, which shifts its value by a constant. The negative coefficients can now be represented by positive multiples of complemented bits after removing the minimum. A complementary pair supplies the constant.

## 3. Share the positions away from prescribed zeros

Group the labels into groups of size at most $`g=\lceil m^{1/3}\rceil`$. In each group, in **physical** order, let $A$ be the union of zero sets of the left prescriptions that are not large. Let $B$ be the analogous union for the right side. Then $`|A|+|B|\le15g`$. These sets depend on the test. The group partition and the following dictionary of subsets are fixed before the test.

Take a prime $`1024g\lt q\lt2048g`$ by Bertrand's postulate. Assign the $m$ positions distinct polynomials of degree at most two over the field with $q$ elements, possible since $`q^3\ge m`$. Use all $`q^2`$ buckets, each the set of positions with a given value at a given argument. Two different positions share a bucket at at most two arguments by the root bound.

For each $`a\in A`$ take the average $`k_a(i)`$ of the bucket indicators containing $a$ but no other element of $A$, uniformly over the qualifying arguments. There are at least $`q-2|A|`$ of them. Define the matrix $`K_A`$ by columns $`k_a`$ for $`a\in A`$ and zero columns elsewhere. Its rows on $A$ are identity rows. Any other row has sum at most $`2|A|/(q-2|A|)\le1/32`$. Use the same rule for $`K_B`$, including the zero matrix for an empty set.

Define the common coefficient matrix

```math
                  W=(I-K_A) C (I-K_B)^\top .                              \qquad (2)
```

The rows on $A$ and columns on $B$ vanish. Every other entry is at least $1/4-2(9/4)/32=7/64$ by expanding the product and keeping the nonnegative double sum. Both $`(I-K_A) C`$ and $`C(I-K_B)^\top`$ are likewise nonnegative. Thus $W(U,V)$ is supplied by $`m^2`$ shared column functions per group, the indicators of the group and the two missing positions. All labels in the group use the **same** coefficients, including those with large prescriptions and those using the other bank.

## 4. Pay for what was removed

At a label prescribing the left side expand

```math
             C=W+K_A C+(I-K_A)C K_B^\top .                                \qquad (3)
```

The last term on $U,V$ uses only the label's fixed column functions $`\mathbf1_{i\in U}|V\cap J|`$ for buckets $J$. The coefficients are nonnegative by §3 and the averages defining $`K_B`$. For a large prescription the middle term is handled directly by $`|U\cap J|\mathbf1_{b\in V}`$, and the remaining literals were supplied in §2.

For a smaller prescription $`Q\subseteq A`$. Pay the terms of $`K_A C`$ for $`a\in A\setminus Q`$ directly as before. What remains of (1) is the nonnegative $(r-k)D(V)$, the nonnegative sum of $`P_i`$ on $`U\setminus Q`$, and one term for each $`a\in Q`$,

```math
       \left(\sum_{i\in U}k_a(i)\right)C_a(V)+Q_a(V)-F_a\mathbf1_{a\in U}.
```

For each qualifying bucket $J$ in the average for $a$, put $`c=|U\cap J|`$. Its summand is exactly

```math
      (c-1)_+ C_a(V)+(1-c)_+ Q_a(V)\space
          + F_a(\mathbf1_{c\ge1}-\mathbf1_{a\in U}).                     \qquad (4)
```

Here $`x_+=\max(x,0)`$. The identity uses $`C_a(V)+Q_a(V)=F_a`$. Each term is nonnegative since $`a\in J`$. The first two use the count functions times the literals on $V$. The third uses $`\mathbf1_{c\ge1}\mathbf1_{a\notin U}`$ for each possible $`a\in J`$. This last correction handles false hits of the bucket even when several actual zeros land there. Averaging the identities gives all required values exactly.

At a label prescribing the right side transpose (2), interchange $A,B$ and use (3) in the transposed order. The shared part remains the same physical function. Include both local lists, with unused coefficients zero. Per side and label we used at most $6m$ functions per bucket and $4m$ literals outside them. All are fixed on columns independently of the row, even though the weights selecting particular buckets may change. The total width is at most

```math
       \lceil p/g\rceil m^2+2p(6m q^2+4m)=O(m^2+pm^{5/3}).
```

This is an exact construction including joint mixtures by linearity. For $`r\lt k`$ the coefficient of $D(V)$ in (1) can be negative. The methods here do not settle the isolated sparse-column problem with every possible prescription. Even granting a free solution on all sparse columns, the fixed-proportion layer of §1 still forces the near-cubic cost in the full problem.

## 5. Reproducibility and boundaries

The bucket family is a standard polynomial design. Compare [Kautz and Singleton, Nonrandom binary superimposed codes](https://doi.org/10.1109/TIT.1964.1053689) and [the evaluation and incidence description in §II](https://web.stanford.edu/~aozgur/Allerton2018.pdf#page=2). Here we use all arguments, averaging only over buckets that isolate a specified position. For the prime interval see [Bertrand's postulate, opening statement](https://empslocal.ex.ac.uk/people/staff/rjchapma/etc/bertrand.pdf#page=1). The estimates needed after choosing the prime are proved above. Local academic lookup included Kautz and Singleton, the original DOI and arXiv 1808.01457. The original record has no local citation links, and version and coverage limits are as in [the main note](corner.md#5-checks-and-attribution). Priority for the interpolation and cost implications is unresolved.

[Finite replay](layers.py) builds the common and local coefficients using exact rational arithmetic. For $m=2,3$ it uses every sign matrix and word pair for fixed opposite matched prescriptions at two labels. Seeded cases at $m=5,9,17$ include large prescriptions and several actual zeros in a bucket. The replay uses a smaller prime with the required row sums checked directly. It checks 22,016 prices against the original formula, including 6,650 winners, 320 large-prescription cases, 9,661 positive shared contributions and 579 instances using the first term of (4) positively. [Lean](Layers.lean) checks (4), the residual bounds given the sums, the two scalar expansions, the large-prescription comparison and the swapped-pair distance estimate. Lean 4.19.0 with trust zero and warnings fatal reports only `propext`, `Classical.choice` and `Quot.sound`. The general constructions, information argument, rank and resource counts are hand proofs. No independent review.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-corner-table
python3 -B "$d/layers.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Layers.lean")
```
