# How many distinct encodings must the accepting lists have?

**Opening candidate · hand proof · independent review and priority open.** This is a restriction on a reduction. The conclusion charges information in its image, even if the encoding is computationally expensive.

## Statement

Take $w\ge16$, $m=2^w$, $N=2wm$ and an integer $1\le r\le w/2$. Let $D$ be the set of lists of $m$ distinct words of $2w$ bits. Let $F$ map $N$ bits to any finite number of bits, each an arbitrary function of at most $r$ affine parity tests on the input, chosen separately for that output. If membership in $D$ is determined by $F$, then $`\log_2 |F(D)|\ge (N-2w)/(4r2^r)`$. This is a deterministic exact statement. No bound on the complexity of the final membership test is assumed.

## Proof

Work over the two-element field. Translations preserving $D$ are exactly the vectors adding the same word to every list position. Indeed, if the translations at two positions differ, place two distinct words there whose difference is that nonzero difference. Fill the remaining positions with other distinct words. Translation creates a collision. The stabilizer therefore has dimension $2w$.

Begin with an empty span of linear forms. If an output bit can change under translation by a vector annihilated by every form in the span, select this bit and adjoin all linear parts of its at most $r$ tests. Each selection increases the dimension. At termination the common kernel preserves every output, hence $D$. This selects at least $(N-2w)/r$ bits.

Here is a density estimate valid even for parities touching every word. In any nonempty affine subspace of codimension at most $r$, choose pivot coordinates and sample the remaining bits independently and fairly. At most $r$ words contain pivots. The probability that all untouched words are distinct is at least
```math
\prod_{j=0}^{m-1}(1-j/m^2)\ge e^{-1/2}.
```
Indeed, $\ln(1-t)\ge-t/(1-t)$ and the sum of $j/(m^2-j)$ is at most $`\sum_{j\lt m}j/(m^2-m)=1/2`$. For each pair involving a pivot word, equality has conditional probability at most $2^{r-2w}$ by conditioning the uniform cube on the affine subspace. A union bound over at most $rm$ pairs leaves density at least $e^{-1/2}-r2^{r-w}$ for $D$. The loss is at most $1/32$ throughout the stated range.

For one selected bit take a witnessed change from $x$ to $x+h$ under a translation annihilating all earlier forms. Fix its own test values at $x$ to define an affine cell $B$ of codimension at most $r$. On $B$ and $B+h$ the bit takes opposite constant values. These cells are disjoint. All earlier bits are unchanged under this translation. By the density estimate in each cell,
```math
|\{u\in B:u,u+h\in D\}|/|B|
\ge 2(e^{-1/2}-1/32)-1>1/8 .
```

Sample uniformly on $D$. Within each fiber of the preceding selected bits these disjoint pairs give equal numbers of forced zeros and ones. Binary entropy in bits is at least twice the smaller probability, by concavity on each half of the unit interval. Thus the conditional entropy of this bit given its predecessors is at least $`2|B|/(8|D|)\ge1/(4\cdot2^r)`$. Apply the chain rule and bound output entropy by log image size. This proves the displayed claim.

## Consequence and boundary

An $M$-entry truth table for a function of $t=\log_2 M$ inputs has at most $2^{O((t^k+1)\log(t+2))}$ possible yes tables at circuit threshold $t^k$, for fixed $k$, by counting gate descriptions. If $M$ is polynomial in $N$, this contradicts the bound for large $w$ even at $r=\lfloor w/2\rfloor$. The reduction here is one fixed-length many-one map taking yes to yes. A constant map on yes inputs that first evaluates the decision itself can evade the observation model. No circuit lower bound on that evaluation follows.

Compare the [literature](LITERATURE.md) on uniform local reductions and completion-only maps. Our locality is the number of parity observations per output. The locality barrier for oracle gates in magnification has a different quantifier. [Finite checks](control.py) exercise the density estimate and a small example outside the theorem range.
