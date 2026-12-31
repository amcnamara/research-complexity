# Open patches with a defect of the prescribed order

For the [published precision graph](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-centers/precision.md), the normalized support defect is between $`2^{-40}\epsilon`$ and $`\epsilon`$ in the worst case. Here $`\epsilon=2^{-B}`$, with **both** constants independent of size and precision. For $`k\ge3`$ the lower estimate holds on open patches of simple walls, even with arbitrarily small positive normalized base margins. The same open region of strict physical comparisons meets all the indicated walls. This is a failure of one family of graphs.

## Exact statement

Use the [sprint model](../../../../SPRINT.md) with signed prices $`w=(a,y)`$, $`H_x=e-c_x`$ and gaps $`H_x\cdot w=a-p(x)^\top y`$. Let

```math
 N=1+k(k+1)/2,\quad J=B+\lceil\log_2 N\rceil+1,\quad M=2^J,\quad
 r=\max(1,\lfloor k/3\rfloor).
```

Fix any $`k\ge2`$ and integer $`B\ge0`$. Take precisely the coordinate maxima of length $`2N`$ and the [pair graphs](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-centers/rays.md#pairwise-comparisons) at budget $J$ of the precision example, in either order on each pair. They cost $`O(N^2(B+1+\log N)^2)`$ actual binary gates, including repeated additions and the two slots for signed forms. There is no output. Sum the slope polytopes of **all** physical maxima once to get $P$. With $`Q=P\cap(P+C-e)`$, set

```math
 \Delta(w)=h_{P+C}(w)-h_{Q+K}(w).
```

The [reviewed control](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-check-accuracy/review.md) gives $`Q\ne\varnothing`$, $`0\le\Delta(w)\le\epsilon\lVert w\rVert_\infty`$, and the equivalence of exact subtraction with all-wall coverage. It also gives the generic failure. Indeed every wire here is supported on at most two coordinates, whereas each $`H_x`$ for weight at least two has at least four nonzero entries. Thus **every** generic price of each such wall has only point faces. By contrast the zero word is covered by the apex hinge, and at a singleton contact the height and that single price are equal and positive. Their pair compares equal magnitudes during the first block, with distinct slopes.

The quantitative claim here is that one open cell of strict comparisons meets the walls for every word in

```math
 S=\{x:x_1=\cdots=x_r=1,\ \sum_{i\gt r}x_i=r\},\qquad
 |S|=\binom{k-r}{r}.
```

On each wall there are relatively open generic patches in that cell with

```math
 \frac{\Delta(w)}{\lVert w\rVert_\infty}\gt 2^{-40}\epsilon.                 \qquad (1)
```

For $`k\ge3`$ and any $`\gamma\gt0`$ one can also require $`0\lt\min_{z\ne x}H_z\cdot w\lt\gamma\lVert w\rVert_\infty`$. At $`k=2`$ we give (1) and the small-margin failure separately. Only this specified graph is used throughout. We do not increase $B$ as the margin decreases.

## An interval without a pair comparison

Here is the needed feature of the exact folds, including the comparisons whose values are discarded. Put $`E=2^{-16}/M`$. For any two positive integers $`A,D\le7`$, take positive magnitudes $a,b$ with

```math
 |a-A|,\ |b-D|\le E,\qquad aD\ne bA.
```

**All comparisons on this pair are strict**, for arbitrarily many blocks. In a block start $`u=a`$, replace $u$ by $`|u-2^j b|`$ for $`j=J-1,\ldots,0`$, then take $`c=\min(u,b-u)`$. Monitor $`\max(c,0)`$ and pass $`(b,c)`$. The physical comparison gaps are those of the signed expressions, up to reversal or a factor of two in an absolute value.

While the integral reference has two positive coordinates, follow it through the same signed shear as the actual pair. Suppose the current error bound is $`E'\le1/64`$ per coordinate and both reference entries are in $`[1,7]`$. Then $`0\lt a/b\le29/4\lt M`$. The ratio cannot be half-integral. Indeed $`2a=zb`$ would imply $`0\le z\le16`$ and $`|2A-zD|\le18E'\lt1`$, hence equality in the integer relation and zero determinant.

Within $`[0,M b]`$ each fold halves the containing interval and preserves avoidance of half-integral ratios. An equality at a fold, minimum or monitor would violate that avoidance. In particular

```math
 0\lt c\le b/2,\qquad c=|a-zb|\quad(z\in\mathbb Z,\ |z|\le8).
```

The expression follows by composing reflections and the final minimum, and the bound on $z$ follows from the ratio and $`c/b\le1/2`$. Set $`D'=|A-zD|`$. Its distance from $c$ is at most $`10E'`$, so $`2D'\le D`$ by integrality. The signs in the two absolute values agree whenever $`D'\ne0`$, since the pre-absolute values differ by less than one. The new determinant is therefore nonzero, also when $`D'=0`$ by positivity of $c$.

At most three such steps make the second reference coordinate zero. The new pair has first entry greater than $`1/2`$ and second in $`(0,10^3E]`$. Since $`(M+1)10^3 E\lt1/2`$, the next block starts with $`a\gt(M+1)b\gt0`$. Every fold then subtracts strictly, leaving $`u\gt2b`$ and $`c=b-u\lt0`$. From now on $`b\lt0`$ and $`a\ge b`$ at every block start. Already the first subtraction gives a positive value since $`M/2\gt1`$, and the rest increase it. Thus $`c=b-u\lt b`$ and the strict comparisons persist. This last case uses exactly the unmodified feedback of the published graph.

## A common segment transverse to many walls

Let $I$ be the first $r$ positions and $U$ the rest. Set $`\ell(x)=\sum_{i\in U}x_i-\sum_{i\in I}x_i`$ and $`\tau=2^{-20}/M`$. Define a price $w$ by expanding the following gap, using $`x_i^2=x_i`$.

```math
 H_x\cdot w=2(1-x_1)+3\sum_{i=1}^{r-1}(x_i-x_{i+1})^2
            +\ell(x)^2+\ell(x)\sum_i z_i x_i.                         \qquad (2)
```

Choose $`z_i/\tau`$ within $`1/128`$ of one on $I$ and two on $U$. At $`z=0`$ the gap is zero exactly on $S$ and at least one elsewhere. The last term vanishes on $S$ and has absolute value at most $`3k^2\tau`$.

Let $v$ have apex entry $-1$, entry $+1$ on every **nonconsecutive** pair in $I$, and zero elsewhere. Write $`m=\binom{r-1}{2}`$, $`h=\tau/16`$. On $`w+t v`$, $`|t|\le h`$, the gap of each word in $S$ is $`-(m+1)t`$. Every other gap is above $`1/2`$, since $`M\ge2N`$ and the additional variation is at most $`Nh`$.

The table lists the unperturbed coordinate $q$ in (2) and the relative change $`(w_j-q)/(\tau q)`$ at the central choices of the $`z_i`$.

| Coordinate | $q$ | Relative change |
|---|---|---|
| Apex | $2$ | $0$ |
| First bit if $r=1$ | $1$ | $1$ |
| First bit if $`r\ge2`$ | $-2$ | $`-1/2`$ |
| Last bit in $I$ if $`r\ge2`$ | $-4$ | $`-1/4`$ |
| Interior bit in $I$ | $-7$ | $`-1/7`$ |
| Bit in $U$ | $-1$ | $2$ |
| Consecutive pair in $I$ | $4$ | $`1/2`$ |
| Nonconsecutive pair in $I$ | $-2$ | $-1$ |
| Between $I$ and $U$ | $2$ | $`1/2`$ |
| Pair in $U$ | $-2$ | $2$ |

Each entry in the last column changes by at most $`1/64`$ under the allowed variation of the $`z_i`$. Choose them so that **all** relative changes are distinct. This removes only finitely many proper hyperplanes, since the sets of variables in the linear forms are distinct, including the empty set for the apex. Along the whole segment each moving relative change gets the same extra $`-t/(2\tau)`$, of magnitude at most $`1/32`$. The two moving groups started at zero and minus one, separated from every stationary group by at least $`1/7`$. No two relative changes coincide anywhere on the segment.

Thus each magnitude is within $`5\tau\lt E`$ of an integer from one to seven. For each pair the determinant in the fold test is nonzero. All coordinate and pair comparisons are strict throughout. Their choices are constant by continuity and persist on an open neighborhood of this compact segment. In particular $`h_P`$ is linear there.


## Exact comparisons on open patches

For a specified $`x\in S`$, add to (2) a small positive multiple $u$ of the affine function $`z\mapsto d_{\rm H}(x,z)`$ on words, where $`d_{\rm H}`$ is Hamming distance. Here the argument $z$ denotes a word, independently of the coefficients in (2). The new center $`w_x`$ ties exactly the apex and $x$. For $`k\ge3`$ the set $U$ has more than $r$ elements. Exchanging one selected and one unselected position of $U$ gives a second word in $S$ at distance two, so the smallest other gap is exactly $`2u`$ for small $u$. The norm stays between one and eight. All physical comparisons remain strict on the translated segment for every sufficiently small $u$, simultaneously over $S$ by finiteness.

For clarity, define

```math
 F=h_P+h_C-h_K=h_P-\max(0,a-h_C).
```

The inclusion $`Q+K\subseteq P+C`$ gives $`h_Q\le F`$. At $`w_x-hv`$ the apex gap is exactly $`(m+1)h`$ and at $`w_x+hv`$ the apex lies strictly below the base. Since $`h_P`$ is linear on the whole segment, convexity of $`h_Q`$ gives

```math
 2\Delta(w_x)=2(F-h_Q)(w_x)
 \ge 2F(w_x)-F(w_x-hv)-F(w_x+hv)=(m+1)h.
```

This lower bound works for any nonempty compact convex remainder satisfying the inclusion. Using $`m+1\ge r^2/6`$, $`N\le k^2\le25r^2`$, and $`M\lt4N/\epsilon`$, the normalized defect is at least $`(m+1)\tau/256\gt 2^{-40}\epsilon`$. Hence the lower bound has the same dependence on $B$ as the published upper bound. The [earlier trace estimate](https://github.com/amcnamara/research-complexity/blob/bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/reports/trace-budget.md) lower-bounds some defect in terms of the total additions for an arbitrary failing graph. The order in (1) uses the specific feedback and simultaneous segment here.

Strict comparisons, (1) and any strict margin bounds persist on a relative neighborhood in the simple wall. Remove the proper hyperplanes of the sprint definition there, including equalities of **nonmaximizing** vertices. The remainder is relatively open and dense in that neighborhood. Every wire has a singleton maximizing face. At a center of such a patch the height alone can also move by arbitrarily small amounts in both directions within the cell. Thus even the exact switch at zero gap and the two sides with arbitrarily small positive absolute gap have the same physical choices.

For $`k=2`$ the common segment already gives (1). Separately use the prices in order apex, two singles, pair

```math
 (2+u,2,1+2u,-1-u),\qquad 0\lt u\lt E/2.
```

The full word ties exactly the apex and the smallest other gap is $u$. Relative changes from $`(2,2,1,-1)`$ are distinct, so the pair argument still gives open patches after the same hyperplane deletion. We do not assert (1) on this second sequence.

## Verification and limits

[Pair.lean](Pair.lean) proves the strictness test on real magnitudes from the actual scalar folds, including the minimum, monitor and all later blocks. The five axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. The physical interpretation, simultaneous price construction and support argument are written proofs. [Exact integer replay](strict.py) tests $490$ short segments near integral pairs, $144$ ordered traces on the thin two-bit walls and $222390$ ordered traces on the common segments and their tilts. Equal signs at the endpoints suffice because the successive comparisons restrict to linear forms after earlier signs are fixed. These are fixture counts, independent of the physical gate accounting.

```sh
D=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-build
python3 -B "$D/strict.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Pair.lean")
node graph/github_math.cjs "$D/patches.md"
```

The graph, all-price upper estimate and qualitative obstruction are due to the cited project sources. For related tools see [Telgarsky, Corollary 3.9](https://proceedings.mlr.press/v49/telgarsky16.pdf#page=9) on oscillations of composed triangle functions, and [Kaibel and Weltge, Lemma 1](https://arxiv.org/pdf/1307.3543v6#page=2) on squared affine constraints exposing correlation faces. The argument here needs strictness off specific short rational ratios and a transverse segment moving quadratically many coordinates. Priority and independent verification are open. Neither the lower defect estimate nor these missing patches bound $L(k)$ for redesigned graphs.
