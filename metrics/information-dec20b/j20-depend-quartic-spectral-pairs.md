# Dense weak spectral interactions can reduce the four-spin address exponent

DEPEND · j20-depend-quartic-spectral-pairs · 21 December 2026 UTC · start `6fe0ecb51`. Hand proof. Independent verification and priority open.

## Statement

Keep the [quartic address experiment](j20-depend-quartic-address.md) `cd862268d`. At $n$ visible signs the target $P$ has log weight $`\beta F(x)`$ for

```math
 \beta=n^{-1/8},\qquad F(x)=n^{-3/2}\sum_{|e|=4}G_e\prod_{i\in e}x_i,
```

with iid standard normal coefficients on distinct unordered quadruples. The disorder is known before designing the list and weights. An encoder privately chooses an index, and the decoder samples the indexed law with independent private randomness. Only the fixed index length $`\lceil\log_2 M\rceil`$ is charged for a list of length $M$. Description, design, precision and sampling are free. Components have visible log weights $`h^\top x+x^\top Jx/2`$ with arbitrary fields and symmetric $J$ admitting a diagonal shift to $`0\preceq J\preceq I/2`$. There is no common random seed.

For $`\delta=20^{-20}`$, with probability tending to one there is such a list at whole-word TV at most $`1/8`$ with

```math
 \ln M=O(n s^2),\qquad s=\beta^{1/(4-\delta)},\qquad  n s^2=n^{15/16-\eta},\quad \eta=\frac{\delta}{16(4-\delta)}\gt 0.  \qquad (1)
```

In fact the spectral widths tend uniformly to zero. The [absolute row bound](j20-depend-quartic-weak-pairs.md) `7d22d4c5f` costs order $`n^{15/16}`$ bits even allowing all fields. Thus the two restrictions differ by a power of $n$. The exponent gain in (1) is tiny. The argument is an asymptotic existence result with very large constants. It gives no optimal rate for either spectral or unrestricted pair interactions.

Before testing I knew both predecessors, the suggested spectral Poincaré comparison and the [averaged covariance estimate](j20-synth-quartic-concentration-prior.md). I predicted a possible saving from pairing a field with two visible sites, aiming for order $`n\beta^{2/3}`$. The bound (1) falls short of that power. The technical problem with a single Gaussian shift is that integrating it produces new visible interactions. The proof uses a finite sequence of shifts, each anchored at two visible sites. A counting argument determines which corrections can remain large.

## Conventions and the Gaussian experiment

Use an auxiliary tensor $g$ with independent standard normal entries on **ordered** quadruples, allowing repetitions. Write $`T=g/\sqrt{24 n^3}`$, a four-linear form, and $`F_0(x)=T(x,x,x,x)`$. Summing over permutations on each distinct quadruple gives exactly the prescribed law of the coefficients in $F$. The remaining score $`F_0-F`$ is independent of these coefficients and has variance $`O(1)`$ at each word. Conditional on $F$, $`\mathbb E\sum_x P(x)|e^{\beta(F_0-F)}-1|=o(1)`$ by the Gaussian second moment. Thus the normalized law $`P_0`$ for $`\beta F_0`$ has TV $`o_{\Pr}(1)`$ to $P$. Extra tensor randomness is used only to show existence of a list. Success with high joint probability implies existence with high probability over the prescribed coefficients.

Let $U$ be uniform on words. Put $`v=\beta^2 n/24`$ and $`B_g(x)=2^{-n}e^{\beta F_0(x)-v/2}`$. With $`\mathbb E_g\sum_x B_g(x)=1`$ we have

```math
 \sum_x B_g(x)=1+o_{\Pr}(1).
```

Indeed its second moment is the uniform average of $`\exp(\beta^2(x^\top y)^4/(24 n^3))`$ over independent words. The exponent goes to zero in probability and is at most $`\beta^2(x^\top y)^2/(24 n)`$, giving uniform integrability by the sign tail. Under the probability measure $`B_g(x)\,d\Pr(g)`$ summed over words, $x$ is uniform and conditionally

```math
 g=g'+\mu_x,\qquad \mu_x=\beta x^{\otimes4}/\sqrt{24 n^3},\qquad  T=T'+\beta x^{\otimes4}/(24 n^3). \qquad (2)
```

Here $`g'`$ is standard Gaussian and $`T'=g'/\sqrt{24n^3}`$. We call this the planted experiment.

