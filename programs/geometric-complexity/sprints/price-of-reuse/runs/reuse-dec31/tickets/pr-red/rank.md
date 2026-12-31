# The size of an optimal energy witness

**RED · [faces](../../../../../../OBLIGATIONS.md) · hand proof.** Test (2) of [the brief](../../../../SPRINT.md) can always attain its best value on a principal subtable with **no clipped distinct pairs**. Its certificate on a table of real rank $r$ is at most $`r(r+1)/2`$. The exponent two is necessary even for actual register switches on all-price pairs, with an important cost qualification. The largest examples below spend more than the cubic cap. The [cubic example](escape.md) avoids this cap problem on a hypothetical benchmark input but still pays cubic installation cost.

## 1. Clipping and a trace form

Take any finite nonnegative table $A$ with positive diagonal. Drop zero diagonals as in [the addition lemma](addition.md) if necessary. Use the symmetric kernel and reciprocal minimum

```math
 K_{ij}=\min\{1,A_{ij}A_{ji}/(A_{ii}A_{jj})\},\qquad
 E(A)=1/\min_{p\ge0,\ \sum_i p_i=1}p^\top Kp.
```

Take a minimizer $p$ of smallest support $S$, which exists by compactness and finiteness. Work only on $S$. As in [ENERGY's variation argument](../pr-energy/weights.md) at `afc87f092b61f0e61daa7433c964e62d0abc9bca`, $`u^\top Kp=0`$ for every vector $u$ of sum zero, because $`p\pm t u`$ are both feasible for small $t$. The second variation gives $`u^\top Ku\ge0`$. If equality held for a nonzero such $u$, the entire feasible line segment would minimize, including an endpoint with smaller support. Thus the form is positive definite on the zero-sum subspace. The complementary vector $p$ is orthogonal to it in this form, with $`p^\top Kp\ge\sum p_i^2\gt0`$. This proves positive definiteness on the whole support.

Testing $`e_i-e_j`$ gives $`2-2K_{ij}\gt0`$ for distinct indices on $S$. Therefore all entries here equal the raw ratios. In a real rank factorization $`A_{ij}=u_i^\top v_j`$ set $`X_i=v_i u_i^\top/A_{ii}`$. On $S$,

```math
 K_{ij}=\mathrm{tr}(X_i X_j),\qquad
 \mathrm{tr}\left(\left(\sum_{i\in S}c_i X_i\right)^2\right)
   = c^\top K c\gt 0\quad(c\ne0).
```

Consequently the symmetric parts of the $`X_i`$ are linearly independent. Otherwise a nontrivial combination would be skew-symmetric and its squared matrix would have trace equal to the negative sum of the entry squares. Counting symmetric entries and using the unit diagonal gives

```math
 E(A)\le |S|\le r(r+1)/2.                                           \qquad (12)
```

The rank of the supported subtable itself suffices. On a common set of negative columns in dimension $D$ the affine loss formula gives $`r\le D+1`$, regardless of the lifts. Thus a win by this test needs $`r=\omega(\sqrt{D\log D})`$ on the unclipped witness, and it never certifies more than $`O(n^4)`$. The actual negative lift size gives the separate upper bound $a$. No corresponding rank bound for (3) is used.

For exact crossed zeros compare [Friesen, Hamed, Lee and Theis, v3, section 1, (2)](https://arxiv.org/pdf/1208.2920v3#page=1), reporting the field-independent rank-squared bound of Dietzfelbinger, Hromkovič and Schnitger by entrywise products. Their rational examples in Theorem 5.1 have signs, so they do not supply a nonnegative loss table. Here the minimization step deals with arbitrary clipping and strictly positive crosses. No priority claim for the rank inequality.

## 2. Two banks realize a tensor product

Use [Shigeta and Amano, v2, Theorem 1 and the final count in its proof](https://arxiv.org/pdf/1311.6192v2#page=3) as an external input. For integers $`p,h\ge2`$ they partition the edges on $`m=p^{2h-1}`$ labels into $`b=O(h p^h)`$ ordered bicliques in the following sense. Every unordered edge is covered once or twice. In the latter case the two orientations are opposite. Their count is at most

```math
 (2h-1)p^{h-1}(p-1)+\sum_{i=1}^{h-1}i p^i(p-1).
```

In particular the constant is uniform. Write $`L_j,R_j`$ for the two disjoint sides. For labels $s,t$ put

```math
 U_s=(1,([s\in L_j])_j),\qquad V_t=(1,(-[t\in R_j])_j),
 \qquad F_{st}=U_s^\top V_t.
```

No oriented edge is repeated. Thus $F$ is binary, has diagonal one and satisfies $`F_{st}F_{ts}=0`$ for distinct labels. This is the complement of their oriented incidence sum. We use the vertex count of Theorem 1 directly. The opening parameter line of the proof of Theorem 2 in v2 prints a different exponent.

Use $`N=m^2`$ starts indexed by $`x=(s,s')`$ and ends by $`y=(t,t')`$. On two disjoint data banks of $`b+1`$ bits put the indicators $`U_s,U_{s'}`$ into the starting mask. Assign column $y$ the coefficients $`T(V_t)_i(V_{t'})_j`$ on the corresponding ambient directions $`D_{ij}`$ between banks from [the count construction](escape.md). The elementary payload then reads

```math
             T J_{xy}=T F_{st} F_{s't'} .
```

The closing reading is twice this. For distinct pairs one factor has a crossed zero and so does $J$. All end masks ignore these banks.

For completeness take distinct binary codes of length $`l=\lceil\log_2 N\rceil`$ for the pairs. Represent each digit by choosing one of two labels, use three copies for the starts and one fresh copy for the ends. Include one anchor in all starts. Use the anchor and the complement of the three copies of code $y$ within their banks for the end probe. Thus the hit count is one plus three times the Hamming distance. The total number of data bits needed is $`2(b+1)+8l+1`$. All the sign checks of (10) in [the count construction](escape.md) apply exactly. Specifically, the added translated vertex has minimum score at least zero because at one hit $`TJ_{xx}=T\ge1`$, and otherwise there are at least four hits. The interval, hull, background and final permutation image of that construction work unchanged with this $N$. They give original positive witnesses in the product presentation and the full table (11). Both scores are at least $`N/2`$.

Choose $`p=h=\lfloor\log_2 n/\log_2\log_2 n\rfloor`$ for all sufficiently large $n$. Then $`p^{p+1}=o(n)`$ by taking logarithms, since the saving in $`p\log_2 p`$ from $`\log_2 n`$ is at least $`(\log_2 n)\log_2\log_2\log_2 n/\log_2\log_2 n`$. Hence the banks fit in $`d=2\lfloor(n-\lceil\log_2(n+1)\rceil)/6\rfloor`$. Meanwhile

```math
 \log_2 N=(4p-2)\log_2 p=(4-o(1))\log_2 n.
```

This realizes $`n^{4-o(1)}`$ for **both** scores on coded switches. The same bodies still have both ordinary ceilings. The cost in (7) is $`s+4N+6+2g+2L`$ for input size $s$. Already the negative score forces more than $`n^3`$ inequalities on any negative lift of these bodies eventually. This is a boundary for the unrestricted size of the table statistic, with **zero gain** for the capped lower-bound problem. In particular it cannot justify augmenting an arbitrary input and transferring that statistic back for free.

The support reduction, trace estimate and transfer are by hand. [Switch.lean](Switch.lean) covers the scalar feasibility and ratio estimates. Its specific binary identity concerns only the smaller three-bank construction. The growing ordered partition is an external theorem, with no independent review here.
