# Sharing one branch network across all cells

This proves the [joint size statement](price-statement.md). First we remove correction lists on a restriction. Then we keep the cost of **joint** positive computation through a change of variables. Both operations are unconditional. The only use of the earlier hardness premise is at the end.

## 1. Avoiding every listed support

Take any size-$`u`$ one-NOT circuit with guard $G$, positive circuit $H$ after the cut and total increasing answer $`g=H(x,\neg G)`$. For an integer $`d\ge1`$ use two new banks of $d$ disjoint pairs each. Form

```math
I=\bigwedge_{\ell=1}^d(p_{\ell,0}\lor p_{\ell,1}),\qquad
J=\bigvee_{\ell=1}^d(q_{\ell,0}\land q_{\ell,1}).
```

Use the modified guard and output

```math
G'=J\lor(I\land G),\qquad
g'=J\lor(I\land H(x,\neg G'))=J\lor(I\land g).
\qquad (8)
```

Feed $`G'`$ only to the NOT, keeping any other uses of $G$ unchanged. This is increasing on all words and costs at most $`u+4d+2`$ gates. There are $`4d-2`$ gates for the banks and four more for the two clippings. Fix exactly one bit to one and the other to zero in each pair. Then $`I=1,J=0`$, and the guard, frozen branches and output restrict to their originals.

For a listed high word $z$ to be contained in **any** word on this restriction, $`J(z)=0`$ is necessary. Thus $`G'(z)=1`$ forces $`I(z)=1`$. Its first bank must specify the chosen bit of every pair. For a listed low word $w$ to contain any word on this restriction, $`I(w)=1`$ is necessary. Since $`G'(w)=0`$, we have $`J(w)=0`$. Its second bank must specify the chosen bit of every pair there. Each occurrence therefore excludes at most $`2^{-d}`$ of the restrictions. With fewer than $`2^d`$ occurrences in total, one restriction avoids all of them, simultaneously across the cells and **all** original inputs.

On that restriction the new positive masks remain positive at no higher joint cost. Every affine test restricts to an affine test after absorbing the fixed bits into its cutoff. Both coverage conditions still apply. There can be no error in any cell, since an error would require a surviving listed word. This converts the padded grid into a grid with **empty lists** for the unpadded source. The proof does not need a bound on the number of cells separately. Repeated occurrences of a single listed support can even be counted just once in this avoidance argument.

## 2. A bound for a joint positive DAG

Take $n$ blocks, now of side length $r$, still decoding each by OR of row ANDs. Let $`F=f\circ D`$. Suppose a positive outer circuit of cost $c$ computes $F$ using raw bits, $q$ parallel increasing affine-switched signals, and possibly other positive outputs from the same joint size-$`U`$ branch DAG as in the [statement](price-statement.md). There is no restriction on the slopes, intercepts or magnitudes. Take $`q\ge1`$ and a nonnegative integer $k$. Assume

```math
q\binom n{k+1}\left(\frac4r+\frac{8n}{r^2}\right)^{k+1}\lt1 .
\qquad (9)
```

A binomial coefficient beyond the range is zero. Put $`m=\lceil(16/3)\ln(2q)\rceil`$ and $`R=\sum_{j=0}^k 2^j\binom nj`$. Then

```math
S_0(f)\le c+(1+2mR)U+2(2^k-1)q .
\qquad (10)
```

If $`q=0`$ simply restrict $D$ to the identity at cost $`c+U`$.

### A single variable position per block

Independently choose a uniformly random row and column in each block. At their intersection put the original variable $`x_i`$. Put ones on the rest of the chosen row and zeros on the rest of the chosen column. Call all other positions free. Every assignment to the free positions decodes to $x$ because a one completes the row and a zero empties the column. Use all free positions zero for $`\ell(x)`$ and all one for $`r_+(x)`$. These are common ordered lower and upper maps.

For each test and block, write $`D_i`$ temporarily for the sum of **squared** coefficients of that block, $`v_i`$ for the coefficient of the variable position and $`S_i`$ for the sum of squares in free positions. Mark the block for this test if