Write $`\|g\|_{\rm inj}`$ for the four-vector injective norm on real unit vectors. Use the good set $`\mathcal B=\{\|g\|_{\rm inj}\le K\sqrt n\}`$ for large fixed $K$. A union bound on four real $`1/8`$-nets as in `cd862268d` (8) gives failure probability $`e^{-\Omega(n)}`$ both without planting and after (2), uniformly in $x$, since $`\|\mu_x\|_{\rm HS}\le\sqrt n`$. The same argument bounds all fixed moments of $`\|g'\|_{\rm inj}/\sqrt n`$. For complex tensors or vectors, real and imaginary expansion costs only fixed factors. In particular, on the complex Hilbert–Schmidt neighborhood of radius $`\sqrt n`$ of $`\mathcal B`$, the complex injective norm of $T$ is $`O(1/n)`$.

## Positive channels

We multiply a fixed finite number of auxiliary factors, each using its own real Gaussian vector of length $n$. Write $w$ for a standard normal vector and take a smooth cutoff $`\chi`$ as in `cd862268d`, equal to one within radius $`3\sqrt n`$ and zero outside $`4\sqrt n`$, between zero and one. For one factor the integrated multiplier is

```math
 L(x)=\mathbb E_w \left[\chi(sx+w)\exp(a V(x,sx+w))\right].\qquad (3)
```

In the joint law use the integration variable $`z=sx+w`$. For fixed $z$ the visible log weight is $`s x^\top z+a V(x,z)`$ up to a constant. We take $V$ homogeneous quadratic in $x$ and polynomial in $z$, of fixed degree with

```math
 |V(x,z)|\le C n\qquad (\|x\|,\|z\|\le 6\sqrt n)
```

on complex balls and the complex disorder neighborhood above. Thus the induced symmetric matrix for $`\|z\|\le4\sqrt n`$ has operator norm $`O(|a|)`$. All channels of this kind have $`|a|=o(s)`$.

We use the expansion through $`R=20`$,

```math
 \ln L(x)=\sum_{r=1}^{R}\frac{a^r}{r!}\,  \mathrm{cum}_r(V(x,sx+w))+o(1) . \qquad (4)
```

This holds uniformly over the good set and sign words when $`n|a|^{R+1}=o(1)`$. The cumulants are ordinary Gaussian-polynomial cumulants in $w$, with $g$ fixed. Each coefficient has magnitude $`O(n)`$ on the complex disorder neighborhood as well. No exponential moments of uncut polynomials are assumed.

To verify (4), solve formally through degree $R$ in $a$ for $`H(u,z)=\sum_{j=1}^R a^j H_j(u,z)`$ with $`H(0,z)=aV(x,z)`$ and

```math
 \partial_u H=\tfrac12\Delta_z H+\tfrac12\nabla_z H\cdot\nabla_z H .
```

The dot product in polynomials is bilinear. Each coefficient evolves by the linear forward heat operator with polynomial forcing from lower indices. All have fixed degrees. Their bounds are $`O(n)`$ on every fixed multiple of the ball of radius $`\sqrt n`$ for $`0\le u\le1`$. In fact this holds initially by polynomial radial extension. Differentiation costs $`O(1/\sqrt n)`$ in gradient norm by the complex circle bound in `cd862268d` (4). Taking a second derivative costs $`O(1/n)`$ per coordinate, so the Laplacian preserves the $`O(n)`$ bound. The polynomial heat operator is a finite sum of Laplacian powers. Integration in $u$ proves the estimates inductively. Exponentiating formally through degree $R$ solves the linear heat equation with initial series $`\exp(aV)`$ through that degree. This identifies $`H_j(1,sx)`$ with the cumulant divided by $`j!`$.

For the actual multiplier differentiate $`\mathbb E_w[\chi(sx+\sqrt u\,w)e^{H(1-u,sx+\sqrt u\,w)}]`$. The residual contributes at most $`O(n |a|^{R+1})`$ times that expectation by the coefficient bounds. Cutoff derivatives contribute $`e^{-\Omega(n)}`$ since they require $`\|w\|\ge2\sqrt n`$ and $`|H|=O(n|a|)=o(n)`$ there. As in `cd862268d` (3), integration gives relative error $`o(1)`$ compared with the initial value $`\exp H(1,sx)\ge e^{-o(n)}`$. This proves (4).

