# A single paid change to the outside pairs

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author candidate · [signed checks](paid.py) · [arithmetic](Payment.lean)

This branch certifies all cut signs simultaneously on the genuine ternary families, including their positive smoothings and arbitrary relabelings. It uses one shared quadratic correction at a group, of potentially high rank. Its proof also pays for what the outside record omits. It is a **sufficient** test. Uncovered genuine arrays still need a different argument.

## What is selected

Use [the signed input](../../../../MODEL.md#the-registered-test) with $s$ slots, $k=3s$, $`d=\binom k2`$ pairs, field width $w=dJ$ and $N=2dw$ bits. Subtract the two whole fields on each pair. A negative entry fails. Write

```math
 M=2\sum_e Y_e,\qquad H_i=s\sum_jY_{ij},\qquad Z_{ij}=s(s-1)Y_{ij},
 \qquad P(S)=M-H(S)+Z(E(S)).
```

On nonnegative nonzero inputs $P=MF$. On zero take all the witnesses zero. No condition on either unsigned field separately is needed beyond its original bits.

Fix positive integers $a,b,q$. Call a label heavy if $`aH_i\ge M`$, write $D$ for the heavy set and $R$ for its complement. A deterministic circuit may propose any partition of $R$ into at most $q$ cells, possibly after reading the full input. A single count of all $R$ suffices below. All choices including heavy membership are forced by the same corner.

Require $`Z(E(X))\ge H(X)`$ on every $3a$-subset $X$ of $D$. For a genuine array, the number of mask hits there has first two moments $H(X)/M$ and $(H(X)+2 Z(E(X)))/M$. Its mean is at least three. Nonnegative variance implies the test. On any passing input, removing such an $X$ from a cut cannot increase $P$, since the internal excess and the crossing to the rest are nonnegative. Thus it suffices to check all cuts using fewer than $3a$ heavy labels. This use of deletion follows [the support argument](../cc-moment-superposed/cover.md) at `3b11ff17ae31ac9ae6d65053b4670caf6451242d`, with a global floor here.

## Legal payments

For every subset $B$ of at most $b$ labels allow two multilinear quadratic polynomials. Require zero unless $`B\subseteq R`$.

1. A local payment $`L_B`$ in the heavy bits and the bits of $B$.
2. A payment $`T_B`$ on the whole word, invariant under permutations within each proposed cell outside $B$. Equivalently it can read the heavy bits, the named bits of $B$ and the cell counts on $`R\setminus B`$.

All constants, linear coefficients and pair coefficients can be real, of either sign. Require the **coefficient identity**

```math
                         P=\sum_B(L_B+T_B).                       \qquad (1)
```

Require each payment nonnegative on every reduced cut. For $`L_B`$ it suffices to take all assignments to $B$ and every heavy selection of size below $3a$. For $`T_B`$ also enumerate the vector of counts on the unnamed labels. A prefix of the required length in each cell is a representative. A quadratic's invariance is imposed simply by equality of coefficients under each allowed transposition. There is no unknown function of the counts in (1). In particular the payments need not satisfy the mass, row or support constraints of individual mask laws.

A feasible point proves the signs on every reduced cut, hence all signs. Conversely, for an arbitrary strict loser on a nonnegative array, either a heavy test fails or deletion leaves a strict loser contradicting (1). This proves safety also outside the mandatory set. The other word modes keep their original nonnegative readings after the entry check. The common winner, exact ties and strict losers are unaltered. The proof does not choose a shift in the separate Hamming formulation.

## Outside record, actual slack and composition

Fix any group $`G\subseteq R`$. For the outside selected labels $U$ use the one quadratic record

```math
            Q_G(U)=\sum_{B\cap G=\varnothing} L_B(U).
```

For every inside selection $`X\subseteq G`$ and every reduced outside assignment, (1) gives

```math
 P(X\cup U)-Q_G(U)=
         \sum_{B\cap G\ne\varnothing}L_B(X\cup U)+\sum_B T_B(X\cup U)\ge0 .
                                                                    \qquad (2)
```

Both sides of the lower comparison have paid sign checks. A zero of $P$ forces $`Q_G`$ and every summand of the difference to be zero. In particular a positive constant charged indiscriminately at every near tie would fail. All histories use the same coefficients of $`Q_G`$, even when different numbers of inside labels are selected. A payment with a nonconstant count argument was charged in full at the first step. If $G$ grows, only remove the newly touched local payments. Along a tree of disjoint groups each local payment can be charged on first contact in any fixed traversal. The sign checks are shared across the whole traversal. In a calculation of the record itself only the membership of $B$ in the retained list is needed. No enumeration of inside histories occurs. The [cost of keeping losses](sharing.md) is avoided precisely by paying strict contributions in (2).

## One physical lift

Here is a loose explicit accounting. Let $`A=\sum_{i=0}^{\min(3a-1,k)}\binom ki`$ and $`C=\sum_{i=0}^{\min(b,k)}\binom ki`$. For $`a,b,q\le k`$ and a partition circuit with $`B_0`$ gates, a bound on the total number of inequalities is

```math
   O\left(N+B_0+k^{10}(w+1)^2
       \left(1+\binom{k}{3a}+C A\,2^b(k+1)^q\right)\right).       \qquad (3)
```

Set the out-of-range binomial to zero. To verify the count use $2N$ input bounds, at most four inequalities per AND, and equations for NOT and wiring. Comparisons of the decoded integers and the heavy thresholds use $`O(w+\log k)`$ bits. Enumerate the heavy subsets by label names. Test their validity by Boolean conjunctions. Gate the deletion inequalities by validity. Test also that a generated assignment belongs to the proposed named cells. For a proposed count, select the first available unnamed labels by prefix sums and comparisons, disabling a test if the count is unavailable. Even rescanning all labels for each selected index takes at most $`O(k^4(w+1)^2)`$ gates per test. Each slot uses $`O(k^2)`$ real coefficients. Checking all transpositions by scanning all coefficients costs $`O(k^4)`$ guarded equalities per slot. Inactive slots and unwanted coefficients are set to zero by the same bit guards.

For clarity put $`K=100 k^4 2^w`$. At any feasible corner every slot value on the empty, singleton and doubleton cuts lies between zero and the corresponding $P$, by (1) and the required tests. All those cuts are reduced. Taking differences of at most four such values bounds each coefficient by $K$, also at zero. Impose these bounds explicitly. A guarded test of a slot can use the following four inequalities per coefficient $c$ and forced indicator $v$ of its monomial on the representative.

```math
                -Kv\le u\le Kv,\qquad
                -K(1-v)\le u-c\le K(1-v).
```

They force $u=cv$ at a corner. Require the sum of the products nonnegative, relaxing by $`4k^2K`$ when disabled. This same relaxation covers the guarded equalities and deletion tests in both directions as needed. No product of two free real variables occurs. These bounds include generating the indicators once per test and coefficient. They also allow explicitly forming $`Q_G`$ for a fixed traversal of at most $2k$ groups by summing gated coefficients.

All integer coefficients take $`O(w+\log k)`$ bits. The loops, counters, tests and masks of coefficients in the equations are generated in time polynomial in (3), given a similarly generated partition circuit. The grid width is generated by integer powers and bit lengths as in [controls.py](../../../../controls.py). This is an ordinary bounded real lift. If explicit rational corner witnesses are desired, a vertex of the bounded fiber has polynomial bit length in the description by clearing the equations and bounding determinants by the product of row norms. No witness is used to select a circuit gate. For fixed parameters the price is polynomial. For polylogarithmic parameters the price is quasipolynomial, with the same bounds on the selector. These are prices for the branch on its covered inputs.
## Coverage and a genuine change of finite differences

Use $a=12,b=4,q=1$ here. A sufficient condition is a decomposition of the loss into a part symmetric on all rare labels and a nonnegative sum of mask losses on masks meeting $R$ at most four times. The symmetric part need only pass the reduced tests. For each such mask put its weighted $g(j)=(j-1)(j-2)/2$ into the local payment indexed by its rare part, where $j$ is the number of selected mask members. It is a quadratic. The witness can use this argument without the lift enumerating the masks, finding a law, or naming their heavy portions. One may also use different symmetric parts with four exceptional labels apiece. Only (1) and reduced safety are tested.

On the [ternary inputs](rank.md#model-and-conclusion) all fillers are heavy. The unperturbed law has at most three nonfillers in any mask. The uniform perturbation gives the single symmetric payment with normalized profile

```math
          1-|S|/3+\frac{s(s-1)}{3s(3s-1)}\binom{|S|}{2}.
```

It is positive by its mask interpretation. For a fixed pattern with $j$ chosen nonfillers, a completion by $r'$ uniform fillers out of $s$ with $v$ of them selected gives the normalized conditional cost

```math
         g(j)+(j-1)r'v/s+\binom v2\frac{r'(r'-1)}{s(s-1)} .
```

These formulas permit direct generation on the examples. In general no such symmetry in the fillers is assumed. Relabeling the full input merely permutes the available slots. The method works for arbitrary positive weights on line and marker patterns and arbitrary filler completions as long as the fillers stay heavy, including combinations with a symmetric background under the same condition.

In the [free-line sections](sharing.md#a-family-of-full-outside-sections-on-one-genuine-input) take the inside points as $G$. In units $`W/(1-\rho)`$ of normalized loss, on each affected outside pair the original line contributes $`3^{j(i)}`$. The correction removes it entirely. Across one outside point from each line versus the other outside points this removes a diagonal matrix of that rank, plus the uniform term of rank at most one. In particular the correction has rank at least the number of lines minus one, even allowing free diagonal completion. The finite difference on inserting one outside point changes by $`3^{j(i)}`$ between the two settings of its partner from this line alone. The uniform part has the same sign in this mixed difference. This exceeds the old normalized tolerance $1/(8W)$. On the older [two-environment tests](../cc-design-bundle/slopes.md#one-coordinate-can-expose-an-inside-choice), the crossing to the outside partner on the chosen line likewise disappears. In both experiments every removed term has its own nonnegative value even on all simultaneous toggles. The other line costs are preserved wherever their patterns avoid $G$. Changing multiple labels cannot exhaust a shared allowance because the identity (2) holds on the whole reduced cube.

## Strict neighbors at the same price

Take adjacent markers $`a_1,a_2`$ and two different fillers $`f_1,f_2`$. In decoded integer pair coordinates set

```math
       \Delta=[a_1a_2]+[f_1f_2]-[a_1f_2]-[a_2f_1].
```

Brackets denote single edges. Total and singleton readings are unchanged. The loss in units of unscaled mask mass changes by $`(x_{a_1}-x_{f_1})(x_{a_2}-x_{f_2})`$ for cut indicators $x$. This is one on the designated tests. At the original center take an integer clearing with all entries divisible by 32. Subtracting one trade gives a strict loser. Adding one trade is genuine by replacing two single-marker completions by a two-marker and an all-filler mask. The two outgoing masks take the common $s-2$ other fillers and respectively the pairs at the negative edges of $`\Delta`$. They have at least one unit available. The incoming masks take the positive pairs with the same core. Both meet the rare cap.

For the smoothed input let the clearing give mask mass $m$, so $M=s(s-1)m$. Use a power of two $`D_*`$ strictly above $`m\rho s^2`$, skipping equality to the exact two-adic part of any of the four positive changed coordinates. Here the two-adic part of $z$ means the largest power of two dividing $z$. We can take $`D_*\le32m\rho s^2`$ with the clearing used below. This is less than the available reserve $`m(1-\rho)s^3/W`$ in each outgoing mask for $`s\ge9`$. The adjacent marker pair and filler pair also have more than $`D_*`$ units. The negative neighbor now has a strict loser at every old tie, and the positive neighbor has the same type of payment proof. For the original center put $`D_*=1`$.

Both neighbors can be four bits from **one** encoding. On each touched pair of weight $z$ put $`u=z\bmod(2D_*)`$. Start the second field at $`36D_*`$ and add $`2D_*-u`$ if $`u\gt D_*`$. The first field is the second plus $z$. Since $`u\ne D_*`$ both fields have the $`D_*`$ bit off. Raising either field by $`D_*`$ changes just that bit. The mask mass $m=32W s(s-1)$ suffices at the original center. Multiply by $`s^{16}\binom{3s}2`$ for smoothing. These integers fit the original grid. The encoding just exhibits the distance. The proof uses only decoded differences, so applies also to every other legal encoding.

## The coupled trade and remaining controls

Use [the fixed-mass construction](../cc-marginal-coupling/coupling.md#one-deficit-for-all-blocks) and [its layouts](../cc-marginal-coupling/faces.md) at `40d790857fd93590e367000b2fee15cab73212bc` with $`s\ge5`$. Its central $H$ in that notation consists of all masks tight on all literal orientations, each with weight $`B^{14}`$ for $`B=2^{s^3}`$. Every such mask has at most four nonfillers by the expected number selected at a fair orientation. The filler singletons are at least $`(s-4)/(3s-4)\ge1/12`$ after normalization, by symmetry and at least four nonfillers in the layout. All changes below preserve them.

For each pinned variable with its indicated trade on a literal and a marker, apply the same two-pair switch with a common core of the opposite literal and $s-3$ other fillers. The outgoing masks have either two opposite literals or a marker and one literal. Both are tight on all orientations. The switch therefore costs only central reserve and its incoming masks have at most three nonfillers. The optional positive marker trade uses a core of fillers only. All required withdrawals together are at most $`2sB^{11}+2\lt B^{14}`$ per mask. This gives a direct positive witness on the same observed pair array for all the pins and their positive neighbors. No small-support property is required of the original pinned representation. The corresponding negative trade reads $-1$ at the marked orientation, so every feasible payment is excluded there by (1).

At $s=3$ the two parity laws have identical arrays, supported on heavy labels, and the unused labels have no effect. At $s=5$ the two-block controls have only heavy labels. The reduced tests check the complete loss, preserving the $t=2$ tie, the first negative reading $`-2^{-b}/8`$ at each legal depth and the free minimum $1/16$ for $t=5/2$. Here $b$ in the exponent is the bit depth.

In fact the branch accepts free points at unbounded sizes. Use blocks of sizes $s,2s$ and the same formal counts $t=5/2$ and $u=s-t$, with pair entries $`t(t-1)/(s(s-1)),tu/(2s^2),u(u-1)/(2s(2s-1))`$. For large $s$ the first block is rare and the second heavy, and the heavy deletion test passes since the within-heavy pair tends to $1/4$ and the singleton to $1/2$. The one count payment $`T_{\varnothing}=P`$ suffices. At rare fraction $p$ and $`j\lt36`$ heavy hits the normalized polynomial converges uniformly to

```math
        1-j/2+\binom j2/4 -(1-j/2)(5/2)p+(15/8)p^2 .
```

Its minimum on $[0,1]$ is at least $1/6$ for every such $j$, by completing the square for $j=0,1$ and using monotonicity for $`j\ge2`$. The first block count would have variance zero and nonintegral mean under a mask law. This separates payment feasibility from existence of a representation of the observed pairs by masks.

[paid.py](paid.py) checks the exact conditional formulas and the changes of outside pair coefficients, all 1,056 original and smoothed ternary settings at 9, 27 and 81 slots, the legal four-bit names, the 27 coupled cases, cancellations, zero, a negative field difference, both parity laws, fourteen block names and three larger free examples. The tests construct witnesses or exhibit strict readings. They do not generate the full lift. [Payment.lean](Payment.lean) proves the heavy inequality, the deletion step, retained subset payment, trade identity and filler expansion. The general coverage and pricing arguments are manual.
