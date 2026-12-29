# Allowing parities of whole names

One predicate may inspect at most $w$ binary affine forms of **all** the printed names and truth entries together. There is no limit on the number of slots in a form. A term is a conjunction of any number of these predicates. We use the [inner list and its parameters](sample.md#parameters-and-enumeration) and the [completion argument](count.md#extending-an-accepting-region). Here we prove that for any one term the fraction of the list it can certify as errors is at most $`1/(4M)`$. In particular this allows parity comparisons that would expose an individual affine pool.

Vary the affine pool of a slot with a field element. Track the joint rank of the masks tested on a path. A rank loss can come from a combination supported on few slots or on many. The former can be charged adaptively. The latter needs many independent coincidences at once.

## Legal names

Use $`n=2^b,\ m=n^d,\ \ell=bd,\ k=m-n`$ as in [the print convention](pools.md#parameters-and-the-printed-fields). In this construction take $`h=\lfloor b/3\rfloor`$ and the field $`F=\mathbb F_{2^h}`$ with a fixed binary basis. Every name slot has an outer field element $x$ and an inner index $`v\in F`$. Form $`A_x(v)`$ from the first $`\ell`$ bits of the concatenation

```math
v,\quad xv,\quad x^2v,\quad x^3v,\quad\ldots .
```

In position $`j\in\{1,2,3\}`$ of its row the absolute name is $`\mathrm{int}(A_x(v))\mathbin{\mathrm{xor}}(n+j)`$ with a separate zero leading bit. The first two blocks are untouched by the offset since $`\ell-2h\ge b+2`$ eventually. Nonzero $v$ gives a name greater than $n$ and less than $m$, and those blocks recover both $v$ and $x$. Zero $v$ gives just $n+j$. Hence even the **unions** over $x$ are disjoint between positions.

Include all coordinates bearing these names, and the last coordinate $m$, in the fixed anchor set $H$. Its size is

```math
p=3\big(1+2^h(2^h-1)\big)+1=O(n^{2/3}).
```

As in [the loop proof](pools.md#the-loop), the first three background positions are included. Set the successor on $H$ identically to zero. All other truth entries except the initial ones can vary independently. The predecessor reads only $H$, giving $`P(S(u))=0`$ everywhere. For **each** fixed outer assignment, the names are affine in the inner indices with the indices recoverable from the high bits. Hence [distinctness and exclusion of the common triple](sample.md#distinctness-and-the-old-incidence-test) apply.

## How a mask can disappear

A mask is the linear part on the low $`\ell`$ bits of one slot of a binary form. The leading bit is zero in our sample and in the completions used below. Fix a nonzero binary linear functional $`\lambda`$ of $F$. Each binary linear functional on a block has a unique expression $`u\mapsto\lambda(cu)`$. The map from $c$ is linear, injective by invertibility of multiplication by a nonzero element, and the dimensions agree. Pad a final partial mask block with zeros. Every nonzero mask on $`A_x(v)`$ thus acts by

```math
v\longmapsto\lambda\left(\left(\sum_i c_i x^i\right)v\right)
```

for a nonzero polynomial of degree below $`\lceil\ell/h\rceil\le4d`$ eventually. It vanishes as a linear functional of $v$ for at most $4d$ choices of $x$. Constants from the name translation do not affect this criterion.

Set $`R=\lfloor h/2\rfloor`$. For **any fixed** span of masks of dimension at most $R$, at most $`4d\,2^R`$ choices of $x$ kill a nonzero member of the span. Their fraction satisfies

```math
\eta=4d\,2^{R-h}\le m^{-1/(7d)}
```

for sufficiently large $b$, since $`h/2\ge b/6-1`$. If no such loss occurs, the tuple of mask evaluations achievable in the slot is the same as on the full low-bit cube. Indeed the image under the linear map given by the masks is a subspace, characterized by its annihilating linear combinations. These are unchanged, and the offset translates by an element of the same image. [Restricted.lean](Restricted.lean) proves this realization from the annihilator hypothesis.

## Outer choices

Take $L$ as in [the sample parameters](sample.md#parameters-and-enumeration). For large dimensions $`R\ge2w`$. Choose the integers

```math
B=wL,\qquad K=8d\big(a(1+2^{w+1}w)+2\big),\qquad
Z=\left\lfloor\frac{B}{R-w+1}\right\rfloor,\qquad
C=KZ+2K.
```

Here $`C=O_{a,d,w}(1)`$ since $`B=O_{a,w}(\log m)`$ and $`R=\Omega_d(\log m)`$. Assign one $x$ to each of the $6k$ slots using $C$-wise independent uniform field elements. To implement the outer list, choose $`e=\ell+3`$, enumerate all polynomials of degree below $C$ over the binary field of size $`2^e`$, and evaluate at $6k$ successive distinct field labels. Keep the first $h$ coordinate bits of each result. Interpolation at any set of up to $C$ distinct labels gives the stated independence, since independent uniform coefficients give uniform evaluation tuples. We use all $`2^{eC}`$ coefficient strings, in order.

Within each outer choice use the $J$ seeds of the inner list, adding the $eC$ coefficient bits to the first $eC$ available truth parameters modulo two. There are enough such entries eventually. This prevents collisions even if two outer choices determine the same sequence of truncated field values. For fixed outer coefficients this is a translation and preserves every absolute parity bias. In particular every affine region has conditional inner sample mass at most its uniform mass plus $`\beta`$ as in [the bias bound](sample.md#counting-and-bias). The full list has exactly $`2^{eC}J`$ distinct members. No random coins are used in generation.

## Which tests to expose

Fix a core and a term before analyzing **any** outer assignments. Use its predicates literally on bit fields, even for assignments which would not print legal names. This is a device for choosing tests. Error implications will be applied only to valid backgrounds. Use any fixed ordering of the predicates and any deterministic tie breaking based solely on the information specified below. The term and its ordering may depend on the entire list.

For each outer assignment carry out the following analysis. A slot whose $x$ has been revealed ranges over its actual affine pool with index $v$. An unrevealed slot ranges over **all** low-bit names with the leading bit zero. Keep the free truth parameters unrestricted except for earlier path equations. The current region is specified by the binary equations from prior splits on this domain. It contains the corresponding region of the inner parameter cube after substituting all actual pools. There is no need to compute a certificate or to decide feasibility in the printer.

The **support** of a joint mask is the set of slots having a nonzero mask in it. Retain the list of all forms of previously split predicates, including forms unused on the chosen branch. At a node after fewer than $L$ successful splits proceed as follows.

1. Stop if the region is disjoint from or contained in the term. The first case has no targeted hit. The second is an accepting region for [the completion count](count.md#extending-an-accepting-region).
2. Otherwise choose a failing point and one predicate failing there using **only** this region and term. Let $W$ be the span of joint masks on all unrevealed slots of the retained forms together with the at most $w$ forms of this proposed predicate. Discard the truth and revealed-slot parts when taking these masks. Then $`\dim W\le B`$.
3. For any set $I$ of at most $K$ unrevealed slots write $`W[I]`$ for the subspace **supported inside** $I$. If some $`\dim W[I]\gt R`$, choose the first such $I$, reveal its field elements and restart at the same depth. Call this a heavy reveal.
4. Otherwise inspect whether any nonzero member of $W$ vanishes as a linear functional of the actual inner indices. This happens precisely when its mask at **every** support slot vanishes after the substitution there, since the index coordinates are separate. If there is such a member on fewer than $K$ slots, reveal the field element of one of its support slots and restart. Call this a sparse loss. Stop the path at the $K$-th sparse loss. If only losses on at least $K$ slots are available, stop with a dense loss.
5. If neither kind of loss occurs, the tuple of all earlier and proposed observations at the failing point can be realized on the actual inner cube. Keep truth and revealed indices unchanged. The joint observation map on all unrevealed slots has the same annihilator before and after substitution, by the test of $W$. Apply [the realization argument](Restricted.lean) to this whole map. This includes preserving every path equation.
6. Thus the failing tuple has a nonempty affine fibre in the actual current inner region, of relative codimension at most $w$. Delete it. Keep at most $w$ children by specifying the first argument differing from that tuple, imposing agreement on earlier ones. These disjoint affine children cover all possible targeted hits. Their total uniform inner mass is at most $`1-2^{-w}`$ times the parent mass. Retain the proposed predicate's forms. This is one successful split.

On restarting, discard the proposed predicate, retain all **previously split** forms and use the newly revealed pools. There are no new path equations. For fixed outer coefficients each restart has a unique continuation and leaves the actual inner region unchanged. The joint rank check is repeated from scratch, since projection to the remaining slots might create new losses.

There are at most $Z$ heavy reveals. Consider the dimension of the span of just the retained masks on the unrevealed slots. It starts at zero, increases by at most $w$ per split and cannot increase at restarts. At a heavy reveal the retained span has dimension at least $R-w+1$ **supported inside** $I$, since the proposed forms enlarged the span by at most $w$. Projecting away $I$ drops the dimension by at least that much. Total increases are at most $B$. Consequently at most $KZ+K$ slots are revealed before stopping, with another $K$ available for testing a dense loss.

## Counting paths with many losses

Call an outer assignment exceptional for this term if **some** path stops with a dense loss or $K$ sparse losses. At a loss check take all the nonzero elements of $W$ with support smaller than $K$. Their union of supports has size at most $KB$. Indeed a basis for their span drawn from these elements uses at most $B$ vectors, and its supports cover the others. The number of candidate supports is at most $`(1+KB)^K`$ by listing them with padding. On each there are at most $`2^R`$ masks by the absence of a heavy reveal. The union and its ordering are determined before consulting any still hidden field elements.

Encode a path pattern by its string of successful child numbers and up to $C$ inserted events. Record the number of preceding splits at each event, and whether it is a heavy reveal, dense loss or sparse loss. In the sparse case include the chosen slot's position within the ordered union above. There are at most

```math
\Pi=(L+1)w^L(C+1)\big((L+1)(KB+2)\big)^C
```

patterns. For a fixed pattern, given the field values already recorded, simulate it up to the next event. The rule determines the proposed predicate, span and next slots without knowing any further values. One need not test whether earlier silent checks really passed or whether a different slot should have been chosen. Ignoring these checks only enlarges the count. Require that revealed slots are new and that loss events have no heavy set. Malformed histories can be discarded.

At a heavy reveal allow all $`2^h`$ values per slot. At a sparse loss the recorded slot must kill its nonzero part of some sparse mask. At most $`(1+KB)^K 2^R\cdot4d`$ values suffice by the univariate root bound. Put $`\delta=(1+KB)^K\eta`$. Each fixed history with $`j\le C`$ revealed values specifies $j$ distinct indices and so has probability at most $`2^{-hj}`$. This uses interpolation on a **fixed** set of indices after the history is specified. Summing these weights over all allowed values at an event multiplies the current bound by at most one for a heavy reveal and $`\delta`$ for a sparse loss. In particular the bound for a pattern with $K$ sparse losses is $`\delta^K`$. [Restricted.lean](Restricted.lean) checks the underlying product bound for a tree with adaptive choices. The size of each heavy set can depend on the past. Equivalently pad such an event to $K$ choices with unrestricted dummy values carrying total weight one.

At a terminal dense loss, for each fixed earlier value history take a union bound over at most $`2^B`$ masks in its current span. For each mask of sufficient support, choose its first $K$ support slots. Simultaneous disappearance there contributes a factor at most $`(4d\,2^{-h})^K`$ relative to the weight of this history, since these new slots and the previous ones together number at most $C$. All earlier histories have total weight at most one for this pattern. No conditional independence given past silent checks has been assumed.

The exceptional fraction is therefore at most

```math
\Pi\left(\delta^K+2^B(4d\,2^{-h})^K\right)\le\frac1{8M}
```

for all sufficiently large $m$. Indeed $`w^L=O_w(m^{a2^w\log_2 w})`$, $`2^B=O_w(m^{aw2^w})`$, all other counting factors outside the negative powers are polynomial in $`\log m`$, and $`K/(7d)\gt a(1+2^w\log_2 w+w2^w)+1`$.

## Hits for the term

For any nonexceptional outer choice there are no surviving targeted hits at early accepting nodes by [the completion count](count.md#excluding-an-early-hit). The surviving depth-$`L`$ inner regions number at most $`w^L`$, with total uniform mass at most $`(1-2^{-w})^L\le1/(16M)`$. For $w=1$ this is $`2^{-L}`$. For larger width use $`(1-2^{-w})^{2^w}\le\exp(-1)\lt1/2`$. The conditional inner sample cost is at most another $`w^L\beta\le1/(16M)`$. Adding the exceptional fraction bounds targeted hits by $`1/(4M)`$. This bound holds term by term even if their analyses expose different slots. No test tree is constructed by the printer.
