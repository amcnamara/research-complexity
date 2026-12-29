# Grouping images after seeing the public switches

**PRIOR · compare · candidate strengthening.** The physical bound in [records.md](records.md) persists when the group of other images used with a requested one is completely unrestricted within its dimension, even **after** seeing the public switches. Furthermore each record may use a common cache of linear measurements of the hidden switches. This removes the menu hypothesis on the groups. It also allows correlations between all the local predictions through that cache.

## Quantifiers and price

Use the [matrix construction](matrix.md), including both lifts separately, for each sufficiently large $`P=16v`$ and all $`16\le g\le\ell`$. First take $`1\le b\le\lceil\ell\rceil`$. The proof extends to growing $b$ whenever

```math
 d=\lfloor P/(128b)\rfloor\to\infty,\qquad
 H=32b(b+\lceil\log_2(d+1)\rceil)=o(d).
```

Fix the matrix and mark **before** the circuit. Use a strengthened choice of its four arrays as proved below. The [sequential experiment](records.md#the-sequential-model) is unchanged except as follows.

* Fix any basis of demand names per time, even chosen for this matrix and circuit. More generally one can specify up to $`2^{H/4}`$ possible bases at each time and choose one using $z$. The menu and the rule are fixed independently of the trial seed, $x$ and $u$. Standard units at every time already suffice. A design serving every choice of $c$ is tested on just those units.
* For each demand $e$ the group $`S_e`$ containing it may be **any** subspace of dimension at most $b$, chosen after $z$ and the seed, independently of $x,u$. Likewise the fixed physical addresses can depend on these public data. The local function of $`F_x|_{V_e}`$, $`V_e=a_i(S_e)`$, may in addition use **the same** $`l\le d/(12b)`$ linear measurements of $x$ across all times and demands, chosen after $z$ and the seed. Affine shifts are harmless. The decoder may have this cache for free too.
* Keep the whole-record and decision error bounds of $`n^{-16}`$ per demand in [the original model](records.md#the-sequential-model), $`n=2M`$. For a rule varying with $z$, average the errors over uniform $z$ with the rule applied, separately for each time and basis index. This follows for decisions from per-mask accuracy since the demand rule is fixed before the trial. We allow arbitrary $`h\le d/4`$ additional bits of two-way communication on a continuation. This $h$ is an interaction budget separate from the nullity parameter in the mask report.

Then even with free computation on these data, the worst trial requires at least

```math
              s+n+2=\Omega\left(\frac{d^3}{bH}\right)               \qquad (7)
```

physical sources. In particular $`b=\lceil\ell\rceil`$ still gives $`\Omega(P^3/\ell^6)`$ gates, with no group menu at all. For $`b=P^{o(1)}`$ we get $`P^{3-o(1)}`$. At $`b=1`$ and bases fixed before the switches the **cubic** estimate of [the single-image test](records.md#selecting-times-and-names) survives the common cache. The earlier $`\Omega(P^3/\ell^5)`$ bound for logarithmic groups with polynomial menus and fixed demand bases also survives. Only the allocation of the fresh sources changes.

## Why a shared cache cannot supply all the interaction

Write $`\Psi(W)`$ for the linear functional of $x$ obtained by pairing $W$ entrywise with the matrix of $`F_x`$. Its coefficient at position $k$ is $`U_{:k}^\top W G_{k:}^\top`$. Require $`\Psi`$ to have no nonzero kernel matrix of rank through $`4b`$. The same [random-array proof](matrix.md#two-arrays-of-fixed-linear-maps) works, with failure at most

```math
                     2^{12bd}(3/4)^{32bd}=o(1).
```

In particular it retains both the earlier uniformity and uniqueness among lifts of rank through $`2b`$.

Fix an accurate trial and $z$ as in [the earlier charging proof](records.md#what-a-wire-can-share). All subsequent subspaces are for this one choice. Let $L$ be the space of linear forms in the cache. We need to control **all** short lifts whose linear forms lie in that space, even when their images are linearly dependent. A long combination of basis lifts can have high rank, so uniqueness for two short lifts does not justify choosing only one lift per basis element.

### One estimate uniform over every cache

For $`\dim L\le l\le d/(12b)`$ put

```math
 D_0=\sum_{\mathrm{rank}(W)\le2b,\ \Psi(W)\in L}
                  \mathrm{col}(W).
```

We can enforce $`\dim D_0\le 6bl`$ **simultaneously** for all such spaces. The first ingredient is that $G$ sends every nonzero vector to one of weight at least $`10bd`$. For a uniform $G$ a fixed vector has probability at most $`2^{-(1-H_2(5/16))32bd}`$ of smaller weight, where $`H_2`$ is binary entropy. Indeed each word through that weight has probability at least $`2^{-32bd H_2(5/16)}`$ under independent bits of mean $`5/16`$. Since $`H_2(5/16)\lt 0.90`$, a union over fewer than $`2^{2d}`$ vectors suffices.

Fix such a $G$, and initially random $U$. Put $`t=3l+1`$. Consider an ordered sequence of $t$ matrices $`W_j`$ of rank at most $`2b`$ in which each has some column outside the sum of the preceding column spaces. Fix it before sampling $U$. Choose for each $j$ a row vector $`p_j^\top`$ vanishing on the previous columns but not on all the current ones. Reveal the forms $`\Psi(W_j)`$ successively. Conditional on every previous value, at least $`10bd`$ coordinates of the next form are independent fair bits. Indeed the coordinates are indexed by $k$ with $`p_j^\top W_j G_{k:}^\top\ne0`$. Flipping $`U_{:k}`$ by $`p_j`$ flips that coordinate and preserves all preceding values and all other coordinates. These flips commute and preserve the sampling measure.

Thus each step has conditional probability at most $`2^{t-10bd}`$ of being dependent on earlier forms. A sequence spanning at most $l$ dimensions requires at least $`t-l`$ such steps. Specifying their locations and multiplying the conditional bounds, then counting the possible matrices by rank factorization, gives failure at most

```math
  2^{6bdt+t+(t-l)(t-10bd)}
       \le 2^{-(2/3)bdt+t+t^2}.
```

As $`t\le d/(4b)+1`$, the sum over $l$ tends to zero. This estimate conditional on good $G$ and the preceding unconditional bounds can all be met together. No count of all linear cache maps is needed. If the claimed dimension bound failed we could choose $`3l+1`$ such matrices greedily, each introducing a new direction, while all their forms lie in $L$. This contradicts the estimate.

### Intersections with the cache

Let $`\mathcal E(V)`$ be the space of matrices with every row in $V$. The linear observations available to a local predictor at $e$ span

```math
                  L+\Psi(\mathcal E(V_e)).
```

A form in this space and its counterpart at $f$ has presentations with lifts $`A\in\mathcal E(V_e)`$ and $`B\in\mathcal E(V_f)`$, differing up to cache forms. Then $`A-B`$ has rank at most $`2b`$ and $`\Psi(A-B)\in L`$. Fix a projection $Q$ onto $`D_0`$. Thus $`Q(A-B)=A-B`$, giving

```math
        A=(I-Q)A+QA,\qquad (I-Q)A=(I-Q)B\in\mathcal E(V_e\cap V_f).
```

All columns of $QA$ lie in $`D_0`$ and its rows lie in $`V_e`$. Its form can be read from $`p^\top F_x|_{V_e}`$ for $`p\in D_0`$. This follows by writing $Q$ as a sum of basis columns of $`D_0`$ times row vectors. Thus all common linear observations at the pair are determined by the cache, the intersection data from [the original proof](records.md#what-a-wire-can-share) and just these output forms on the current group.

For a uniform hidden word, the two views are conditionally independent given all linear observations in the intersection of their spaces. Extend a basis of the intersection separately. The union of the two extensions with the common basis is independent, giving jointly uniform values. Apply the earlier modal prediction argument **conditioned on this intersection**, before revealing the other free data. It applies even to nonlinear records. The resulting predictors of all shared sources with a previous request still have joint error at most $`3n^{-6}`$ per pair. Providing additional data to evaluate the predictors preserves that unconditional error bound.

As in [equation (5)](records.md#charging-only-fresh-wires), take a demand direction outside $`W_e`$, the sum of intersections with the earlier charged groups. Reveal $`F_x|_{W_e}`$, every $`p^\top F_x|_{V_e}`$ with $`p\in D_0`$, and the cache. Before the cache, uniformity of $`F_x|_{V_e}`$ on a basis starting with $`W_e`$ and the demanded direction leaves the demanded word uniform on an affine space of dimension $`d-\dim D_0`$. The cache imposes at most $l$ further linear conditions on this image, leaving dimension at least

```math
                 d-6bl-l\ge 5d/12.
```

In fact after any fixed linear observations on $x$, every remaining image is uniform on a translate of the linear image of their common kernel. The query is still independently uniform. For an affine set of dimension $r$ the [parity estimate](records.md#the-one-bit-demand) has absolute bias at most $`2^{(q-r)/2}`$ at communication $q$. Take only the $`2^r`$ relevant rows of the same sign matrix. They remain orthogonal of squared norm $`2^d`$, and the normalization of each rectangle is now $`2^{r+d}`$. Average the estimate over the revealed data. At error below $`1/8`$, after paying $h$ bits and one last answer bit, every charged request therefore requires at least $`5d/12-h-2\ge d/6-2`$ fresh physical sources. This also proves the claimed cache extensions for both earlier selection arguments.

## Many fresh requests without a group menu

Use the times $`H,2H,\ldots,\lfloor d/H\rfloor H`$. At each such time $i$ write $J$ for the last $H$ positions up to $i$, and project graph vectors onto just those positions in their **second** half. Then $`a_i(c)`$ projects to $`(Zc)_J`$. Every graph vector at every earlier used time projects to zero.

Say a strip of $H$ rows on a demand basis $C$ is compressible if all $d$ columns of $`Z_J C`$ can be expressed as sums of at most $b$ words, each word drawn from the union of a common list of at most $`\lfloor d/(4b)\rfloor`$ subspaces of dimension at most $b$ in the $H$-space. Include zero in every case. The list may depend arbitrarily on the strip. There are at most

```math
                 2^{Hd/4+db(b+\lceil\log_2(d+1)\rceil)}
                  =2^{9Hd/32}
```

compressible arrays. Pad the list with zero spaces, write each using $b$ generators and specify each summand by an index and $b$ coefficients. This count allows different choices of spaces for every summand and repetitions.

### Enforcing a strip property against matrix-dependent bases

We can fix $D,E$ satisfying property 1 of [the construction](matrix.md#two-arrays-of-fixed-linear-maps) and also the following statement. On every strip, **for every invertible** $C$, a uniform choice of switches $z$ gives a compressible strip with probability at most $`2^{-H/2}`$. The basis may be designed knowing $D,E$. Uniformity for each fixed column by itself would not prove this.

For one strip initially sample $D,E$ and $`r=\lceil 2d/H\rceil`$ independent switch words $`z^{(j)}`$, and stack the $r$ matrices

```math
                         D_J\,\mathrm{diag}(z^{(j)}).
```

The stack has full row rank except with probability at most $`2^{rH}(3/4)^{16d}\le 2^{-3d}`$ for large $d$. A nonzero row relation specifies a nonzero $`H\times r`$ coefficient array whose bilinear pairing on the $k$th column of $`D_J`$ and the $k$th bits of all the switches has to vanish for every $k$. Each pairing vanishes with probability at most $`3/4`$ independently across positions. Here $`2d\le rH\le3d`$.

Condition on the full rank stack, **before** sampling $E$. Multiplication by $E$ makes the array of $r$ strips uniform, so it remains uniform after multiplying on the right by any fixed invertible $C$. Even allowing the basis to be chosen after $E$, the probability of some basis making all the strips compressible is bounded, including rank failure, by

```math
           2^{-3d}+2^{d^2-(23/32)rHd}\le 2^{-3d}+2^{-7d^2/16}.
```

The first term is paid once across all bases. Conversely, for each fixed design $D,E$ violating the claimed statement choose a witnessing basis. On that design all $r$ independent words produce compressible strips for this basis with probability at least $`2^{-rH/2}`$. Thus the probability of a bad design is at most $`2^{rH/2}`$ times the last bound. A union over at most $d$ strips and the original property 1 failure still tends to zero. Fix a good design. For the allowed basis menus the probability of any compressible chosen strip is at most $`d2^{-H/4}`$. There exists an accurate seed and $z$ avoiding all these events, by the same per-request error bound as before. No groups have been union bounded.

### Force the physical charges

At each used time, with the actual groups now fixed, keep adding any request whose graph direction is outside the sum of its intersections with previously chosen groups, including those chosen earlier at this time. Each such choice earns the preceding fresh-source charge. Suppose this stops with fewer than $`d/(4b)`$ choices at the current time. Use the projections of the chosen groups **at this time** as the common list for this strip.

For a chosen demand the projected column itself lies in one of these groups. Each unchosen demand lies in the sum of its own group's intersections with all chosen groups so far. The sum lies inside its group of dimension at most $b$. Select a basis of the sum from the union of the intersections, so at most $b$ summands from that union suffice. The earlier times contribute zero on the strip. Every remaining summand projects to a word of one of the listed subspaces. This compresses the whole strip, a contradiction. Thus there are at least $`d/(4b)`$ charged demands at each of $`\lfloor d/H\rfloor`$ times, proving (7).

## Scope of the extension

The same continuous prefix path, same demand projections and one marked bit are essential here. A repeated gate is charged only at its first selected use. The test permits changing every linear observation, arbitrary local nonlinear coding, a common linear cache, new groups at each time and arbitrary short interaction. It places **no** price on finding a good basis or group as a function of the public data. It does require the resulting record to be local up to the cache and error. If suffixes can draw a large amount of information from widely distributed other records, or if all observations depend on unrelated functions of the hidden word, (7) does not apply. The [quadratic escape](records.md#a-cheap-escape-on-the-test-closures) uses precisely such access.

[Cache.lean](Cache.lean) checks the decomposition of shared linear forms after the suppressed subspace has been justified. [Strips.lean](Strips.lean) checks the small generating subset after projection and the counting implication from multiple independent switches. [strips.py](strips.py) checks 100,352 pairs of small spaces with a common linear measurement. The common information strictly exceeds the cache and the literal intersection in 43,218 cases. The bound held in 143,360 tests of remaining directions. Across 4,096 assignments of groups and fresh strips, the greedy procedure charged 6,915 requests, and 90 demands required two summands from the intersections. These finite checks use a full three by three array of independent payload bits. The rank estimates for the scalable construction are written proofs.
