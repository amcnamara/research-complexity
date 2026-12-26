# Adding a pyramid on the existing binary inputs

Fix **any** masking of the [sparse prefix relation](../ge-lift-fields/fields.md) satisfying [its expansion condition (3)](../ge-lift-fields/condensation.md), both at `5bc9b9779e659aaba87e049424b8e22fbc74686d`. For every sufficiently large odd prime $p$ one can add the pyramid tests of [the earlier acyclic construction](../ge-synth-intersection/matching.md) at `a066cf8c2a19aa714f8cdf051f342ac679915a68` on the same two strings. Every matching answer retains exactly its original set of accepting input pairs. This **enlarges** the set of legal answers. The new tests cost at most as much as the old tests. The conclusion here is a joint expansion bound, with a counterexample to checking the two blocks separately.

## Logical relation

Start with $`K_{p-1,2p-1}`$ and write $`E=(p-1)(2p-1)`$, $u=3p-2$. Use [the split graph](../ge-lift-fields/selectors.md). Replace each site of degree $d$ by a path $`A_1,B_1,A_2,\ldots,B_{d-1},A_d`$, retaining the old color on the $A$ sites and attaching external edge $i$ to $`A_i`$. This adds $d-1$ sites on each side. The resulting graph has right excess $p$, maximum degree three, $V=4E-u$ sites and $M=5E-2u$ edges.

At each new site order the incident selection bits $`x_1,\ldots,x_d`$ and use one prefix bit $`s_i`$ per incidence. Use two clauses equating $`s_1=x_1`$, then three per disjunction equivalence $`s_i=s_{i-1}\lor x_i`$ and one exclusion $`\neg s_{i-1}\lor\neg x_i`$ per later position. End with the unit $`s_d`$. Passing implies exactly one selected edge per site, impossible by the imbalance. There are $`N=3M\lt30p^2`$ logical bits and $C=8M-V$ labels since a site contributes $4d-1$ clauses.

Add $`P=p(p+1)/2`$ logical bits, one for each interval $`[i,j]\subseteq[1,p]`$. A singleton must be true. Longer intervals must be true if both immediate subintervals obtained by deleting one endpoint are true. Use one implication clause per interval, including the singleton units. Add the negative apex unit on $[1,p]$. Passing all implications forces the apex to be true.

The answer set consists of the indices of **all** failed clauses, distinguished by block and location. The output alphabet has $F=C+P+1$ names. Each failure is one assignment on at most three logical bits. A label does not specify any witness to the XOR values.

## Physical product and extension lemma

Use the parent's parameters

```math
r=16\lceil\log_2 p\rceil,\qquad n=64rp,\qquad k=12,\qquad L=3kn=36n.
\qquad (1)
```

Alice has $kn$ binary addresses and Bob has $kn$ independent two-bit tables. Every pair of strings is allowed. Group the selected bits into $n$ consecutive groups of $k$ and take parity in each group to form $`z\in\{0,1\}^n`$. Every seed word occurs, even with Alice fixed. For each logical index $i$ a public $`r`$-subset $`A_i\subseteq[n]`$ specifies the parity of seed bits giving that logical value. We now use $A$ for this binary map on masks, with $`AB=\triangle_{i\in B}A_i`$ and logical word $`A^\top z`$. One logical query takes at most $2kr$ communication bits by sending addresses and replies. Verifying any label takes at most $6kr$. No online randomness or promise is used.

**Claim.** Suppose the old masks satisfy $`|AB|\ge r|B|/2`$ for every old set of size at most $p$. Such lists exist by the parent's (3). Keep those masks fixed. There is a choice of $P$ further masks on the very same $n$ positions such that for **all** old, new or mixed sets

```math
|AB|\ge r|B|/4 \qquad (1\le |B|\le p).
\qquad (2)
```

**Proof.** Choose fresh rows independently and uniformly among $`r`$-subsets, revealing the positions in each row without replacement. Fix $b$ old and $f$ new indices with $`f\ge1`$ and $`t=b+f\le p`$. Start at the XOR of the fixed old rows and toggle the $rf$ positions of just these new rows. Every step changes the current weight by one. Conditional on any past, the probability of a decrease is at most

```math
\frac{r(t-1)}{n-r+1}\le\frac1{64}.
```

Indeed, positions revealed earlier in the current row cannot be drawn again in it. An eligible position with odd parity must therefore occur in an earlier whole row. There are at most $t-1$ such rows, including the old ones.

With $h$ decreases the final weight is at least $`rb/2+rf-2h`$. A failure of (2) requires at least $`a=rt/8`$ decreases, an integer. If $`a\gt rf`$ it is impossible. For any fixed $a$ steps the probability they all decrease is at most $`64^{-a}`$ by successive conditioning. A union bound gives

```math
\Pr[\text{failure on this set}]\le \binom{rf}{a}64^{-a}
 \le (e/8)^{rt/8}.
```

There are fewer than $`(31p^2)^t`$ choices of size $t$. The sum over $`1\le t\le p`$ is bounded by a geometric sum with ratio at most $`31p^{2-2\log_2(8/e)}=o(1)`$. Old-only sets already pass. This proves (2) uniformly in the fixed list. Fix one successful extension once for each size. The added public data takes $`O(Pr\log n)`$ bits. Neither efficient construction nor uniformity is assumed.

Any collection of at most $p$ logical coordinates now has independent rows over the binary field. All assignments to those coordinates occur. In particular every single label is attainable. Global independence of the logical values need not hold.

## Adverse test

Require the same bound $`r|B|/2`$ **within** each block only. It is possible to give the pyramid apex the exact mask of an old terminal prefix. For example, use any $P$ distinct old rows including that one, with the chosen one at the apex. There are more than $P$ old rows. The two individual expansion tests pass. Reading this one logical bit finds a valid answer on every input. Zero violates the matching unit and one violates the negative apex unit. Cost is at most $2kr$ bits, also giving a logarithmic PPAD protocol by opening a path to the selected answer. The two-row XOR vanishes across blocks.

Thus the logical product must be handled before restricting its input. Separate guarantees for the two decodings can leave an easy cross-block choice of answer. The joint condition rules out this example and supplies the quantitative margin for the rank proof.