```math
S_i\lt D_i/2\qquad\text{or}\qquad v_i^2\gt D_i/(8n).
```

Ignore zero-mass blocks. Each position is outside the free positions with probability at most $`2/r`$, and is the variable position with probability $`1/r^2`$. By averaging, the chance of a mark is at most $`4/r+8n/r^2`$. Independence over blocks and a union bound over tests and subsets of $`k+1`$ blocks give by (9) a single choice with at most $k$ marks for every test.

Fix these choices. Within one test write $B$ for its marked set, and $`\sigma^2=\sum_i S_i`$. Cauchy–Schwarz gives

```math
\left(\sum_{i\notin B}|v_i|\right)^2
\le n\sum_{i\notin B} v_i^2
\le\frac18\sum_{i\notin B} D_i
\le \frac{\sigma^2}{4}. \qquad (11)
```

### A small common set of constant fillings

Fill each free position by an independent fair bit. Pair this filling with its complement on **free positions only**. The difference in that test's scores between the two fillings is $`Z=\sum_p w_p\epsilon_p`$ on the free coefficients, with independent uniform signs. This difference is independent of the original input because the variable positions are identical in both evaluations. Expanding gives

```math
\mathbb E Z^2=\sigma^2,\qquad
\mathbb E Z^4=\sum_p w_p^4+6\sum_{p\lt h}w_p^2 w_h^2
\le 3\sigma^4 .
```

For $`\sigma\gt0`$, on the event $`|Z|\lt\sigma/2`$ the contribution to the second moment is at most $`\sigma^2/4`$. The remaining contribution is at most $`\sqrt{\mathbb E Z^4\Pr[|Z|\ge\sigma/2]}`$ by Cauchy–Schwarz. Thus a pair gives a gap of at least $`\sigma/2`$ with probability at least $`3/16`$. This also holds when $`\sigma=0`$. In $m$ independent pairs the probability some test gets no such pair is at most $`q\exp(-3m/16)\le1/2`$. Fix successful fillings. All choices so far may depend on the full description of the proposed circuit. No randomness is used at evaluation.

### Restoring the sharing

For any one test and any fixing of its marked variables, consider the two chosen fillings ordered by **score**. The ordering does not depend on the other variables. On this face the range width of the score in each filling is at most $`\sum_{i\notin B}|v_i|\le\sigma/2`$. Thus the maximum for the lower score is at most the minimum for the higher score. If that maximum is strictly below cutoff, take the lower scoring filling and the zero branch. Otherwise take the higher scoring filling and the one branch, including a tie. Either way the test is constant on that whole face at the chosen filling.

