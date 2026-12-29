# Dense late changes after the producer is fixed

**PRODUCT · circuit · candidate.** In [the previous two-law test](../l3-distinguishing-span/late.md) at `78af04988c394aacc113a1a3e5aae390815cff9f` the law could determine a set of last permissions and the whole calculation could then depend on it. Here the cut in the order is fixed. There can be polynomially many permissions to its right with arbitrary mutual interactions. A single producer allows **changes to the matrix** beyond that cut. This also gives one producer supporting every choice of many dense new equations on the unknown coefficients. All tests are on permissions alone.

## Last block

Use [the block scan](blocks.md) on $n$ positions, $`O(n)`$ rows, arbitrary nullity and width $g$, with the same $s$ as in [the price](laws.md#physical-price-of-the-producer). Specify $`0\le k\le s`$ last positions. Their permissions enter the common count guards. Their **columns** may still be unknown. Fix a family of possible suffix matrices and marks with at most $`2^{A n}`$ members for some $`A\ge1`$. The family is specified first, including the possibility of all suffix matrices and marks, where $`A=O(k+1)`$. Fix the common prefix matrix and interval.

Partition the first $`n-k`$ positions into blocks as before. Discard any unused lookahead at their end and refresh once more. Stop at this point. Every right side used by the prefix scan or this refresh depends only on the prefix columns, base form and version constants. In particular agreement in (5) was needed only for a vector in the **old** span. Injectivity on one further column in the analysis of the prefix is a condition for the proof, never a circuit input. All prefix and suffix counts are computed from the raw permissions at fixed indices. This choice of cut is why changing a late column is allowed even if it joins the old span.

Use $`F=\lceil128(A+2)n/s\rceil`$ trials. The argument after (3) unions over at most $`2^{(1+A)n}`$ cases. Before a suffix, mark or laws are chosen, fix one producer giving fewer than $`F/16`$ bad trials on each mask and each allowed completion. For any given completion choose one trial and one version uniformly. Run the remaining $k$ updates privately within this version. Use the ordinary boundary membership test from [the in-block update](blocks.md#work-inside-a-block) for its mark. By the shrinking-window invariant, a good version of a good trial needs no further reply from any other version and decides correctly. Thus pointwise error is below $`1/8`$ for this distribution, and one test has advantage at least $`3/4`$ for any two laws of opposite signs for that completion.

Even if the two laws are **joint laws on masks and completions**, there is one fixed choice of the trial and version attaining this advantage on average with each completion's own constants. In this assertion a test is a family of hardwirings indexed by the completion. The underlying span problem always fixes one matrix. We do not supply any information about it as advice on a mask.

The two prices from (8)–(10) are now

```math
 \begin{aligned}
      B_{\rm common}&\le (A+2)n^{7/2}2^{3g/2+O(u/\log_2 u)},\\[0pt]
      b_{\rm private}&\le (k+1)(n^2/s)2^{g+O(\sqrt u)} .              \qquad (12)
 \end{aligned}
```

Here (8) is divided by $p$ because only **one** version is run after the exchange. Private price includes all the dense corrections on the late columns, count and rank decisions, and one terminal query. Extra block boundaries change (9)'s multiplicity by at most a constant factor. For each specified completion, $`O(n)`$ samples and a positive threshold fix one decision by [the same tail](laws.md#one-decision). One list valid simultaneously for all completions needs only $`O((A+2)n)`$ samples by the same union bound. This costs a further

```math
 O\big((A+2)n\, b_{\rm private}+(A+2)n\log^2((A+2)n)\big)
```

for one completed decision on the common producer. Distinct completed decisions use separate such suffixes. A gap between this count and the cost of recomputing all producers can thus hold even for many independently chosen queries.

For fixed $`0\lt c\lt1/3`$ and $`g\le c\log_2 n`$, take $`k=\lfloor n^\rho\rfloor`$. For **all** suffix matrices take $`A=O(k+1)`$. Then the whole price is strictly below degree four for

```math
                       0\lt \rho\lt 1/2-3c/2 .                        \qquad (13)
```

Indeed $`s=n^{1/2}2^{-g/2+o(u)}`$, so $`k\le s`$ eventually. The common exponent is at most $`7/2+3c/2+\rho+o(1)`$ and the additional exponent with the longer common sample list is at most $`5/2+3c/2+2\rho+o(1)`$. If $A$ is bounded, for example for $`2^{O(n)}`$ specified modifications, one can take any $`\rho\lt(1-c)/2`$. For $`g=o(\log_2 n)`$ every fixed $`\rho\lt1/2`$ with $`\rho\gt0`$ works even for all matrices. These are unconditional dense interactions at the stated price, with no alignment hypothesis on the two laws' weights.

## New equations on old coefficients

Let the original fixed system on $`n_0`$ permissions be $`B x=t`$ with $`\mathrm{supp}(x)\subseteq T`$. After fixing the producer one may append $k$ arbitrary equations $`D x=d`$ and even choose them after seeing the two laws under consideration. To see this, in the space of $`n_0+1`$ coordinates use the following columns for a **failure** test with mark $`e_{n_0+1}`$.

* First take a fixed basis of the rows of $`[B\mid t]`$, always enabled. Include the first $`n_0`$ units on the complementary mask.
* Append the $k$ rows of $`[D\mid d]`$ as the changeable last columns, always enabled.

The failure test succeeds exactly for inconsistency. A combination separating the right side from the enabled column span gives a row vector zero on $T$ and one at the last coordinate. The units clear its other entries. Conversely a representation of the last unit gives such a separating combination by deleting the unit terms. The span separation used here follows by extending a basis of the enabled column span. Adding fixed permissions translates the interval and taking the complement reverses it, so the width stays $g$. Use $`n=n_0+O(n_0)+k`$ in (12). Dualize the **entire** positive circuit, including the common part, by interchanging AND and OR and interchanging constants. It now takes $T$ itself and returns the feasibility bit. The output of each dualized common gate is the complement of the corresponding gate on the complementary mask. This equality follows by induction even with arbitrary fan-out. Thus shared private prices and error are preserved. The bank for this use depends on $`B,t`$ and the number of new rows. The earlier variable-mark result without new equations had a bank independent of $t$ too.

For example, with a fixed matrix $U$ of $k$ column directions, allow an arbitrary dense $k$-row matrix $D$ and ask membership for $`B+U D`$. Adjoin $k$ always permitted coefficients $y$, use fixed equations $`Bx+Uy=t`$ and privately add $`y=Dx`$. This realizes the whole change including the constraints on unknown coefficients. Alternatively with $D$ fixed use common columns of $`\binom{B}{D}`$ in vertical concatenation and append the $k$ columns of $`\binom{U}{I_k}`$ privately with target $`(t,0)`$, allowing arbitrary $U$. Both costs include the extra permissions. At fixed $B$ a change of one selected factor need not preserve global distance promises. Arbitrary nullity and the absence of any distance hypothesis in the block argument are used here. No claim about choosing both factors freely, or deleting arbitrary earlier permissions for free, is needed.
