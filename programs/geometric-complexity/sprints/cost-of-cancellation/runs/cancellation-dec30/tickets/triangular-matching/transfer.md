# Which part of the matching test transfers?

**Proposed structural lower bound, pending review.** The ingredient from [the stronger matching test](restriction.md) is the small fraction of columns that can see most of their **own tight rows** in a low-rank rectangle. This property has a direct analogue for the correlation polytope. The lifting of a matching algorithm, the quadrangle argument and the existence of a polynomial graph for the target are not premises.

Let $`C_n`$ be the hull of the binary singles and distinct pair products. Suppose its support has an exact homogeneous scalar graph with $`G\le n^a`$ physical comparisons for fixed $a$. For all but an $`\exp(-\Omega_a(n/\log n))`$ fraction of the words there is an open price cell uniquely exposing that word on which **every** compatible resolution gives

```math
\Omega_a(n/\log^2 n)\quad\text{distinct indices with }\lambda_i\lt0\text{ and height }\Omega_a(n/\log n). \qquad (36)
```

Height counts physical maxima from an input or constant including the index itself. The graph and all sharing are fixed before the cell is chosen. The same assertion holds on sufficiently remote interior rays for a biased graph with finite uniform absolute error on all real scores by taking its homogeneous limit. Implications for one moving facet use [the common projection, tie and shift rules](faces.md). There is no requirement on a formal tie mask that gives a point outside the polytope at a boundary price. The open cells in (36) allow persistent ties.

The baseline [one deep negative influence](../uniform-cost/sensitivities.md) at `4448b49025b64b90868e8493df51e546f64e0346` concerns the same graph and mask quantifiers. A [separate path result](../negative-ancestors/result.md) at `6c18518e07d87c2706aa58bc3aeeab0b7771faaa` tracks ancestors on paths to a negative gate. Here the count is of **negative gates themselves at one price**, with no condition on which ancestors they share.

## Column coverage on a free set of bits

Suppose $m\ge n/4$ bits remain free. Let $`b=\lceil C\log(2Gn)\rceil`$ for a sufficiently large absolute $C$. A row consists of a $b$-subset $W$, a nonempty subset $U$ of $W$, and bit labels $z$ on $U$. On a word $x$ let $q$ be its number of mismatches with $z$ on $U$. The slack $`(1-q)^2`$ is an exact support slack. Indeed $`2q-q^2`$ attains one exactly at a single mismatch, and omitting the constant and reducing bit squares leaves a linear price on the correlation coordinates.

For a chosen column $x$ draw a uniform $W$, then include each member of $W$ independently in $U$ with probability $1/3$, conditioned on nonemptiness. For the *tight-row law*, copy $x$ on $U$ and flip one uniform member there. For the *zero-mismatch law*, just copy. If a submatrix on rows $E$ and columns $\mathcal C$ has nonnegative rank at most $2G$, the family $\mathcal A$ of columns in $\mathcal C$ for which $E$ has tight-row probability at least $3/4$ has density at most $`\exp(-\kappa m)`$ for an absolute $`\kappa\gt0`$.

To prove this, suppose the density is larger and sample $x$ uniformly from $\mathcal A$. Expose its bits in an independent uniform order. The expected conditional relative entropy deficits from a fair bit sum to at most $`\kappa m`$ by the chain rule. They are nondecreasing in the position. Indeed for a fixed prospective next label, conditioning on more preceding bits cannot increase its conditional entropy on average, and the previous labels are a uniform subset of the other labels. Thus every position up to $b\le m/2$ costs at most $`2\kappa`$ on average.