Use one copy of the **entire shared positive DAG** for each of the $`2m`$ fillings and each of the at most $R$ ways to specify a set of at most $k$ fixed variables and their values. Each such evaluation uses only wires and constants to prepare the input and gives **every** branch for that choice. For each signal on each of its faces take the specified wire from this collection. Since the filling lies between the two common representations and the signal is total increasing, this gives the two inequalities (4) in the [pullback proof](proof.md#4-positive-recombination-and-sharing). Recombining costs at most $`2(2^k-1)`$ gates per signal. Direct raw inputs of the outer circuit use the lower representation. One more copy of the shared positive DAG there supplies any direct positive side outputs. Positivity of the outer circuit places its answer between $`F(\ell(x))`$ and $`F(r_+(x))`$, both equal to $`f(x)`$. This proves (10).

For nonnegative coefficients a simplification is possible. Outside the marked blocks, it suffices that each variable coefficient is at most the sum of the free coefficients in its own block. With this marking rule a block fails with probability at most $`4/r`$ by averaging the **unsquared** mass in the chosen row and column. The all-zero and all-one free fillings now already supply the desired gap. The signed argument above does not rely on this simplification.

## 3. A near-quadratic obstruction

Use the [earlier one-NOT price, (1), (4) and (5)](https://github.com/amcnamara/research-complexity/blob/b324db8a895f2e73ae287de5ba46b7959a931809/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/price.md) under the external sparse matching hypothesis. The [fixed-budget check](https://github.com/amcnamara/research-complexity/blob/05f3ab61e48a1b7f2d13c730c6dfb838bf67d134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md#an-independent-level-comparison) gives the log-size comparison needed here already for two children. In detail, arbitrarily large integer caps $s$ admit an increasing $f$ with a one-NOT source of size at most $s$, on $`n=s^{o(1)}`$ inputs with $`S_0(f)\ge s^{2-o(1)}`$. We only need the exact version. Neither a randomized lower bound nor a sharper loss estimate is required. The premise comes from the [selected degree-three host statement](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L81-L107), using three slots per left vertex. This source dependency is separate from (8)–(11).

Set $`r=\lfloor s^{1/3}\rfloor`$. First substitute the blocks in that source, sharing each substituted input, to get $`g=f\circ D`$ of size at most $`u=s+(r^2-1)n=O(s)`$. Next use (8) with $`d=s`$. The final output has $`N=nr^2+4s=\Theta(s)`$ raw inputs and source size $`O(s)`$. Its restriction to **any** one-hot setting of the padding recovers $g$.

For a putative parallel computation of the final output, restrict the padding this way. The costs cannot increase and totality survives. If $`q\gt s^2`$, the claimed bound holds. Otherwise, for $`1\le q\le s^2`$ take $`k=6`$. The left side in (9) is at most

```math
s^2 n^7\left(4/r+8n/r^2\right)^7\le s^{-1/3+o(1)}.
```

We have $`m=O(\log s)`$, $`R=O((n+1)^6)=s^{o(1)}`$. Thus (10) and the direct case of no tests give

```math
s^{2-o(1)}\le S_0(f)\le s^{o(1)}(c+U+q).
\qquad (12)
```

This bound allows redesign of all raw tests and the entire positive circuit. Each parallel output costs just one unit besides the shared positive gates, even for a test with arbitrarily many nonzero coefficients.

Now consider a cell system on the **supplied** final source. If it uses fewer than $`2^s`$ listed words overall, choose the one-hot setting by Section 1 after inspecting the system. On $g$ all lists can be dropped. In the construction of [Section 5 of the proof](proof.md#5-corrected-cells-give-the-parallel-signals), use the two original frozen branches and all the masks jointly. Computing the two branches of every cell signal now needs at most

```math
U\le 2u+V+4ab,\qquad c\le 2u+ab+1,\qquad q=ab .
```

Indeed for each cell we need just the two AND-then-OR combinations of its masks with the existing frozen wires. The joint bound also applies when the chosen mask circuit shares those frozen wires, since copying them once is allowed. Equation (12) applies directly to this realization on $g$. The $`O(s)`$ terms can be absorbed, leaving

```math
V+ab\ge s^{2-o(1)} . \qquad (13)
```

This yields the following sharper interpretation. Even if $a$ and $b$ are completely uncharged, there are at most $`V+nr^2+2`$ different mask wires on the surviving restriction. Keep one occurrence of each distinct row and column mask function there. Every coverage condition persists, and each retained pair still has its original error-free test. Apply the same argument to this smaller grid. Then

```math
V+\min(a,V+nr^2+2)\min(b,V+nr^2+2)\ge s^{2-o(1)} .
\qquad (14)
```

In particular $`V\ge s^{1-o(1)}`$ since $`nr^2=s^{2/3+o(1)}`$. If $`V\le s^{1+o(1)}`$, **both** mask counts must be at least $`s^{1-o(1)}`$. Repeating the same internal wire under many names cannot achieve this. As specified, $V$ counts all positive gates needed by the masks, including reused source gates once. If such taps were supplied at no charge, (13) would still hold since adding the full positive source cost is linear, while the wire count in (14) would have to include the additional free taps. The two estimates measure restrictions on a proposed grid. They do not rule out polynomial grids or imply a superpolynomial lower bound on positive size.
