# How many inclusion bounds can a useful live set satisfy?

At a [specified anchor](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/sparse.md) $`m/32\le p\le m/16`$, a live set whose small subsets obey sufficiently many product upper bounds almost never leaves a winning completion. The issue persists after matching the exterior density exactly. This distinguishes [HOST's distribution](https://github.com/amcnamara/research-complexity/blob/9867c1095af51e3ad445a978ce9b1495ee728ede/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/cover.md#keeping-two-kinds-of-positions-live) from a possible invocation of the older switching theorem. The argument below concerns replacement distributions. HOST's depth-three theorem is cited as a candidate and receives no review verdict here.

## A necessary condition for any winning completion

Use the [fixed seed and parameters](fibers.md#target-and-two-errors). There are at most $`m^c`$ witnesses, of sizes between $`k/2`$ and $k$. In particular

```math
\lambda=\log_2 m,\qquad
c\lambda=\Theta(k),\qquad
c\lambda\le(1/2-\gamma)k
```

for fixed $`0\lt\gamma\lt1/2`$. Sample a random live set $`\Lambda`$ of size at most $3k$. Conditional on it put exactly $`p-k`$ ones uniformly on the exterior and zeros elsewhere on the exterior. A completion may choose the live bits arbitrarily, even after seeing the entire restriction.

Suppose for one integer $s$ that

```math
\Pr[J\subseteq\Lambda]\le q^s
\qquad\text{for every set }J\text{ of }s\text{ positions}.
```

For $`1\le s\le j\lt k/2`$ and $`\delta_0=(p-k)/(m-3k)`$, the probability of **any true completion** is at most

```math
m^c\left(\frac{\binom{k}{s}}{\binom{j}{s}}q^s
          +\delta_0^{k/2-j}\right).
\qquad (1)
```

For a fixed witness $T$, count the subsets of size $s$ in $`T\cap\Lambda`$. Summing their inclusion probabilities bounds the expected count by $`\binom{k}{s} q^s`$. At overlap at least $j$ the count is at least $`\binom{j}{s}`$. At smaller overlap, more than $`k/2-j`$ specified exterior positions must be one. Their simultaneous inclusion probability is at most the corresponding power of $`\delta_0`$ by sampling without replacement, conditional on the whole mask. Sum over all witnesses. No union over possible live completions is necessary.

Fix $`\varepsilon\gt0`$ and take

```math
s=\lceil(2+\varepsilon)c\rceil,\qquad
j=\lceil k/8\rceil,\qquad q\le m^{-1/2+o(1)}.
```

Then (1) is $`2^{-\Omega(k)}`$. Indeed $`s=o(k)`$, so the binomial ratio is at most $`16^s`$. The logarithm of the first summand including the prefactor is at most $`(-\varepsilon/2+o(1))c\lambda`$. The logarithm of the second is at most $`(1/2-\gamma)k-3(3k/8-1)`$ since $`\delta_0\le1/8`$ eventually. The event considered even allows final weights other than $p$. It is already too rare before imposing pivotality or any rejection requirement.

Two useful variants follow from the same proof.

* If the exterior law only has to give each conjunction of required ones conditional probability at most $`2^{-|T\setminus\Lambda|}+\xi`$ for each fixed $T$, use $`j=\lceil\gamma k/2\rceil`$. The small-overlap contribution is at most $`2^{-\gamma k/2+1}+m^c\xi`$, and the large-overlap contribution remains $`2^{-\Omega(k)}`$. This includes a background that fools uniform CNFs with sufficiently small error, since a conjunction on at most $k$ positions is a CNF with at most $k$ clauses.
* For random mask sizes not bounded by $3k$, the same tail calculation with the entire universe in place of $T$ makes $`|\Lambda|\gt m/4`$ have probability at most $`(8q)^s`$ eventually. On smaller masks $`(p-k)/(m-|\Lambda|)\le1/8`$. One may declare failure if the exterior is too small. This covers independent live coordinates at the stated rates.

More generally, with $`s=o(k)`$, if true completion is to have probability at least $`2^{-o(k)}`$, (1) forces

```math
s\log_2(1/q)\le c\lambda+O(s)+o(k).
\qquad (2)
```

The constant two above is a sufficient obstruction threshold at $`q=m^{-1/2+o(1)}`$. There is no assertion of sharpness up to that threshold.

## Compare the actual restriction

[HOST at 9867c1095](https://github.com/amcnamara/research-complexity/blob/9867c1095af51e3ad445a978ce9b1495ee728ede/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/cover.md) samples the image $S$ of an unconditioned random polynomial of degree below $c$ and, independently, a uniform set $R$ of size $2k$. It leaves $`\Lambda=S\cup R`$ live. The claimed parameter is $`q=3k/m`$ **through order $c$**. A valid $S$ supplies a complete witness among the live bits. The exterior count is $`p-k`$, so it can be supplemented to weight $p$ while including $S$. HOST additionally selects a pivotal completion and one-swap losers inside this same restriction. They satisfy the [two promises](fibers.md#target-and-two-errors) even if the allowed shortage on the false side is reduced to one.

One can see the higher-order failure on this particular mask directly. Take $s$ positions of the image of the identity polynomial. Their simultaneous inclusion probability is at least $`m^{-c}`$ from just this one polynomial. At $`s=\lceil(2+\varepsilon)c\rceil`$ the proposed bound $`(3k/m)^s`$ is smaller for all sufficiently large lengths. Inequality (1) additionally excludes repairing that mismatch by replacing the mask with **any** other law having the stronger inclusion bounds and the same exterior sampling.

### The primary switching theorem

[Lyu, CCC 2022, Lemma 11](https://drops.dagstuhl.de/storage/00lipics/lipics-vol234-ccc2022/LIPIcs.CCC.2022.34/LIPIcs.CCC.2022.34.pdf#page=13), also [arXiv v1, Lemma 5](https://arxiv.org/pdf/2301.10102v1#page=13), applied to the complement of a signed CNF with $M$ clauses of width at most $W$, uses two inputs.

1. Live inclusions are bounded by $`q^{|J|}`$ up to size $`t+W`$ for a depth test at $t$.
2. Conditional on the mask the background fools CNFs of size at most $M$ against uniform bits with error $`\xi`$.

Its depth failure estimate is $`(10Wq)^t+(4M)^{t+W}\xi`$. On the anchor law even a unit clause outside the mask distinguishes the conditional background from fair bits by $`1/2-(p-k)/(m-|\Lambda|)`$, bounded below by a constant. Conditioning fair bits on that exterior count costs $`2^{\Omega(m)}`$ by a binomial tail, far above the price at issue. This first mismatch persists even if the tested width is small.

There is a separate mismatch in the live-set assumption at the full claimed exponent. Write $`\nu=\log_2\lambda`$ and $`H=c\nu`$. For $`W=\Theta(H)`$, even $`10Wq\lt1`$ forces $`q\le m^{-1/2+o(1)}`$. Now $`(t+W)/c\to\infty`$, so the inclusion bounds would already imply (1) at $`s=\lceil3c\rceil`$ with exponentially small probability of a true completion. This is incompatible with the high-probability planted test, even granting a version with the right exterior bias. At constant density the truncation width for a fixed polynomial price can be $`W=O_A(L)`$. Then $`W=o(c)`$ and one could take $`t=\lfloor c/2\rfloor`$ without this second conflict. That distinction matters for attributing the gain.

### The two sign prices

In [HOST's switching estimate (2)–(4)](https://github.com/amcnamara/research-complexity/blob/9867c1095af51e3ad445a978ce9b1495ee728ede/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/switching.md#finite-estimate) the background for each possible size $d$ first has independent bias $`\rho=(p-k)/(m-d)`$. Choosing the bias to put the required count at a mode, conditioning on that count and summing over sizes costs at most $`(m+1)^2`$. The two truncation widths for positive and negative literals have orders $`H/\rho`$ and $`H/(1-\rho)`$. In that order the two query costs involve division by $`1-\rho`$ and $`\rho`$. Thus the factor per query in the reported estimate is

```math
O\!\left(\frac{qH}{\rho(1-\rho)}\right)
=O(\nu/\lambda)
\qquad (m/32\le p\le m/16).
```

The number of requested inclusions can stop at $`t+s_0-1\le c`$, with $`s_0=\lceil c/\sqrt{\lambda}\rceil`$ bounding the live positions of the last clause and $`t=c-s_0`$. This separates the final number of new queries from the full clause width. The resulting [reported log price](https://github.com/amcnamara/research-complexity/blob/9867c1095af51e3ad445a978ce9b1495ee728ede/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/cover.md#no-paid-cnf-can-retain-that-depth) is $`(1-\varepsilon)c\nu`$ for fixed $`0\lt\varepsilon\lt1`$, of order $`L\sqrt\ell\log\ell=\omega(L)`$. At smaller densities the expression with the two denominators must be kept. In particular the [polynomial-price comparison](https://github.com/amcnamara/research-complexity/blob/9867c1095af51e3ad445a978ce9b1495ee728ede/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/cover.md#decreasing-densities) uses $`H=\Theta_A(L)`$ and requires $`(p/m)k/L\to\infty`$ in that extension. The constant-density estimate alone supplies no conclusion there.

## Status and replay

The [fixed embedding obstruction](fibers.md) charges a preselected winner when all its witness positions are exposed. HOST leaves the *entire planted image free* and only then chooses the tested word. The independent certificate exposure calculation does not apply. The high-order obstruction here instead explains which strengthening of the mask would destroy the existence of that word.

[Moments.lean](Moments.lean) proves the finite weighted subset count and tail bound. The two declarations passed at trust zero with at most `propext`, `Classical.choice` and `Quot.sound`. The exterior calculation, union bounds and price comparisons are by hand. [moments.py](moments.py) checks 8,448 overlap inequalities, including dependent masks. For the toy parameters $`m=257,k=8,c=2`$ it enumerates all affine polynomials including constants. The maximum one-point and two-point counts are 2,049 and 56 out of 66,049. Six polynomials hit all of the first six positions, already more than $`(24/257)^6`$ as a fraction, even before adding the reservoir. Run here with [the pinned setup](fibers.md#reproduction).

```sh
python3 -B moments.py
ticket="$PWD"
root=$(git rev-parse --show-toplevel)
(cd "$root/../math" && lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Moments.lean")
```