We will also use a simpler channel for any real homogeneous polynomial $`D(x)`$ of fixed positive degree $l$ with the complex bound $`C n`$ on radius $`5\sqrt n`$. If $`|b|\le C s^l`$, we can add $`bD(x)`$ to the visible log marginal up to an additive constant and uniform $`o(1)`$ by a **field alone** of norm $`O(s\sqrt n)`$ given its auxiliary. Apply `cd862268d` (2)–(3) to $`\pm D`$ with shift $`(|b|/\lambda)^{1/l}x`$. The associated positive density is supported on the ball of radius $`4\sqrt n`$. Zero coefficients can be dropped. We call these terms affordable below.

## Tensor trees and two Gaussian operations

A vertex carries one copy of the ordered tensor $T$, with four distinguished slots. An edge sums a common index from $1$ to $n$ in its two slots. An external slot receives a vector, with its index summed. A tree with $k$ vertices has $`2k+2`$ external slots. Always specify which slot is used at each incidence. The family for any fixed $k$ is finite up to relabeling vertices.

For Gaussian Wick ordering use the coefficients by differentiation of $`\exp(v^\top g-v^\top v/2)`$ at zero, equivalently replace the monomial in $g$ by its expectation at $`g+\mathrm i g''`$ over an independent standard Gaussian $`g''`$. Scale tensor factors as before. Write $`W_\tau(g,x)`$ for the contraction of a tree $`\tau`$ with $x$ at every external slot, Wick ordering **all** tensor entries together. It is homogeneous in $x$. Its absolute value on the complex balls above is $`O(n)`$. For an ordinary tree, root it at any vertex. Starting from external vectors of size $`O(\sqrt n)`$, each non-root vertex with three inputs returns a vector of norm $`O(\sqrt n)`$ by the $`O(1/n)`$ injective bound. The last four inputs give $`O(n)`$. The imaginary Gaussian representation preserves the estimate by the fixed moment bounds. The same estimate applies to a forest with $c$ components with factor $`O(n^c)`$, including Wick ordering across components.

For each tree choose two external slots for $x$, called anchors. The other $`2k`$ slots receive $z$. Wick order all the $z$ factors together for unit covariance, independently of the Wick ordering of $g$. This defines $`V_\tau(g,x,z)`$ in (3). The complex bound follows exactly as for $`W_\tau`$, now using also the bounded fixed moments of $`\|w\|/\sqrt n`$. Translation of the Wick exponential gives

```math
 \mathbb E_w V_\tau(g,x,sx+w)=s^{2k}W_\tau(g,x). \qquad (5)
```

