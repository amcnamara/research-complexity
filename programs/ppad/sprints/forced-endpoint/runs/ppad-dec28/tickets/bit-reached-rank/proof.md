# Binary rank on a ternary transcript

**TENSOR · bit-reached-rank · sharing · candidate.** A single trit forces exponential binary rank even with arbitrary overlaps and with an arbitrary completion at the reached leaf. Several trits still force a linear depth price when their mixed terms agree up to scalars on a sufficiently large subspace. No partition into independently flippable Boolean blocks is needed.

Use the [ternary probe model](../bit-ternary-tests/proof.md#model-and-information-costs) at `a34a57f52c2a23aeea7aa1a7c23c9fe5da57fadd`. Write $`a=\log_2 3`$, $`\gamma=1-a/2\gt0`$. At the cut and mask specified below, $k$ is the matching size, $n$ is its active size and $`B_j`$ is the mixed coefficient matrix of probe $j$ over $`\mathbb F_3`$. Put $d$ equal to the least codimension of a subspace $`E\le\mathbb F_3^n`$ on which the restricted bilinear forms $`B_j|_{E\times E}`$ span at most one dimension. Then depth $t$ and binary bond $D$ obey

```math
(4+a)t+\log_2 D+\frac a2 d\ \ge\ \gamma k-a,\qquad k\ge r/12.
```

In particular $`d=0`$ for one probe, including an arbitrary nonsymmetric nonsingular mixed matrix. For polynomial $D$, if $`d\le(2/a-1-\varepsilon)k`$ for any fixed $`\varepsilon\gt0`$, then $`t=\Omega(r)=\Omega(N/\log N)`$. Equivalently, at sublinear depth a polynomial-bond representation must have $`d\ge(2/a-1)k-o(k)`$ at **every** cut and choice of maximum mask below. The threshold coefficient is about 0.262. There is no bound on the number of summands. Unrestricted linear depth remains open.

## Inputs and information

Use the [fixed graph construction and order of quantifiers](../bit-ternary-tests/proof.md#a-fixed-graph-and-an-adaptive-cut) from the same revision, with the [promised path](../bit-paired-features/proof.md#the-promised-family) at `7aba5625771b07e55519937953414764a0e50065`. All logarithms of costs are base two.

* A vertex has $m$ bits. Each of the $`2m`$ records has two sorted names and four truth bits, so $`N=2m(2\lceil\log m\rceil+4)`$. Ignored inputs are allowed. Fix the names for free before the representation is chosen. Take the largest multiple $r$ of twelve with $`49r+2\le m`$ for sufficiently large $m$. The graph has $`b\le24r`$ edges on the data sites, with an edge between every pair of disjoint quarters. The union of 24 permutations suffices since $`3^r(3/4)^{6r}\lt1`$ bounds the chance of a missed pair. Delete loops and repeats.
* On tags 00, 01, 10, 11 the successor tags are 01, 10, 00, 00 and predecessor tags 00, 00, 01, 00. The payload has data $u$, checks $c$, feedback $h$ of lengths $`r,b,b`$, then zero padding. Successor data table $i$ is $`(0,x_i,1,0)`$, checks are zero and feedback is $`c_e\land\neg h_e`$. Predecessor payload is $`(0,G(u),h)`$ with $`G_e(u)=z_e(u_i\oplus u_j)`$ for $`e=ij`$. Both printed copies of a mask bit lie in one record. A mutual tail has zero data and padding and $`h_e=c_e\land\neg h_e`$, so $`c=h=0`$. The only mutual edges are from zero to blank tag 01 and, precisely if $`G(x)=0`$, from there to tag 10 with data $x$. All other vertices are isolated. Thus every parameter assignment is promised, and the forced bit is $`[G(x)=0]`$ under the [program conventions](../../../../../../CONTROL.md).
* Probe $j$ reveals only one complete sum modulo three of $`p_j`$ arbitrary ternary functions of pairs of records. The pairs, functions and stopping rule can depend on all earlier trits. Repetitions count. A path costs $`\sum_j p_j`$ summand evaluations and at most as many ternary additions. A summand can be specified by two addresses and 256 trits on fixed names. There are at most $`(3^t-1)/2`$ internal nodes and $`3^t`$ leaves, with $`\lceil at\rceil`$ bits sufficient for the leaf index. Control storage and computation on past responses are unrestricted. Individual summands and partial sums are hidden.
* Each leaf can choose its own binary tree using all raw bits once. Tensors use $`\mathbb F_2`$ and the bit must be exact on every promised input reaching that leaf. At a tree edge, contracting the two sides gives rank at most the bond dimension. For a sum of networks on that same tree use the sum of bond dimensions there. Take $D$ to be the maximum over edges and leaves. One dense tree costs $`O(ND^3+N\log(ND))`$ bits including the tree and labels. There is no randomness or error.

## Restriction after choosing the transcript

Follow the all-zero parameter input through $`\ell\le t`$ probes. Now take its tree. Following a child with the most data bits until the count first drops to at most $`2r/3`$ cuts off at least $`r/3`$. A maximal crossing matching has $`k\ge r/12`$ edges, since otherwise both sides retain an unmatched quarter. Keep only this matching's masks and data as variables. Write $x,y$ for the words on its two sides. Correctness now means equality on the active sites.

Each record involves at most one binary parameter. By Boolean interpolation, each probe sum minus its recorded answer is a ternary polynomial $`Q_j(z,x,y)`$ of degree at most two. Adaptation is frozen on this path, so

```math
P(z,x,y)=\prod_{j=1}^{\ell}(1-Q_j(z,x,y)^2)
```

indicates exactly this transcript. Repeat the [maximum-mask argument](../bit-ternary-tests/proof.md#the-heavy-mask-survives). Choose a mask of largest weight $n$ admitting some word $w$ with $`P(z,w,w)=1`$. At each active site vary the two data bits together relative to $w$. At each inactive site vary only its mask. These are affine substitutions from a Boolean cube of dimension $k$. The resulting function of degree at most $`4\ell`$ is one at zero. Its support has size at least $`2^{k-4\ell}`$ since a highest-degree multilinear monomial with nonzero coefficient keeps that coefficient after fixing any values outside it. Every surviving input keeps the mask by maximality.

Pin all mask copies and inactive data, on whichever sides they occur. On the active words there is a set $`S\subseteq\{0,1\}^n`$ of reached diagonals of size at least $`2^{k-4\ell}`$. Write $`V=\mathbb F_3^n`$ and extend the restricted equations to $V$ via their polynomials. They have the form

```math
Q_j(x,y)=f_j(x)+g_j(y)+B_j(x,y).
```

From here onward even arbitrary pure functions $`f_j,g_j`$ will do. Let $R$ be **any** binary matrix on $`S\times S`$ satisfying $`R(x,y)=[x=y]`$ whenever $`Q(x,y)=0`$. The actual leaf restricted to these arguments gives one such matrix of rank at most $D$.

## A label for each diagonal word

Let $`U\le V`$ have codimension $c$ and satisfy $`B_j(U,U)=0`$ for every $j$. Choose one anchor $w$ per coset. Label $`x\in S`$ by its coset and $`Q(x,w)`$. The anchor need not be Boolean. When $x,y$ have the same label, $`x-y,y-w\in U`$, hence

```math
Q_j(x,y)-Q_j(y,y)
 = Q_j(x,w)-Q_j(y,w)+B_j(x-y,y-w)=0 .
```

Since $y$ is a reached diagonal, the crossed entry is reached too. The entrywise product of $R$ with binary equality of labels is the identity. Equality of labels is a sum of one rank-one indicator per occupied label. Expanding both factorizations therefore gives

```math
2^{k-4\ell}\le |S|\le \#\{\text{occupied labels}\}\,\mathrm{rank}_2(R)
                    \le 3^{c+\ell}\mathrm{rank}_2(R).
```

Only the labels are counted. Their coordinates are never supplied to the controller or the leaf. This pays for every completion without bounding the binary rank of the transcript indicator. In particular $`(4+a)t+\log D\ge k-ac`$, a linear bound for polynomial $D$ whenever $`c\le(1/a-\varepsilon)k`$.

Even many full-rank forms can meet the last condition. On $`n=2s`$ coordinates take block matrices $`\left(\begin{smallmatrix}0&P_j\\ H_j&J_j\end{smallmatrix}\right)`$ with $`P_j,H_j`$ invertible and $`J_j`$ arbitrary. They are nonsingular and vanish on both copies of the first $s$ coordinates. Simultaneous congruence by any invertible matrix preserves this fact on the transformed subspace. The forms can be independent. Each needs a row or column cover of size at least $n$ by rank. The [sum of ranks and cover prices](../bit-ternary-tests/tests.md#sparse-probes) can both be vacuous here.

## One bilinear form

**Lemma.** For any bilinear form $B$ on an $m'$-dimensional space over $`\mathbb F_3`$, and any integer $`h\ge0`$ with $`2h\lt m'`$, there is a totally isotropic subspace of dimension at least $h$. This means $`B(u,v)=0`$ for all ordered pairs of vectors in it.

Induct on $h$, with zero immediate. We either find the desired subspace directly or construct $`0\ne W\le K`$ such that $`B(W,K)=B(K,W)=0`$ and $`\mathrm{codim}\, K\le\dim W`$.

If the right radical $`W=\{u:B(v,u)=0\ \forall v\}`$ is nonzero, impose $`B(W,v)=0`$ to define $K$. This uses at most $`\dim W`$ equations and $`W\le K`$.

Otherwise the map $`u\mapsto B(-,u)`$ is a linear isomorphism onto the dual. Take the [asymmetry of the form, equation (4.1) in Szechtman](https://arxiv.org/pdf/1311.0565v4#page=6), the linear map $T$ with $`B(u,v)=B(v,Tu)`$. Applying this twice gives $`B(Tu,Tv)=B(u,v)`$. The $h$ homogeneous quadratics

```math
B(x,T^i x)=0,\qquad 1\le i\le h
```

have a nonzero simultaneous solution by Chevalley–Warning. Indeed the joint zero indicator has degree at most $`4h\lt2m'`$. Every monomial has some exponent zero or one, so its sum over the space vanishes modulo three. The origin is a solution and cannot be the only one.

Put $`W=\mathrm{span}(x,Tx,\ldots,T^{h-1}x)`$. For a pair of generators cancel common powers by the isometry. For $`B(x,x)`$ use $`B(x,Tx)`$, and for $`B(T^i x,x)`$ use $`B(x,T^{i+1}x)`$. The chosen equations therefore make $W$ totally isotropic. If its dimension is smaller than $h$, the first dependence among successive powers gives $`TW\subseteq W`$. Set $`K=\{v:B(v,W)=0\}`$. The asymmetry then gives $`B(W,K)=0`$ too.

In either construction, if $`w=\dim W\ge h`$ we are done. Otherwise take a complement of $W$ inside $K$. It has dimension at least $`m'-2w\gt2(h-w)`$. Apply induction to the restriction there and add $W$ directly. Both cross terms vanish. This proves the lemma.

Apply it to a generator of the restricted span on $E$, taking the zero form if necessary. There is a common totally isotropic $`U\le E`$ with dimension at least $`(n-d)/2-1`$, also valid for $`E=0`$. Thus $`c\le(n+d)/2+1`$. The claimed inequality follows from the label bound and $`n\le k`$. For an explicit sufficient condition for small $d$, if $`B_j=\lambda_j B+L_j`$ and the joint left kernel of the residual forms $`L_j`$ has codimension $s$, then $`d\le s`$. The same holds with right kernels.

## Verification and attribution

[Isotropy.lean](Isotropy.lean) proves `commonZero`, `gain`, `cosetRank` and `sharedRank`. It uses [Mathlib's finite-field zero count](https://github.com/leanprover-community/mathlib4/blob/c44e0c8ee63ca166450922a373c7409c5d26b00b/Mathlib/FieldTheory/ChevalleyWarning.lean#L162), constructs the subspace, and factors the identity using the actual column rank of an arbitrary completed binary matrix. The last theorem assumes the mixed-difference law, a scalar presentation on the chosen $E$, reached diagonals and exactness on reached entries. The graph reduction, substitutions, network contraction, these hypotheses for the probes and the real logarithmic estimates are hand arguments. See also the [parent's support verification](../bit-ternary-tests/Support.lean).

Replay from the checkout with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` installed in the sibling math project.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-reached-rank
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Isotropy.lean")
```

The four axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. This is producer verification. Priority and independent review remain open.

The rank multiplication step is the familiar same-field complement bound, as in [Lubetzky and Stav, Claim 2.5](https://arxiv.org/pdf/0806.1919v1#page=9). Here one needs a binary filter supported on the ternary transcript and meeting its diagonal. The coset construction supplies this filter using the asymmetry argument above. The [journal version of Szechtman's work](https://doi.org/10.1016/j.laa.2013.11.010) concerns classification. We use the definition from the linked preprint and derive the dimension estimate here.
