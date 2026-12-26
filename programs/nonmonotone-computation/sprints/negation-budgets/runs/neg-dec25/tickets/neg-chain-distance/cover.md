# Even a fractional cover by cheap restrictions can cost exponentially more

The [first counterexample](switch.md) becomes cheap for the proposed price after splitting one bit. Consider allowing any collection of subcubes on which to pay the [optimized price](price.md), with separate choices of the direction, the height and the representative on each cube. The next example survives **all such covers**, including overlapping fractional covers.

The [earlier pair example](https://github.com/amcnamara/research-complexity/blob/749202db790f1740daa549284699c6136f56f90b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-073558-face-price.md) already gives the mixed CNF and DNF identity and a fractional cover lower bound of $`2^{n/4}`$. I arrived at the identity separately and count it once. Here the count for restricted thresholds raises the exponent to $`n/2-o(n)`$ and matches the unsplit price up to a polynomial factor. The [ordered sweep](sweep.md) also allows arbitrary interleaving of the two kinds of test.

## A direct rule for mixed masks

Take any positive CNF $C$ with $p$ clauses and positive DNF $J$ with $q$ terms. They may share inputs. Use $`G=C\land J`$ as the guard, with the [same one-NOT model](switch.md#model). For a clause $i$ let $`x^{-i}`$ set its positions to zero. For a term $j$ let $`x^{+j}`$ set its positions to one. Then

```math
F(x)=
\left(B(x)\land\bigwedge_{j=1}^q A(x^{+j})\right)
\ \lor\ \bigvee_{i=1}^p B(x^{-i}). \qquad (2)
```

Each deletion is low, so acceptance there suffices. If $`C(x)=0`$, some deletion is the identity, and the first arm is bounded by $`B(x)=F(x)`$. If $`C(x)=1`$, all insertions are high. A true $x$ passes their $A$ tests by monotonicity and passes $B$. A false $x$ either fails $B$ when $`J(x)=0`$, or fails an unchanged $A$ test when $`J(x)=1`$. This proves (2) everywhere.

The cost is at most $`(p+q+1)(s-1)+p+q=(p+q+1)s-1`$. Each modified input uses just fixed wires. In particular this proof does not split on every assignment to the inputs of $C$. It combines conditions on the same actual word and works even if no selector input is available. The case of $`C\lor J`$ follows by duality.

## The example

Use two disjoint banks of $N$ bits each, with the same list of odd block lengths $`k_i=2b_i+1`$, $`b_i\ge1`$, as in the [first example](switch.md#guard). Here $`n=2N`$. Take $C$ to require **all** left blocks to pass their majorities, and $J$ to require **some** right block to pass. Use the previous notation $`a,d,M,S,K`$. We may take the block sizes from the [all-length choice](switch.md#lengths-and-exponents) with data length $N$. Thus the present family has every sufficiently large even length, no repeated or ignored bits and $`K\le\log_2 N+2`$.

The CNF for each left block lists the clauses on its $`(b_i+1)`$-subsets. The DNF on the right lists the corresponding terms. Thus $`p=q=S`$, giving positive size at most $`(2S+1)s-1=O(n^2s)`$. A direct binary DAG for $G$ has size at most $`2\sum_i k_i(k_i+1)+2r-1`$. Every bit is essential.

For $`r\ge 8K+2`$ the unsplit price is again exactly $`1+M+S`$. There are $MS$ minimal ones, by taking a minimal one on each bank, and $`S+M`$ maximal zeros, by failing just one bank maximally with the other completely full. The latter count is smaller. For positive height, fix the right bank full to get $C$, and fix the left bank full in the original guard to get $J$, whose dual is $C$. A restriction cannot raise either boundary count. Each restricted minimal one extends down to a global minimal one that must agree on all free bits. The dual argument handles maximal zeros. Directed heights also cannot increase, since a restricted chain lifts.

Thus at any original height $`1\le t\le d-\max_i b_i`$ the [level count (1)](price.md#a-level-counting-lemma) on these two restrictions gives both boundary counts at least $`M/\binom{a+t}{t}`$. It only needs an upper bound on restricted height. Now $`\binom{2N}{t}/\binom{a+t}{t}\ge 2`$, and $`2M\gt M+S+1`$. At larger heights the [same paired block count](price.md#when-the-height-factor-alone-suffices) uses only one bank. This proves the assertion.

## A sensitive switch on the middle layer

Let $`\mathcal O`$ consist of the $`M^2`$ words in which each left block has exactly $`b_i+1`$ ones and each right block exactly $`b_i`$ ones. All have weight $N$ and $`G=0`$. Every bit occurs in some such word.

For a nonvacuous one-NOT example take two distinguished bits $`u,v`$ of the first left block, put $`z=\neg G`$ and $`E_j=[|x|\ge j]`$. Use

```math
F=E_{N+1}\lor(z\land(E_N\land u))\lor(z\land(E_N\land v)).
```

This costs the displayed guard bound plus at most $`n(n+1)+7`$ gates including the NOT. The output is increasing because only the middle layer is undecided by weight. In $`\mathcal O`$ either one of $`u,v`$ can hold alone, so either consumer can be solely responsible for acceptance. From each such example move a one from one right block to an empty position in a different right block. The guard turns on while weight and both distinguished bits stay fixed, giving rejection. This proves that either constant substitution at either consumer can change the result. Every data bit can occur in an accepting word in $`\mathcal O`$ with $u$ or $v$ present. Deleting that bit loses acceptance. The next lower bound uses only $`\mathcal O`$ as a set of words **to be covered**. The prices paid on each covering cube use all its words.

## Price on an arbitrary subcube

A subcube $Q$ fixes any subset of coordinates to constants. In $`P(G|_Q)`$ use the number of **free bits** in the binomial sum, and allow every increasing representative on that smaller cube. This is at least as permissive as charging the original $n$.

It suffices to consider cubes meeting $`\mathcal O`$. Let $L$ and $R$ be the numbers of still possible left and right bank choices in $`\mathcal O`$, so that $`|\mathcal O\cap Q|=LR`$ and $`1\le L,R\le M`$. We show

```math
P(G|_Q)\ \ge\ 2^{-K}\min(L,R)
               \ \ge\ \frac{|\mathcal O\cap Q|}{2^K M}. \qquad (3)
```

If either count is one, the unit price suffices. Otherwise, both restricted banks can pass. This is immediate on the left. On the right at least one block admits two assignments of its free positions at the required just-failing weight. Switching on one more free bit there makes it pass. Fix the right bank at a passing word to isolate the left guard, and similarly isolate the right guard by fixing the left bank. The dual of the restricted right guard is a conjunction of thresholds with exactly $R$ minimal ones, since complementing the right choices turns just-failing words into just-passing words.

Consider either isolated conjunction of thresholds. Call its number of minimal ones $V$, equal to $L$ or $R$. In block $i$ write $`f_i`$ for its remaining free size, $`q_i`$ for its residual quota and $`e_i=f_i-q_i`$. The existence of words in $`\mathcal O\cap Q`$ ensures $`0\le q_i\le f_i`$, including after dualizing the right. Put $`a'=\sum_i q_i`$, $`d'=\sum_i e_i`$, $`f=a'+d'`$, $`e_*=\max_i e_i`$. We have

```math
V=\prod_i\binom{f_i}{q_i}=\prod_i\binom{f_i}{e_i}.
```

For any representative on $Q$, write $t$ for its disagreement height there. The induced representative on the isolated conjunction has height at most $t$. On the right also dualize the representative.

* If $`t\le d'-e_*`$, every maximal zero of the conjunction has weight at least $`f-e_*-1\ge a'+t-1`$. Indeed just one positive quota is missed by one, with all other free positions set. The [level count](price.md#a-level-counting-lemma) gives at least $`V/\binom{a'+t}{t}`$ minimal ones in the isolated representative. Its denominator is covered by the binomial sum for the free bits of $Q$. This bounds the original minimal-one count times that sum from below by $L$ on the left, or the maximal-zero count times that sum by $R$ on the right.
* If $`t\gt d'-e_*`$, omit a block with $`e_i=e_*`$ and choose exactly $`e_j`$ positions in each other block. This gives at least $`V/2^K`$ subsets of size $`d'-e_*`$, since only one factor, at most $`2^K`$, was lost. Thus even the sum alone pays $`V/2^K`$.

Applying the two cases separately on the two banks proves (3), including the possibility of different cases. The additive one in the boundary factor covers constant representatives.

## Fractional covers and adaptive splits

Allow any nonnegative weights $`\lambda_Q`$ on subcubes with $`\sum_{Q\ni x}\lambda_Q\ge1`$ for each $`x\in\mathcal O`$. By (3),

```math
\sum_Q \lambda_Q P(G|_Q)
\ \ge\ \frac{\sum_{x\in\mathcal O}\sum_{Q\ni x}\lambda_Q}{2^K M}
\ \ge\ \frac{M}{2^K}
\ =\ 2^{n/2-o(n)} .
```

The unsplit cube gives an upper bound $`1+M+S`$. The two agree up to a polynomial factor. This rules out repairing necessity by a polynomial number of cheap restrictions, even with adaptive coordinate splits whose leaves are the priced cubes. A total charge at most polynomial would contradict the bound even with all splitting and recombination free. This is a statement about the sum of prices. It gives no lower bound on the number of gates shared across states in a different computation. Formula (2) explicitly beats that sum.
