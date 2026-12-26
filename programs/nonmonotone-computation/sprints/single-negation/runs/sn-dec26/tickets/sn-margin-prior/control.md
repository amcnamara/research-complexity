# Dropping the source charge from the positive tests

The distinction between supplying a vote list and redesigning it survives a stronger control. Here both the list and the deterministic circuit can be **chosen from scratch**. The control changes one premise of [RANDOM's equation (9)](https://github.com/amcnamara/research-complexity/blob/1d70a8b0726d656fdde2cd303d8e933ce5cfbc5b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-slack/penalty.md#two-prices). It also shows exactly why the counterexample does not carry back to the assigned question.

For an increasing bit $h$ write $`M=S_0(h)`$ and $`s=S_1(h)`$. Use all positive tests $P$ on the original bits, with nonnegative weights. On each winning-losing pair let $A$ count weight accepting just the winner and $B$ weight accepting just the loser. Keep $`A-\rho B\ge1`$ on **every** pair. Denote the minimum total price by $`\widetilde D_\rho`$ at unit prices $`1+S_0(P)`$, and by $`D_\rho`$ at the original prices $`s+1+S_0(P)`$.

## Result

For arbitrarily large $`\ell`$, put $`N=2^\ell`$, $`V=N^2`$ and $`m=4\ell`$. There is a total increasing bit on $m$ raw bits with $`s,M=\Theta(V/\ell)`$. On this **same bit**, for $`0\le\eta\le1`$,

```math
\begin{aligned}
D_{1+\eta}&=\Theta(M),\\[0pt]
\Omega(\sqrt M+\eta M)\ \le\ \widetilde D_{1+\eta}
&\le O\big(m(\sqrt M+\eta M)\big),\\[0pt]
\widetilde D_{1+\eta}&=\Theta(\eta M)
\quad\text{if }N^{-1/2}\le\eta\le1 .
\end{aligned}\qquad (7)
```

In particular no polynomial in $m$ can compare the two *uncharged* minima at penalties one and two. By contrast, the actual one-NOT triple needs mean cost $`\Omega(M)`$ even at success $`2/3`$. The law comparison obtained by discarding the charge in the **positive test problem** loses the cost of producing that triple.

There is a support statement too. For each power of two $`1\le t\le N`$, put $`\delta_t=1/(128\sqrt t)`$. On the single bit the minimum positive mean cost at pointwise success $`1/2+\delta_t`$ is $`\Theta(M/t)`$. This is achievable at that same maximum price with a uniform law on $`O(t)`$ labelled draws. Any law within a fixed factor of the optimum needs $`\Omega(t)`$ distinct tables and, for growing $t$, entropy $`\Omega(\log t)`$. These lower bounds allow arbitrary changes to the probabilities and to every gate. All logarithms in these price statements have base two.

## Give every table a total increasing extension

An address has $`2\ell`$ logical bits. For each bit supply two raw wires labelled zero and one. A valid word has exactly one high wire in every pair. Give valid words arbitrary signs $`F\in\{-1,1\}^V`$, accepting the positive ones. Accept any word with a double high. Of the remaining words reject those with any double low. This is increasing since a strict extension of a valid word has a double high. Restore these rules after **each** computation on valid words by OR with the double-high predicate and AND of the table output with completeness, in the order

```math
\left(\bigvee_i x_i^0 x_i^1\right)
\lor
\left(\left(\bigwedge_i (x_i^0\lor x_i^1)\right)\land \text{table output}\right).
```

Both masks together with the last two gates cost $`O(m)`$ positive binary gates. The two wires per bit and all inconsistent words are part of the problem. No consistency oracle or free negative literal on a raw wire is available.

A lookup on $k$ logical bits can give flags for **both** labels on valid words using $`O(2^k/(k+1))`$ positive gates. For $`k\ge2`$ split off $b$ suffix bits with $`k/4\lt2^b\le k/2`$. Generate the prefix and suffix minterms by shared binary branching, then the OR of every subset of suffix minterms by adding one term at a time. This costs $`O(2^{k-b}+2^b+2^{2^b})`$. For each prefix take its conjunction with the selected OR for either label, then OR over prefixes for each label. Small lookups use wires or constants. This is the usual [Lupanov construction, Rossman Theorem 13](https://www.math.utoronto.ca/rossman/2429-L1.pdf#page=7) with both signs supplied on valid words. In particular $`M=O(V/\ell)`$ for every extension above.

## One balanced table against all ordinary circuits

Choose independent fair signs conditioned on balance. There exists a choice such that for every ordinary circuit $C$ of size $c$ on the raw bits, writing $S$ for the set of accepted addresses on valid words and $`k=\min(|S|,V-|S|)`$,

```math
\left|\sum_{a\in S}F(a)\right|\le K_0\sqrt{k(c+1)\ell}. \qquad (8)
```

Indeed the smaller of $S$ and its complement gives the same absolute sum by balance. For a fixed nonempty smaller set, before conditioning, the chance of exceeding the bound is at most $`2\exp(-K_0^2(c+1)\ell/2)`$ by [Hoeffding](https://doi.org/10.1080/01621459.1963.10500830). Conditioning costs at most $`V+1`$ since the central binomial mass is largest. For $`c\le V`$ there are at most $`(m+c+2)(3(m+c+2)^2)^c`$ ordered DAG descriptions with an output wire, including constants. The union bound summed over $c$ is below one for a large absolute $`K_0`$. Empty sets and $`c\gt V`$ are immediate. This refines the [Shannon count, Rossman Theorem 14](https://www.math.utoronto.ca/rossman/2429-L1.pdf#page=8) by keeping the smaller set size.

Fix this $F$ and use independent uniform valid winners and valid losers. In [the notation of (2)](pair.md#the-positive-comparison), $`g=q-r=(2/V)\sum_{a\in S}F(a)`$, $`d=2k/V`$, hence

```math
(g_+)^2\le b\le 2K_0^2(c+1)\ell/V .
```

Success $`3/4`$ on uniform valid inputs forces $`g\ge1/2`$. Thus even this average guarantee in the ordinary model costs $`\Omega(V/\ell)`$. This proves the stated orders of $s$ and $M$ and gives a lower bound $`c_0M`$ on the average-case price for an absolute $`c_0\gt0`$. Any eligible triple law restricted to two zero blocks has average success at least $`2/3`$. A constant number of independent samples and ordinary majority make the expected average error below $`1/16`$. By Markov there is a fixed majority with error at most $`1/4`$ and cost $`O(u+1)`$. This proves the triple claim. For the charged price, total weight is at least one and the exact test is feasible, giving $`s+1\le D_\rho\le M+s+1`$.

For each individual test the product pair above bounds the expected net penalized vote by $`g_+\le O(\sqrt{(c+1)/M})`$, hence by $`O((c+1)/\sqrt M)`$. For positive $\eta$ [equation (2a)](pair.md#removing-the-dependence-between-the-two-inputs) also bounds it by $`O((c+1)/(\eta M))`$. Sum with the proposed weights. The expected vote must be at least one, proving both lower bounds for the uncharged minimum in (7). Finally any single-bit law at the stated excess has $`2\delta_t\le\mathbb E g\le\sqrt{\mathbb E b}`$ and therefore mean cost $`\Omega(M/t)`$, even with ordinary gates.

## An upper bound directly from prior work

[Kumar v2, Theorem 4, p. 4](https://arxiv.org/pdf/2510.25165v2#page=4) gives, for any table on $n$ bits, **any** input distribution and $`27/2^{n/2}\lt\gamma\lt1/2`$, an ordinary circuit of size

```math
O\left(\frac{\gamma^2 2^n}{\log(\gamma^2 2^n)}+n\right)
```

with average success at least $`1/2+\gamma`$. Take $`n=2\ell`$. Finite minimax on input versus circuit makes success pointwise under one input-independent law at this same cap. Compute a gate and its complement together on valid words by De Morgan, swapping flags for NOT. This costs a constant factor per arbitrary fan-in two gate. Add the two masks above. Thus the earlier theorem already gives the required positive **cost** upper bound at $`\gamma=\delta_t`$ for all $`t\le N`$ and sufficiently large $\ell$. This deduction gives no comparable support estimate.

On any pair the law has expected difference at least $`2\gamma`$ and reverse probability at most one. If $`\eta\le\gamma`$, multiply probabilities by $`1/\gamma`$ for feasible weights. For $`0\le\eta\le1/4`$ take $`\gamma=\max(\eta,M^{-1/2})`$, admissible for large $\ell$ since $`V/M=\Theta(\ell)`$. The price is $`O(\gamma V+m/\gamma)=O(m(\eta M+\sqrt M))`$. For $`\eta\ge N^{-1/2}`$ the logarithm in the denominator is at least $\ell$, giving $`O(\eta M)`$ in the same range. Use the exact circuit at larger penalties. This proves (7). It remains to achieve the same order of cost using only $`O(t)`$ draws at $`\delta_t`$.

## Achieving the price with linearly many draws

The classical [one-bit random access construction, Ambainis et al., Theorem 2 and (25)](https://arxiv.org/pdf/0810.2937v3#page=8) suggests matching a row sign with a sign for the whole column. We need only order $`1/\sqrt t`$ bias, with a common list of order $t$ for *all* columns.

**Sign matrix claim.** There is a $`t\times J`$ sign matrix $U$, $`J=C_*t`$ for an absolute power of two $`C_*`$, such that every $`f\in\{-1,1\}^t`$ has a sign vector $`v(f)\in\{-1,1\}^J`$ satisfying

```math
f_i(Uv(f))_i\ge J/(64\sqrt t)\quad\text{for all }i. \qquad (9)
```

To see this choose independent fair entries. For any fixed unit vector $x$, the inner product $X$ with one column satisfies $`\mathbb E X^2=1`$ and $`\mathbb E X^4\le3`$ by expansion. Thus $`\Pr(|X|\ge1/2)\ge3/16`$ by Cauchy–Schwarz on the part contributing at least $`3/4`$ to the second moment. With probability at least $`1-\exp(-J/128)`$ at least one eighth of the columns meet this threshold, by Hoeffding. Also $`\mathbb E e^{|X|}\le 2e^{1/2}`$ by $`\cosh u\le e^{u^2/2}`$, so the probability of mean absolute value above four is at most $`e^{-2J}`$. A maximal $`1/256`$-separated subset of the unit sphere has at most $`513^t`$ elements by packing balls of radius $`1/512`$. For large enough $`C_*`$ we get

```math
1/16\le \|U^\top x\|_1/J\le4
```

throughout this net. The supremum of this seminorm on the sphere is at most four plus itself divided by 256, hence at most five. Its infimum is at least $`1/16-5/256\gt1/32`$. By separation of convex sets, the image of the cube $`[-1,1]^J`$ under $U$ contains the Euclidean ball of radius $`J/32`$, since its support function is $`\|U^\top x\|_1`$.

Choose a vertex of the fiber $`Uz=Jf/(32\sqrt t)`$ in this cube. At most $t$ coordinates can be strictly between the endpoints, by linear dependence of any larger set of columns. Round $`(z+1)/2`$ to zeros and ones on those coordinates with error at most $`B_0\sqrt t`$ in each row sum. Here is the argument to make the discrepancy input precise. For every subset of the fractional columns, pad with zero columns to width $t$ and duplicate the rows to height $`2t`$. [Spencer's theorem](https://doi.org/10.1090/S0002-9947-1985-0784009-0) in [matrix form, Nikolov Theorem 1](https://www.cs.toronto.edu/~anikolov/Prague18/Lectures/lect2.pdf#page=1) signs it with maximum absolute row sum at most $`B_0\sqrt t`$. For a dyadic vector with denominator $`2^j`$ use these signs to move all odd numerators by one unit up or down, then halve the denominator. The row costs sum to at most $`\sum_{j\ge1}2^{-j}B_0\sqrt t`$. Pass to arbitrary reals by a convergent approximation and a constant subsequence of the finitely many rounded answers. This is [linear discrepancy rounding](https://www3.math.tu-berlin.de/combi/MDS/summerschool12-material/disc-ismp-final.pdf#page=2). Returning to signs costs at most $`2B_0\sqrt t`$, so $`C_*\ge128B_0`$ suffices along with the earlier net condition. This proves (9).

**Gate count.** Write the table as $t$ rows by $`V/t`$ columns. Uniformly choose $`j\in[J]`$ independently of the input. Look up $`U_{ij}`$ from the row address $i$, and $`v(f)_j`$ from the column address, where $f$ denotes that entire column. These are fixed truth tables for the chosen draw, synthesized by the two-flag construction. Accept equality with two ANDs and one OR and restore the masks. Equation (9) gives success at least $`1/2+\delta_t`$ at every valid address. Invalid words are always correct. Each draw costs

```math
O\left(m+\frac{t}{\log(2t)}
          +\frac{V/t}{\log(2V/t)}\right)=O(M/t)
```

since $`t\le N`$ and $`V/t\ge N`$. The list uses $`\log J`$ fair bits to select a draw, free in the law model. No matrix entry or column label is a new input.

## Necessary support even after changing the law

Suppose a single-bit law has mean at most $`B_1M/t`$ for a fixed constant $`B_1`$ and meets the same guarantee. Merge equal tables and keep their cheapest circuits. Choose a small constant $a$ with $`8aB_1\lt c_0/2`$. For sufficiently large $t$, take $`J=\lceil at\rceil\le2at`$. Suppose some $`\lfloor\theta t\rfloor`$ or fewer tables leave mass at most $\theta$ outside them. The [residual count](rounding.md#dependence-on-support-and-tails) satisfies

```math
R_J\le\theta t+J\theta\le\theta(1+2a)t.
```

Choose a fixed $`0\lt\theta\lt1`$ so small that $`2\theta(1+2a)\le a^2/128^2`$. Then $`2R_J\le(J\delta_t)^2`$. Sample only the residual positions. Here we need **average** error on valid words, so there is no union bound over words. At each address failure of strict majority has probability at most $`e^{-4}`$ by the same concentration estimate, or zero when the residual vanishes. Markov applied to average error and to cost gives a fixed list with average success at least $`3/4`$ and total cost after sorting at most

```math
4JB_1 M/t+O(J\log^2(2J))\lt c_0M .
```

The sorting term is $`o(M)`$ uniformly for $`t\le N`$. This contradicts (8). Therefore outside the heaviest $`\lfloor\theta t\rfloor`$ tables there is mass greater than $\theta$, each such atom having mass at most $`1/\lfloor\theta t\rfloor`$. This proves both support and entropy lower bounds. Bounded $t$ needs only the trivial support lower bound of one.

Entropy alone loses this force without the matched price condition. At $`t=N`$ use the list with probability $`1/\ell^2`$ and otherwise choose a fair constant. The entropy is at most $`1+o(1)`$ bits, the mean is $`O(M/(N\ell^2))`$ and the excess is $`\delta_N/\ell^2`$. The ratio of excess times $M$ to mean plus one still grows exponentially in $m$. This is close to minimal entropy for positive circuits. In any positive law of pointwise success above one half and mean cost $`o(M)`$, an atom of mass at least one half would have to be exact, an impossibility for large $m$. Entropy is then at least one bit. The diluted example only asserts a cheap law at a smaller margin.

## Finite checks

[control.py](control.py) uses four logical bits. It tests 65,536 raw evaluations of positive lookups with masks and 262,144 cube edges. Using every four-row sign vector as a column of $U$ and majority with ties positive for its other flag gives success $`11/16`$. Across all 65,536 four-by-four sign tables it checks 3,932,160 ordered valid winning-losing pairs at extra penalty $`3/16`$. Of them 3,538,944 admit reversals. This small choice of $U$ has exponential support as a general recipe. The asymptotic support proof uses (9). The checks neither estimate optimal circuit size nor establish the discrepancy theorem.
