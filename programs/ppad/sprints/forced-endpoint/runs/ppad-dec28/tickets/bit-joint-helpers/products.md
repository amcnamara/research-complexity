# Joint settings at linear signed mass

**Candidate theorem.** For every fixed number $K$ of possible joint settings of the unrestricted helpers, mass $`O(S)`$ on the switched count chain under exact substitution requires joint affine rank $`\Omega_K(S)`$. Here $S$ counts first-link switches. This includes two Boolean outputs with arbitrary correlation, corresponding to at most four settings.

## Model

Use the [fixed generator](https://github.com/amcnamara/research-complexity/tree/ab31d097a0f201e4a3538f630ba4c8fdc12df86e/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-sparse-cost) and [the preceding conventions](../bit-single-helper/selector.md#quantifiers-and-cost) at `28ddc5061b9775a7f37614708728bebc9f3611ac`. Let

```math
m=\lceil\log_2(8n)\rceil,\qquad M=2^m,\qquad
R=512(2m-1),\qquad S=RM/2.
```

Each of $n$ main links and a terminal link has $R$ rows of two-input, two-output count-preserving switches on words of length $M$. A main link sends $n$ ones and the preceding $2n$ activities to two copies of the new activities. Start with $`n+1`$ extra ones in place of preceding activities. The terminal link sends the last activities to $n$ ones. Pad with zeros throughout. Each wire or activity site is the XOR of two private original bits. Every lifted preimage of a local count or comparison failure gives a forbidden pattern.

Use all original bits $`x\in\mathbb F_2^X`$ with no restriction. Allow one arbitrary deterministic function $z(x)$ with values in a set of $K$ settings, for example any joint values of several Boolean outputs on this same input. A single finite list gives

```math
T_i(x)=C_i(x)H_i(x),\qquad
F_a(x)=\sum_{i:a\in A_i} c_i T_i(x),\qquad
F_{z(x)}(x)=1\quad\text{for every }x.
```

The ordinary cube $`C_i`$ fixes one complete forbidden lifted pattern **in any link**, with arbitrary further original literals. The factor $`H_i`$ is a conjunction of affine helper literals on consistent evaluation. Both polarities are allowed throughout. All their linear parts together span $`U\le\mathbb F_2^X`$ of rank $r$. Ordinary literals are separate from the rank. The allowed settings $`A_i`$ include those specified by fixing any subset of the unrestricted output bits. For the lower bound they may even be arbitrary subsets, and the construction uses just equality tests on the output bits. Only the declared outputs may be read as unrestricted functions. Evaluate definitions consistently, with no proof terms for wrong gate rows. No approximation, free randomness or input-dependent redesign of the list is allowed.

Pay real absolute mass $`A=\sum_i |c_i|`$ once for the common list, even when the same term occurs in many frozen sums. Definitions and occurrences are counted separately. For unrestricted choice of $z$, existence of such a choice is equivalent to

```math
1=1-\prod_{a=1}^K(1-F_a)
=\sum_{\varnothing\ne J\subseteq [K]}(-1)^{|J|+1}\prod_{a\in J}F_a. \qquad (9)
```

At each input one residual must vanish. The proof will use (9) without paying the unrestricted expansion cost $`(1+A)^K-1`$.

## Finite bound

Use $`\epsilon=1/(128K)`$ and $`\delta=2^{-80}/(K^2\lceil\log_2(K+1)\rceil^2)`$ as in [the distance lemma](diameter.md). For an integer $`t\ge8K`$, take $N$ the least power of two at least $`2^{24}t`$ and require $`4096N\le n`$. Define

```math
D_0=\lfloor N/(64\cdot4097)\rfloor,\quad q=\lfloor D_0/8\rfloor,\quad
\eta=2^{-90D_0},\quad h=\log_2 N+14,\quad
W=\lfloor m/h\rfloor M/(16384N).
```

Thus $`q\ge7t`$. We claim

```math
r\le\frac{W}{64}\min\{1,t\delta\}\quad\Longrightarrow\quad
A\ge\frac{W}{1024K}\,2^{t/(2K)}. \qquad (10)
```

We use exactly the following facts from [the earlier folded windows](../bit-even-violations/fold.md) and [activity law](../bit-even-violations/activities.md), at `b769f6445c7f50a804bccb5646451211723359c2`.

* In each of the first $`N+1`$ links there are $W$ disjoint windows of physical sites. Group them, one per link in each group, into $W$ disjoint sets $`P_j`$ of original coordinates, including both bits of every site. Each choice separately carries a normalized signed functional $`\rho_j`$. The fold sends exterior sites to constants or logical activities up to complementation. In a window it can also use wires of the corresponding smaller link. Each physical pair is independently lifted uniformly given its raw value, even for repeated or constant values.
* On the signed support the only possible physical failure is at the switch row just after a chosen window. A compatible complete bad pattern fixes at least one input in that window and a logical comparison mismatch. This follows by inverting the prescribed permutation on the fixed outputs to read the intended inputs. In the discrepancy-two case use either differing input. Consequently, if $`C_i`$ fixes no bits in $`P_j`$, then $`\rho_j(C_i f)=0`$ for **every** function $f$.
* For the original Walsh character $`\chi_w(x)=(-1)^{w\cdot x}`$, a singleton on any physical pair gives moment zero. If $w$ touches at most $q$ sites in each selected window, the absolute moment is at most four. After substitution the underlying logical estimate permits $q$ signs or literals per logical link including tested activity literals on their incoming links, plus arbitrary activity parity. A product fixing a logical comparison mismatch has the stronger bound $`4\eta`$ in this allowance.

## One distance and one representative rule

For each term let $`D_i`$ be the ordinary bits fixed by its cube and $`b_i`$ the number of their sites. Discard contradictions. Set

```math
\mu_\ell=\sum_{i:\ell\in D_i}|c_i|2^{-b_i/(4K)},\qquad
H=\{\ell:\mu_\ell\le128KA/W\}.
```

Since $`|D_i|\le2b_i`$ and $`2b\,2^{-b/(4K)}\le16K`$ for all $`b\ge0`$, the sum of incidences is at most $`16KA`$. Thus at most $`W/8`$ coordinates lie outside $H$.

Apply (1) to $`U_0=U|_H`$ to get the larger space $V$ and its weights $`w_{p\ell}`$. Mark all bits outside $H$ and the supports of all words of $V$ of Hamming weight at most $6t$. By the short-word conclusion of the lemma and the rank hypothesis, the marked set $L$ has

```math
|L|\le W/8+4r\max\{1/\delta,12t\}\le W/8+3tW/4.
```

Call a choice good if $`|P_j\cap L|\le q-t`$. By disjointness at least half are good.

For a mask $w$ let $`\pi(w)`$ be the unique word in $V$ minimizing the weighted Hamming distance to $`w|_H`$. Use one fixed set of weights on **bits**, strictly between one and two, giving distinct sums to distinct subsets. For example, enumerate bits by positive integers $`\ell`$ and take $`1+2^{-\ell}`$. These auxiliary weights are only for the proof. Define

```math
G_j(w)={\bf1}\{\pi(w)|_{P_j\setminus L}=0\},\qquad
B_j(w)={\bf1}\{w\text{ touches at most }q\text{ sites in each chosen window}\},
\qquad
\nu_j(\chi_w)=G_j(w)B_j(w)\rho_j(\chi_w).
```

Extend linearly. We have $`\nu_j(1)=1`$. All distances and cutoffs act on the physical mask before folding.

For each good choice define

```math
\lambda_{ji}=\sum_{\substack{p\in P_j\cap H,\ \ell\in D_i\cap H\\[0pt]p\ne\ell}} w_{p\ell},\qquad
p_{ji}=2^{-b_i/(4K)}
\big({\bf1}\{D_i\cap P_j\ne\varnothing\}+\lambda_{ji}\big),\qquad
A_j=\sum_i |c_i|p_{ji}.
```

Disjointness bounds the first contributions to the sum of $`A_j`$ by $`16KA`$. Interchange the other sums and use the active incidence cap and (1). This gives

```math
\sum_{j\ {\rm good}} A_j\le16KA+(128KA/W)(r/16)\le17KA.
\qquad (11)
```

Fix a good choice with $`A_j\le64KA/W`$.

## Which perturbations can change the test?

Suppose $`w=u+e`$ with $`u\in U`$ and $e$ supported on at most $2d$ ordinary bits. Then $`\pi(w)+u|_H`$ has Hamming weight at most $6d$. Indeed $`u|_H`$ is a candidate at weighted distance at most $4d$ and the ordinary triangle inequality adds at most $2d$.

Consider two such frequencies at the same $u$, differing only on $`D_i`$, with $`D_i\cap P_j=\varnothing`$. We call such a term exterior. If $`G_j`$ differs at the two frequencies, then

```math
\lambda_{ji}\ge\exp(-12\epsilon d). \qquad (12)
```

The two representatives differ in at most $12d$ positions. Their difference in $V$ splits into disjoint minimal supports by successively removing an included minimal support. Each piece must meet $`D_i`$. Otherwise switching that piece at the first representative strictly increases distance by uniqueness. At the second representative it changes distance by the opposite amount, since on that piece the representatives are opposite and the two received masks agree. This contradicts optimality. At least one piece contains a changed bit in $`P_j\setminus L`$. For this piece (1) connects that bit to a **distinct** bit in $`D_i\cap H`$, proving (12).

## Products with overlapping refinements

For any list of $`1\le s\le K`$ term indices $`i_1,\ldots,i_s`$, repetitions allowed, we prove

```math
\left|\nu_j\left(\prod_{a=1}^s T_{i_a}\right)\right|
\le 4\cdot 2^s\,2^{-t/2}\prod_{a=1}^s p_{j i_a}. \qquad (13)
```

Expand all affine literals into character half-sums. Their combined absolute coefficient sum is at most one, and every resulting mask $u$ lies in $U$. It suffices to treat the ordinary cubes times $`\chi_u`$. Let $d$ count the **distinct sites** in the union of the ordinary supports. Even with repetitions we have $`\sum_a b_{i_a}\le Kd`$. All frequencies in this expansion differ from $u$ on at most $2d$ bits.

**Small union, $`d\le t`$.** Every frequency has $`\pi(w)+u|_H`$ supported on marked coordinates by the weight bound above. Thus $`G_j`$ is constant on the translated expansion. When it is one, $u$ touches at most $`q-t`$ sites in all chosen windows together. Then $`B_j`$ is one throughout the expansion as well. Evaluate under $`\rho_j`$. Any exterior factor forces zero. Otherwise independent lifts give a raw literal times a signed half at fully fixed pairs, a constant or sign times a signed half at partially fixed pairs, and zero or a sign or one elsewhere. This preserves each full failure. Contradictions vanish. The ordinary observations add at most $t$ per logical link, including activity literals. Unrestricted exterior signs are covered by the activity estimate. Hence a forced mismatch gives the price $`4\eta`$, which implies (13) since each term touches $`P_j`$, $`\prod_a p_{j i_a}\ge2^{-d/4}`$ and $`\eta\le2^{-t}`$.

**Large union, $`d\gt t`$.** Expand each ordinary cube separately on its fixed coordinates. Index the expansion by independent choices of masks $`e_a`$ on $`D_{i_a}`$. The absolute coefficient weights are uniform and sum to one before collection. Write $`w=u+\sum_a e_a`$. At each occupied site, equality of its two bits in $w$ imposes one independent equation, since it involves a free bit of some mask at that site and the sites use disjoint variables. The absolute weight with only full pairs in $w$ is thus at most $`2^{-d}`$. This counts a repeated physical site only once, even across several copies of one term. The same union size bounds the distance moved, including at every partial sum of the masks.

Let $E$ be the subset of factor positions that are exterior. Inside the expansion replace $`G_j(w)`$ by the mixed difference

```math
\sum_{Q\subseteq E}(-1)^{|Q|}G_j\left(u+\sum_{a\notin Q}e_a\right). \qquad (14)
```

Keep $`B_j(w)\rho_j(\chi_w)`$ unchanged. Each nonempty $Q$ contributes zero after summation. Choose any $`a\in Q`$ and freeze the other masks. The new multiplier omits $`e_a`$ and the hard cutoff $`B_j`$ ignores it because that factor is exterior. Summing over this mask restores the whole cube $`C_{i_a}`$ against a character under $`\rho_j`$, hence gives zero. This uses the ordinary coefficients with their signs before any absolute values.

If (14) is nonzero, for **every** $`a\in E`$ some edge in that direction must change $`G_j`$. Otherwise pairing the subsets differing in $a$ cancels the sum. The two frequencies on that edge differ on a subset of $`D_{i_a}`$ and both are within $2d$ bits of $u$. By (12), $`\lambda_{j i_a}\ge\exp(-12\epsilon d)`$ for every exterior factor. The other factors are already charged one. Thus (14) has magnitude at most

```math
2^s \exp(12\epsilon s d)
\prod_a\big({\bf1}\{D_{i_a}\cap P_j\ne\varnothing\}+\lambda_{j i_a}\big).
```

The hard cutoff keeps all nonzero moments used here bounded by four. Combine the full-pair weight with $`\exp(12\epsilon s d)\le 2^{d/4}`$ to obtain

```math
2^{-3d/4}\le 2^{-t/2}\prod_a 2^{-b_{i_a}/(4K)}.
```

This proves (13).

## Sum over the common list

Apply the one fixed normalized functional to (9). The sum of absolute weighted costs in any setting is at most $`A_j`$, since it uses a subset of the original list. Equation (13) gives

```math
1\le4\,2^{-t/2}\big((1+2A_j)^K-1\big).
```

Consequently $`1+2A_j\ge2^{t/(2K)-2/K}`$. For $`t\ge8K`$ this gives $`A_j\ge 2^{t/(2K)}/16`$. Substituting $`A_j\le64KA/W`$ proves (10).