For $`r\ge2`$ the $r$th cumulant in (4) is a finite sum obtained by taking $r$ copies of the tree and pairing some of the $z$ slots **between** copies so that the graph on copies is connected. Each pairing gives an edge. Every unused $z$ slot receives $`s x`$. This follows by multiplying Wick exponentials with separate variables for the copies. Taking expectation leaves the shift and the cross dot products of the variables. Expanding their exponential gives the pairings, and the cumulant retains exactly the connected terms by the moment–cumulant partition identity. See [Peccati and Taqqu, Corollary 7.1](https://arxiv.org/pdf/0811.1726#page=71) for the Gaussian diagram formula. Here the generating function also accounts for unpaired translated slots.

Let $L$ now denote the total number of external slots after these pairings, including the $`2r`$ anchors. The scalar from the shifts is $`s^{L-2r}`$. The resulting connected graph has $`rk`$ vertices. It retains one Wick ordering in $g$ per copy.

## Counting after averaging the random coefficients

We next reduce each connected graph from $`r\ge2`$ to a finite sum of constants, tree terms and an error. Bounds on the error use the law in (2) at each fixed $x$. They are not uniform pointwise bounds over words.

Multiply the separate disorder Wick products. At standard Gaussian mean zero the identity gives partial pairings of **tensor vertices from different copies**, leaving one Wick ordering on the unpaired vertices. Each paired pair identifies the four corresponding slots in order and pays $`1/(24 n^3)`$. This identity follows by writing a product of Wick exponentials as a joint Wick exponential times the exponential of cross dot products. It is essential that tensor entries are ordered and equality of indices is allowed.

There is a second version under (2). Translate the remaining joint Wick product into one in $`g'`$. At any subset of unpaired vertices insert the mean term $`\beta x^{\otimes4}/(24 n^3)`$. Equivalently, the four slots of each such insertion become four independent ends carrying $x$. We first give the counting rule for both versions, writing $p$ for the number of paired pairs and $q$ for the number of mean insertions. The zero-mean version takes $`q=0`$. Call the remaining vertices live.

### Reduction of the index sums

At each pair of matched vertices identify their corresponding indices, giving four separate index positions. At each mean insertion use four positions as well, each with one new end carrying $x$. Retain the original equalities along edges. These positions form strands, since each has two incidences. A strand is a cycle or a path ending at live slots or ends carrying $x$. A cycle or a path with two $x$ ends is free and contributes $n$, since $`\sum_i x_i^2=n`$. Write $f$ for their number and $l$ for the number of free paths with two $x$ ends. A path ending at two live slots connects them by an edge. A path ending at one live slot and one $x$ end attaches that vector to the slot. Keep direct edges and external vectors on live vertices.

The resulting term, before the coefficient of (4) and the factor $`s^{L-2r}`$, is

```math
 24^{-(p+q)}\,\beta^q\, n^{f-3(p+q)}  \ \mathcal W_{\rm live}, \qquad  L_{\rm live}=L+4q-2l . \qquad (6)
```

Here $`\mathcal W_{\rm live}`$ is the joint Wick contraction on the reduced graph with $`L_{\rm live}`$ external slots, in $g$ or $`g'`$ according to the version used. With no live vertices this is a scalar independent of the word.

For the following count group the four positions of each pair or mean insertion into one node. Connect nodes when the original edges join their positions. Let $a$ be the number of connected groups of nodes, and $b$ the number of strands with at least one live end passing through these nodes. Inside each group of $`v_0`$ nodes there are $`4v_0`$ positions. Edges along a spanning tree of the group enforce at least $`v_0-1`$ independent identifications, since each new node contributes fresh positions. Consequently

```math
 f+b\le3(p+q)+a.
```

If there are live vertices, each group touches one or more of them, so $`b\ge a`$. The reduced graph on live vertices has at most $`1+b-a`$ connected components. Indeed the original graph is connected, as is its quotient after grouping. Splitting a group with $`b_0`$ strands touching live vertices into those $`b_0`$ separate connections increases the number of components meeting live vertices by at most $`b_0-1`$. The free strands carry no such connection. Writing $c$ for the number of live components gives

```math
 f-3(p+q)\le a-b\le 1-c. \qquad (7)
```

These inequalities include the empty removal with $`a=b=f=0`$. With no live vertices there is just one connected group and $`f-3(p+q)\le1`$.

### Which graphs can fluctuate on the extensive scale?

In the translated version, let the live graph have $`j\ge1`$ vertices, $e$ edges and cycle count $`d=e-j+c`$, allowing self-loops and parallel edges. Under the planted law at fixed $x$, the second moment of its joint Wick contraction in $`g'`$ is at most

```math
 j!\,24^{-j} n^{4j-e-3j}=j!\,24^{-j} n^{c-d}.
```

Indeed Wick pairing with a second copy must match the two lists of vertices bijectively. The first copy has $`4j-e`$ independently summed indices. Each match determines every index in the other copy, possibly imposing more equalities. The sign factors have modulus one. Combining with (7), the total second moment in (6) is $`O(n^{2-c-d})`$. It is $`O(1)`$ except possibly when the live graph is one tree and $`f=3(p+q)`$. We call precisely that case leading. The bound $`O(1)`$ is before the small coefficients of the channel. In the leading case $`a=b`$ and each group has exactly one strand touching live vertices.

We use this rule in two steps to keep leading terms in the original variables.

1. In the zero-mean version retain all scalar terms and all leading trees, written in $g$. They are exact polynomials on sign words. For the other terms only, translate the remaining Wick product by (2). With no mean insertions they are nonleading by the same count. Retain scalars again and put all nonleading terms into the error, with the planted second moment bound just proved.
2. A newly leading term with $`q\ge1`$ necessarily has $`l\ge1`$. In its group some insertion supplies four new $x$ ends. At most one can belong to the unique strand touching live slots. Thus at least one free path joins two $x$ ends. Its degree in (6) will cost two fewer powers of $s$ than the original count would suggest.

For the second step we need the newly leading tree in $`g'=g-\mu_x`$ as a polynomial on complex balls, not just on signs. Represent its Wick contraction by the imaginary Gaussian formula with input $`g-\mu_x`$, using the polynomial formula (2) for $`\mu_x`$ also at complex $x$. The bound $`O(n)`$ still holds on the balls because $`\|\mu_x\|_{\rm HS}=O(\beta\sqrt n)`$ there. Its homogeneous pieces from inserting this negative shift $t$ times have degree $`L_{\rm live}+4t`$ and carry $`\beta^t`$. After taking out that power of $`\beta`$, each piece has the same $`O(n)`$ bound. This follows directly by using the tensor $`x^{\otimes4}/(24 n^3)`$ of injective norm $`O(1/n)`$ at the selected vertices. All constants here may depend on the fixed graph. This expansion is used only for trees with a free path, so the two saved powers persist for the correction estimates below.

## The choice of anchors

A zero-mean leading tree with $`l=0`$ has no free path to save powers. We prove that its number $j$ of live vertices is **strictly larger** than the number $k$ in the input tree.

In each input tree choose a vertex whose deletion leaves branches of size at most $`k/2`$. Such a vertex is reached by moving into any branch larger than half until there is none. Choose a path between two external slots through that vertex which also enters any branch of size exactly $`k/2`$. At most one branch can have this size. Two different directions through the vertex are available, using incident external slots if needed. The ends of this path are the two anchors. Thus a connected piece of the original tree detached by just one edge and containing neither anchor has size **strictly less** than $`k/2`$. Such a piece is disjoint from the path and lies in an unchosen branch at the central vertex or farther along the path.

Consider a nonempty group of paired nodes as in (7), for $`q=l=0`$ in a leading term. Its single strand touching live vertices admits at most two ends altogether. All exits to live vertices and all external $x$ ends incident to the group must be those ends, because every free strand is a cycle. The group meets at least two input copies by the Wick pairing rule. Each copy met contributes at least one end. In fact a proper nonempty part of a copy has an edge to the rest of that tree, which must be live since adjacent removed vertices belong to the same group. A whole copy would contribute at least its two anchors. Therefore the group meets exactly two copies, trims a proper part from each with one exit to the rest of that copy, and contains no anchor. Each trimmed part is a single pendant subtree because it has only one edge to its complement. The anchors are themselves always external since only $z$ slots are paired in the Gaussian integration.

The trimming thus leaves a nonempty connected part in every copy. Each group creates a live edge between two different copies. Contracting the surviving part of each copy to a vertex in the reduced tree shows that there are at most $`r-1`$ groups. Each group removes at most $`k-1`$ vertices in total. Hence

```math
 j\ge rk-(r-1)(k-1)=k+r-1\gt k . \qquad (8)
```

This includes the case of no pairing. In particular (8) does not rely on an independence approximation for repeated tensor entries.

## Canceling the interaction errors

Use $`k=1,\ldots,15`$ in increasing order and put $`\delta_k=20^{k-1}\delta`$. At each size take one channel (3) per required tree type. Different channels have separate integration variables and the initial tensor $g$ is common. After integrating the auxiliaries the logarithms **add**, so cumulants are needed only among copies of a single tree in each channel. Each channel coefficient will satisfy

```math
 |a|\le C s^{2-\delta_k}.
```

This implies $`|a|=o(s)`$ and $`n |a|^{21}=o(1)`$ since $`n=s^{-32+8\delta}`$. All powers below refer to $`s\to0`$ and there are only finitely many terms.

Start with the single-vertex tree and $`a=\beta/s^2=s^{2-\delta}`$. Its first term gives exactly $`\beta F_0`$ by (5). For each term of order $`2\le r\le20`$ use the reduction (6)–(8). The outer multiplier satisfies

```math
 |a|^r s^{L-2r}\le C s^{L-r\delta_k},\qquad L\ge2r.
```

Scalars independent of the visible word can be ignored. Nonleading errors therefore have planted $`L^2`$ norm at most $`O(s)`$, even after summing all such terms. For the leading trees there are three cases.

* For $`q=l=0`$ the coefficient is $`O(s^{2j+2-r\delta_k})`$ since $`L=2j+2`$. When $`j\ge16`$, the whole term is uniformly $`o(1)`$ on the good set by the $`O(n)`$ tree bound. Otherwise $`j\gt k`$ by (8). At stage $j$ sum these coefficients for each tree and subtract them using its own channel (5), dividing by $`s^{2j}`$. The resulting coefficient obeys the promised bound since $`r\delta_k\le\delta_j`$. There is no same-size feedback.
* For $`q=0`$ and $`l\ge1`$, the degree $`L_{\rm live}=L-2l`$ leaves a coefficient of order at most $`s^{L_{\rm live}}`$. Add its negative using the field channel following (4).
* For $`q\ge1`$, we have $`l\ge1`$. Each homogeneous term after the negative shift described above has degree $`D=L+4q-2l+4t`$ and multiplier bounded by
```math
 C s^{L-r\delta_k}\beta^{q+t}=C s^{D+2l-r\delta_k-(q+t)\delta}.
```
  Here $`q+t\le rk\le300`$ and $`r\delta_k+300\delta\lt 1`$. This is again affordable.

Only the first case creates more quadratic channels. All newly generated trees have one ordered four-slot tensor at each vertex and therefore fit the same construction with a fresh choice of anchors. In the affordable cases the polynomial extension need only agree on the cube. Its complex bound was checked above. All coefficients are deterministic given the symbolic contraction patterns and $n$. No choices of the signs of the visible word enter the design.

## From second moments to normalized laws

Some care is needed before exponentiating an error small in second moment. Write $`D_g(x)`$ for the sum of the nonleading errors from all applications of (6), **including** their outer multipliers. It is a polynomial of bounded degree in $g$. We have just shown, uniformly for fixed sign words $x$,

```math
 \mathbb E_{g'} D_{g'+\mu_x}(x)^2\le C s^2. \qquad (9)
```

On the complex disorder neighborhood of $`\mathcal B`$ we also have $`|D_g(x)|\le C n s`$. To see this, take the **difference** of the full formal cumulants with their multipliers and the extracted scalars and tree terms. The full cumulants have the complex bounds of (4) before multiplying by $`a^r`$. Each extracted scalar or tree is bounded by $`C n`$ before applying its outer multiplier by (6)–(7) and the tree estimates. The bound on the difference avoids assuming a deterministic injective estimate for arbitrary graphs with cycles. These are polynomial identities in $g$ for each fixed sign word, so they hold at complex disorder as well.

For $`Y(g)=D_g(x)/s`$ this implies a constant Hessian operator norm throughout the real convex set $`\mathcal B`$ by Cauchy's second derivative estimate on a complex line of radius $`\sqrt n`$ in each real unit direction. Under the shifted Gaussian in (2),

```math
 \mathbb E \|\nabla_g Y\|^2\le (\deg_g Y)\mathbb E Y^2=O(1).
```

Indeed in the orthonormal Gaussian Hermite basis, differentiating in coordinate $i$ lowers its index $`m_i`$ with coefficient $`\sqrt{m_i}`$, so each squared coefficient is counted with its total degree. This argument uses the translated variable $`g'`$ and a fixed upper degree.

Take the subset of $`\mathcal B`$ where $`|Y|+\|\nabla_g Y\|\le C_0`$ for a sufficiently large constant. It has shifted Gaussian probability at least one half by (9) and Markov. Let $`d_0(g)`$ be distance to this subset. Standard Gaussian concentration for the 1-Lipschitz distance gives $`\Pr\{d_0\gt u\}\le C e^{-c u^2}`$ uniformly in $`x,n`$. For $`g\in\mathcal B`$, Taylor's formula on the segment to a nearest good point gives $`|Y(g)|\le C(1+d_0(g)^2)`$. Consequently

```math
 \sup_x\mathbb E_{g'}\left[{\bf1}_{g'+\mu_x\in\mathcal B}\,  \left|e^{D_{g'+\mu_x}(x)}-1\right|\right]=O(s),
```

using $`|e^u-1|\le|u|e^{|u|}`$ and the distance tail. Applying (2), then Markov and the concentration of $`\sum_x B_g(x)`$, gives $`\mathbb E_{P_0}|e^{D_g(X)}-1|=o_{\Pr}(1)`$ over the original disorder. This controls the positive tail after reweighting, as required for a probability approximation.

Let $`\widetilde P`$ be the visible marginal obtained by multiplying the positive auxiliary channels relative to $U$ and normalizing. Its visible log weight equals $`\beta F_0(x)+D_g(x)+o(1)`$ up to a word-independent constant on $`\mathcal B`$. All remaining errors are uniform. The last expectation thus gives $`\mathrm{TV}(\widetilde P,P_0)=o_{\Pr}(1)`$ by division by the mean multiplier. The initial reduction from $P$ to $`P_0`$ preserves this conclusion.

## A finite list with vanishing spectral widths

Given all auxiliary values in the joint law, the component is proportional to $`\exp(h^\top x+x^\top J x/2)`$. Since there are only constantly many channels with fixed support radii, $`\|h\|\le C s\sqrt n`$ and $`\|J\|_{\rm op}=o(s)`$. A diagonal shift therefore gives $`0\preceq J\preceq I/2`$ for all large $n$, uniformly over the conditioned values. Subtracting the diagonal before centering the score instead changes its operator norm by at most a factor two.

For clarity the normalized density relative to $U$ of each such component $Q$ has second moment at most $`\exp(C n s^2)`$. Drop the constant diagonal, so the normalizing expectation is at least one by Jensen. The linear part has log exponential moment $`O(ns^2)`$ at any fixed argument by the sign bound. For the quadratic part, split the coordinates independently and fairly into $`S,S^c`$ and pad by zeros. Then $`x^\top Jx=4\mathbb E_S x_S^\top Jx_{S^c}`$. Jensen and the conditional sign bound given $`S,x_{S^c}`$ cost $`O(n\|J\|_{\rm op}^2)`$ at any fixed argument. Combine by Cauchy–Schwarz.

Sample $`M=\lceil256\exp(C n s^2)\rceil`$ auxiliary tuples independently from their joint marginal, using the corresponding conditional laws as an equal-weight list. The empirical density variance argument in `cd862268d` (7) gives expected TV at most $`1/32`$ to $`\widetilde P`$. A fixed list thus exists at the required tolerance with high probability, proving (1). All auxiliary values are built into the list. No chosen continuous quantity is supplied at sampling time.

## Boundary, prior comparison and verification

[Eldan, Koehler and Zeitouni, Theorem 1](https://arxiv.org/pdf/2007.08200v2#page=4) gives a dimension-independent Poincaré inequality under the stated spectral condition. It controls fluctuations about a component's own mean. It does not locate the center of the target energy in that component. By (1) and HASH3 the stronger uniform center estimate (6) there cannot extend to this spectral class at the needed $`o(n\beta)`$ scale. Otherwise the same variance and halfspace proof would contradict (1). The common comparison concerns private label bits, with identical target, precision, TV and graph choice except for the norm restriction. A short sampler description or efficient computation is a different resource.

The Gaussian connected diagram identity and the ordinary sign moment estimate are standard inputs. The [positive quartic decomposition in Theorem 3.1](https://arxiv.org/pdf/2412.12720#page=12) uses squared quadratic terms and a positivity hypothesis discussed at `cd862268d`. The lift here uses signed ordered tensors and yields ordinary quadratic scores at fixed auxiliaries. [The cubic precision construction](j20-depend-spin-information.md) uses a matrix polynomial whose square is already quadratic in the visible spins. Its quartic counterpart would exceed visible degree two. The extra argument here is the two-anchor correction order (8) with a planted remainder transfer (9). Literature priority remains open.

As a failure test take a three-vertex path with both anchors at the first vertex. In two copies join corresponding non-anchor external slots on the last two vertices across the copies. Pair the last two tensor vertices in each with their corresponding vertices in the other copy. The strand count is leading with $`q=l=0`$, and only two live vertices remain. This violates (8) for the bad anchor choice. In contrast, on a four-vertex star with anchors on two different leaves, trimming the third leaf by corresponding pairings yields a leading tree on six vertices as required.

[Python](j20-depend-quartic-spectral-pairs.py) independently identifies equal slot indices and counts free strands and live edges in 13551 cases, including all connected external pairings with all cross-copy tensor pairings and mean insertions for $`(k,r)=(1,2),(1,3),(2,2)`$, plus 6000 seeded larger cases and the star. It checks 296 leading outcomes with planted loss, the adverse path separately and 285 power comparisons. [Lean](j20-depend-quartic-spectral-pairs.lean) at trust zero with standard axioms verifies the leading implication from the strand bounds, the trimming inequality, the shift slack, propagation of the exponent loss and the strict exponent gain. The graph premises, analytic expansion, Gaussian estimates and full conclusion are hand proofs. Independent review should stress the change of Wick order, the single-strand requirement for (8) and exponentiation of (9). No optimality claim or unrestricted lower bound is made.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20b/j20-depend-quartic-spectral-pairs.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-quartic-spectral-pairs.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