Conditional on the size of $U$, reveal the unflipped bits of $U$ first and the designated bit last, all on uniform distinct labels. The remaining choice of $W$ adds no information about $x$. Replacing the designated bit by a fair bit costs at most $`2\kappa`$ in relative entropy. Under that replacement flipping makes no difference. By the binary event inequality used [for matching](simultaneous.md#sampling-a-few-edges-of-a-conditioned-perfect-matching), the two probabilities of $E$ differ by at most $`2\sqrt\kappa`$. Thus the zero-mismatch law puts probability at least $1/2$ on $E$ for small enough $\kappa$.

The restriction $`(W,x_W)`$ has relative entropy at most $`2\kappa b`$ from a uniform $W$ and uniform binary word there. Under that uniform reference, followed by the same sampling of $U$, the event that $`x_W`$ is extendible to $\mathcal A$ and the zero-mismatch row belongs to $E$ has probability at least $`\exp(-4\kappa b-2\log 2)`$ by grouping into two outcomes. Extendibility was certain under the original law. This is the marginal projection step. There is no conditioning on a prescribed exterior word.

Here is an equivalent reference experiment. Draw a uniform flip mask $f$ on $W$ and independently a uniform disjoint pair of subsets $(U,Y)$ of $W$, conditioned on $`U\ne\varnothing`$. Set $`x_W=f\mathbin{\oplus}\mathbf1_Y`$ and use labels $`f|_U`$. The distribution of $U$ is the prescribed one by the three choices per bit. The word is uniform independently of $U$ and the labels agree with it on $U$. Fix some $W,f$ attaining at least the displayed probability. On the selected row and column restrictions the slack is now

```math
(1-|U\cap Y|)^2.
```

Select one extending word per eligible column and keep the same rows. A nonnegative rank-one factor can cover disjoint entries only in a rectangle avoiding one intersection. Each such rectangle covers at most $`2^b`$ disjoint pairs by [Kaibel and Weltge, v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) ([journal](https://doi.org/10.1007/s00454-014-9655-9)). The omitted empty rows leave $`3^b-2^b`$ disjoint pairs. Therefore

```math
(3^b-2^b)\exp(-4\kappa b-2\log 2)\le 2G\,2^b,
```

impossible for small enough $\kappa$ and large enough $C$. This proves the column assertion. This version uses exact zeros.

## Keeping many negative indices at one price

First work on a price section on which $N\ge n/2$ retained bits range freely. Require one winning extension per retained word. The section at the starting face is the space of perturbations on retained singles and products. A set of indices already strict with fixed signs or tied identically on this local section may be ignored. These two cases exhaust the ways such indices are discarded.

Take $`T=\lfloor N/(2b)\rfloor`$ stages. A uniform terminal word can be drawn first. At each stage on the remaining bits draw a fresh tight row for this word. Expose the row, then fix all bits of $W$ to their terminal values by a small single-coordinate linear preference on each. Use perturbations small enough to preserve all strict comparisons and earlier excluded vertices. The row is maximized by the terminal word, and the second perturbation leaves precisely its assigned bits in $W$ and all completions elsewhere. The remaining bits are still uniform given the prefix since the choices used only the bits in the removed blocks. Perturbation scales depend on the graph and exposed rows only. At the end expose the terminal word, and move into an ambient open comparison cell preserving all previously strict signs.

For a proposed set $Z$ of at most $r$ negative indices outside the ignored set, take rows $E$ keeping its currently tied comparisons tied. Take as $\mathcal C$ the remaining words with a common vertex witness satisfying current strict signs and having both endpoint coefficients nonnegative outside $Z$ and the ignored set. Use one witness **per column across all rows**. The gap calculation [(3)](faces.md#resolutions-and-a-signed-identity) applies to the original graph. On the section the support slacks are exactly the row slacks up to the common perturbation scale. At every ignored index or index of $Z$ with negative leg the corresponding row factor vanishes by sign agreement or by a tie. Clipping gives nonnegative rank at most $2G$. This also works when the ignored gates are strict or tied identically only on the section, because final strict signs survive the move to an ambient cell. A final witness need not agree with a preselected sign at a persisting tie.

Conditional on the past, the chance that the terminal completion belongs to $\mathcal C$ and sees at least $3/4$ of its tight rows in $E$ is at most $`\exp(-\kappa n/4)`$ by the column assertion. At all other prefixes, condition on the terminal word from the start. A word not in $\mathcal C$ cannot support the final witness. For a remaining word the conditional chance of a quiet step is at most $3/4$. An unquiet step makes a new member of $Z$ permanently strict. By exactly the discount argument in [the matching chain](simultaneous.md#a-chain-that-records-distinct-comparisons), the probability of a witness with at most $r$ negative indices outside the ignored set is at most

```math
(G+1)^r\left(T\exp(-\kappa n/4)+2^r(7/8)^T\right).
```

Taking $`r=\lfloor c_1T/\log(G+2)\rfloor`$ with small absolute $`c_1\gt0`$ gives $`\exp(-\Omega_a(n/\log n))`$. Thus at most this fraction of retained words can lack a suitable cell.

## Why the ignored levels may include a long prefix

Use [the centered-square restriction](../uniform-cost/cones.md#conditioning-the-square-on-a-surviving-word) from the pin. Here are details of the changed parameters and the lift back to a single mask. Set $`K=16n(G+1)`$, $`\ell=\lceil\log_2(2nK)\rceil`$, $`H=\lfloor n/(2\ell)\rfloor`$. Track the set of original words having no cell as in (36). Initially use the whole polytope. At a step split the retained word into $(x,y)$ with $`|y|=\ell`$ and expose, on the retained section, the nonconstant coefficients of

```math
-\big(s+a\cdot x-\rho_f(y)\big)^2.
```

Here $a$ ranges over $`\{0,\ldots,K\}^{|x|}`$, $s$ over $`0,\ldots,2^{\ell-1}-1`$, and $`\rho_f`$ reads $y$ in binary after chosen bit flips $f$. Each $x$ has one winning $y$ since $`|x|K\le2^{\ell-1}`$. Previous steps also chose unique extensions, so each remaining word has one original vertex.

At step $j$ the gates of height below $j$ are strict or identically tied locally on the current section. Thus each preactivation at height $j$ is affine there. A tie whose slope on the next retained coordinates is zero needs no avoidance. It becomes strict or remains tied identically on the next section. For every other current tie the probability of staying tied under a uniform trial, **conditional on any given word surviving**, is at most $`4/(K+1)`$. Indeed for a fixed word $`(x^*,y^*)`$, each $a,s$ selects exactly one mask $f$ producing survival. Instead fix $f$ and substitute $`s=\rho_f(y^*)-a\cdot x^*`$. The tie test is a polynomial in $a$ of degree at most two. The coefficients of $`a_i^2`$ and $`a_i a_j`$ read the retained singles and pairs of its slope times $`2x_i^*-1`$ and $-2$ respectively. Hence the polynomial is nonzero. The degree-two grid zero bound gives at most $`2(K+1)^{|x|-1}`$ possible vectors $a$ for each fixed mask, ignoring the allowed range of $s$. Summing over $`2^\ell`$ masks gives the displayed estimate as in the pin.

The union over comparisons costs less than $`1/(4n)`$ conditionally. Every word survives with probability $`2^{-\ell}`$ before the avoidance test. By summing survival incidences on the tracked set and using that the number of retained words also shrinks by $`2^\ell`$, some successful common trial keeps at least $`1-1/(4n)`$ times the tracked fraction. If the set is empty the density conclusion is immediate. Take the price step small enough to preserve prior strict signs. After $H$ steps all comparisons through height $H$ can be ignored on the resulting section. At least half of the initial tracked density remains. Applying the preceding estimate to that section proves (36).

This transfer is a hand argument. It does not use either uniform compilation premise. Requiring this many deep contractions alone is insufficient for the sprint's physical lower-bound target. Even a compulsory path to each of them may share almost every earlier index. The matching example tests precisely that loss of information in the proposed charge.

[The finite distribution check](row_laws.py) verifies the disjoint-pair multiplicities and the one-flip law on blocks of one through seven bits. Run `python3 -B row_laws.py` here. It checks only the counting identities.
