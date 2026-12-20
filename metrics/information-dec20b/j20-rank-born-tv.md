# Two classical states versus a complex Born train at fixed error

RANK · `j20-rank-born-tv` · 20 December 2026 · start `72f3efdbedb`. Candidate hand proof, independent review and priority open. No geometric premise from [the coordinator's exact construction](j20-bertini.md) `3f8957f58` is needed.

## Statement

There is one consistent, full-support binary source whose length-$`N`$ laws $`P_N`$ have nonnegative tensor train width at most two in their given order, with fixed dyadic entries and a public time schedule. For **every fixed** positive integer $W$ there are $`c_W\gt0`$ and $`N_W`$ such that for all $`N\ge N_W`$,

```math
 \begin{aligned}
 \inf_{Q\ \mathrm{in\ the\ given\ order}}\mathrm{TV}(P_N,Q)
 &\ge 1-\exp(-c_W N),\\[0pt]
 \inf_{Q\ \mathrm{in\ any\ order}}\mathrm{TV}(P_N,Q)
 &\ge 1-\exp(-c_W\sqrt N).
 \end{aligned}
 \qquad (1)
```

Here $`Q(w)=|A(w)|^2`$ is a normalized probability law, where $A$ is **one** complex open-boundary tensor train of bond dimensions at most $W$. The second infimum also allows the proposal to choose a permutation of the sites, with the law compared on the same labelled variables. All tensors and phases may change with the horizon. Precision and computation are unrestricted. Thus every fixed whole-word TV tolerance below one requires diverging complex Born width. Width one on the nonnegative side would just give a product law and has an exact width-one Born realization.

**External baseline.** [Glasser, Sweke, Pancotti, Eisert and Cirac, NeurIPS 2019, extended v2, `2 and Table 1](https://arxiv.org/pdf/1907.03741v2#page=4) define these ranks. [Proposition 3, Table 3 and Proposition 5](https://arxiv.org/pdf/1907.03741v2#page=7) compare exact tensor representations. Proposition 5 has nonnegative width two and growing **real** Born rank. The three starred entries compare complex Born rank to nonnegative width and real and complex purification ranks. The [end of `4](https://arxiv.org/pdf/1907.03741v2#page=8) asks what happens for approximation, without prescribing TV. In the convention here the left side in (1) is a distance of probability laws, with no requirement to approximate a supplied amplitude. The exact nonnegative train also gives real and complex locally purified width at most two by recording the classical path in local flags. These widths equal two for large $N$, since a width-one train or purification is a product and the first block already has dependent outputs. Thus (1) supplies a fixed-TV version of all three comparisons. It does not address a general algorithm for choosing phases.

**Prior exposure.** I knew the coordinator's exact three-product example and the warning about tracing future outputs. The first test was whether independent copies amplify a scalar obstruction despite matrix-valued phases. The norm-preserving control below makes the direct vector argument fail on that family. I then predicted that a classical transition with irreversible loss of a hidden weight would defeat terminal-vector amplitudes. The rank selection, inverse test, repetition schedule and arbitrary-order test were registered in stages before their checks.

## A block with one decaying probability

Take $m$ independent fair bits $`x_1,\ldots,x_m`$ and a terminal bit $Y$, with

```math
 \Pr(Y=1\mid x)=2^{-1-|x|},\qquad |x|=\sum_i x_i .
 \qquad (2)
```

Denote this block by $`B_m`$. Start alive with probability $`1/2`$, otherwise dead. At a fair zero do nothing, and at a fair one let a live state survive with probability $`1/2`$. Death is absorbing until the terminal bit, which reports aliveness and resets to the initial distribution. The joint emission and update uses just two states. There is no persistent randomness outside them.

In fact for a single block every bipartition has nonnegative rank at most two. Put $Y$ on the right. The left bits determine only a survival probability, so send a live or dead indicator to the right and run the other bits. Such a matrix also has a complex amplitude of rank at most two by taking the square roots of the two nonnegative products as real and imaginary parts. Our lower bound will require the **same** amplitude at successive cuts.

Allow an enlarged competitor on one block. In site order, start with a complex column, update by one linear map for each symbol at each step and assign squared Euclidean norm of the final column to the word. Every intermediate space and the terminal space have dimension at most $W$. Call this a terminal-vector representation. It includes scalar Born trains. All maps are unconstrained, apart from the required final probabilities. In particular they need not be stochastic or isometric.

**Block lemma.** For
```math
 K=W^2+1,\qquad m\ge 2K^W ,
 \qquad (3)
```
there is no exact terminal-vector representation of $`B_m`$ in any ordering of its sites.

Fix $`Y=0`$ wherever it occurs. Absorb its fixed map into a neighbor, initial vector or terminal readout. The remaining array of squared norms is
```math
 2^{-m}(1-2^{-1-|x|}) .
 \qquad (4)
```
Fixing a site of an ordered train uses no extra bond, and the symmetry in $x$ allows any order of these remaining sites. Reserve the last bit of $x$ for two different terminal tests.

### A row of invertible choices inside arbitrary singular maps

For a consecutive interval $I$ of the first $`m-1`$ sites, let $`r(I)`$ be the **minimum** rank over all words on that interval of the corresponding product from its incoming to its outgoing space. Then
```math
 1\le r(I)\le W,\qquad I\subseteq J\ \Longrightarrow\ r(J)\le r(I).
```
Indeed a zero product contradicts positivity in (4), and a minimizing word extends to any larger interval.

Use $`2K^W-1`$ of these consecutive sites. An interval of length $`2K^d-1`$ for $`d\ge1`$ has $K$ consecutive children of length $`2K^{d-1}-1`$, separated by $`K-1`$ single sites. If any child has strictly larger minimum rank, descend to one such child. There cannot be $W$ strict increases. We therefore find a parent whose children all have its same minimum rank $r$.

In each child $i$ fix a word with product $`C_i`$ of rank $r$ and put $`S_i=\mathrm{im}\,C_i`$. If $`D_{i,b}`$ is the matrix for symbol $b$ at the separator after child $i$, both maps
```math
 F_{i,b}= C_{i+1}D_{i,b}\big|_{S_i}:S_i\longrightarrow S_{i+1}
 \qquad (b=0,1)
 \qquad (5)
```
are isomorphisms. Indeed $`C_{i+1} D_{i,b} C_i`$ has rank at least $r$ by inclusion in the parent, and at most $r$ by either end. This proves the assertion even if the original separators are singular. Fix all other bits outside this parent except the reserved last bit.

### One inverse would increase a bounded quantity forever

At the exit of child $i$ let $`V_i`$ be the real linear span of the projectors $`vv^*`$ of the columns reachable by varying the earlier separators. We use unnormalized projectors, meaning positive rank-one matrices, in orthonormal coordinates on $`S_i`$. This is a subspace of Hermitian matrices of dimension between one and $`r^2`$. By (5) the congruences
```math
 T_{i,b}(X)=F_{i,b}X F_{i,b}^*
```
map $`V_i`$ injectively into $`V_{i+1}`$. Dimensions cannot decrease. Among the $K$ spaces some consecutive pair has equal dimension. Fix this step, suppress $i$ on the maps, and write $`V,V'`$ for the two spaces. Both $`T_0,T_1`$ now take $V$ **onto** $`V'`$. The map
```math
 U=T_0 T_1^{-1}:V'\longrightarrow V'
 \qquad (6)
```
preserves positive semidefiniteness there, since it is congruence by $`F_0 F_1^{-1}`$. This is the property that a general stochastic transition need not have.

Fix the later separators as well. The two completions by the last bit give linear functionals $`p_0,p_1`$ on $`V'`$ of the form $`p_j(X)=\mathrm{Tr}(A_j X A_j^*)`$ for fixed continuation maps $`A_j`$. In particular these are nonnegative on **every** positive semidefinite member, reachable or otherwise. Set
```math
 L=2p_1-p_0,\qquad H=2(p_1-p_0),\qquad L-H=p_0 .
```
For each reachable projector $X$ before the chosen separator, let $k$ count all ones except the chosen separator and the reserved bit. By (4),
```math
 p_j(T_b X)=2^{-m}(1-2^{-1-k-b-j}),
 \qquad L(T_b X)=2^{-m},\qquad H(T_b X)=2^{-m-1-k-b}.
```
Thus $`L T_0=L T_1`$ and $`H T_0=2 H T_1`$ on a spanning set, hence on $V$. On $`V'`$ this gives $`LU=L`$ and $`HU=2H`$. Start at $`X'=T_1 X`$ for any such reachable $X$. It has $`H(X')\gt0`$. Iterating (6) keeps the matrix positive semidefinite, so
```math
 0\le p_0(U^j X')=L(X')-2^j H(X')
 \qquad(j\ge0).
 \qquad (7)
```
This is impossible. No implemented inverse, attainability of its images, uniform lower singular value or equality of the original hidden spaces is assumed. Only the linear identities are extended by span. This proves the block lemma.


## Amplification despite an unobserved future

For fixed $`m,W`$, the normalized terminal-vector class is compact in word probabilities. Pad the terminal coordinate to $W$ and view the entries as a complex tensor on the bits followed by this coordinate. The train constraint is equivalent to rank at most $W$ at every successive matricization. The forward implication is factorization at each bond. Conversely successively choose bases for the spans of the remaining suffix arrays indexed by prefixes. Each next bit slice of a basis array belongs to the next suffix span by linearity. Its coordinates are the entries of that bit map, and the last basis is read into the terminal space. This also proves sufficiency with zero entries. Thus the amplitude constraint is closed by minors inside the unit sphere. The probability map is continuous. There are finitely many orders.

For $m$ as in (3), the maximum affinity of $`B_m`$ with this enlarged compact class is therefore some $`\rho=\rho(m,W)\lt1`$, since equality of affinity requires equality of probability laws by Cauchy–Schwarz. This step uses no quantitative robustness of (7).

Consider a normalized scalar Born train on a sequence of such blocks. **Fix only a preceding history** of positive probability. This sets the incoming column. For each output $x$ of the current block write $`v_x`$ for the outgoing column. All future symbols together define a linear map $D$ from this space to the vector of future amplitudes. The conditional block probabilities are
```math
 \frac{\|Dv_x\|^2}{\sum_u\|Dv_u\|^2}
 =\frac{\|(D^*D)^{1/2}v_x\|^2}{\sum_u\|Dv_u\|^2}.
 \qquad (8)
```
The terminal dimension is at most $W$ including on singular support. Absorb the square root and the common normalization into the final map of the block. Thus each conditional law belongs to the compact class just excluded. A scalar obstruction alone would not justify this.

If the target contains $s$ independent consecutive copies, every conditional affinity there is at most $`\rho`$. Sum the global affinity $`\sum_w\sqrt{P(w)Q(w)}`$ backwards over successive blocks. Histories of zero common probability contribute zero, other blocks cost at most one, and the result is at most $`\rho^s`$. This works even with other independent blocks between the designated copies. Since overlap is bounded by affinity we get TV at least $`1-\rho^s`$.

### A single length schedule

At block index $`i\ge1`$, take $`m_i=1+v_2(i)`$, where $`v_2(i)`$ is the exponent of two in $i$. Use independent blocks $`B_{m_i}`$ and truncate the stream after $N$ letters. The first $J$ blocks cost $`2J+\sum_{j\ge1}\lfloor J/2^j\rfloor\le3J`$ sites. For each fixed $m$, at least $`J/2^m-1`$ of those blocks have $`m_i=m`$. Hence the required length in (3) has positive density for each fixed $W$, though the constant can be very small. Every unfinished final block has its natural prefix law. This gives the first line of (1).

### Allowing the proposal to permute all sites

For each of the $s$ chosen copies take the interval from its first to last site in the proposal order. Either there are at least $`\sqrt s`$ disjoint intervals or some cut splits at least $`\sqrt s`$ of the copies. Indeed repeatedly choose the smallest right endpoint and remove every remaining interval containing it. The chosen intervals are disjoint. A group removed together all cross the cut just before that endpoint since the sites are distinct and each interval has at least two sites.

In the disjoint case fix **all** variables except those of the selected disjoint copies. Their target conditional law is still their independent product for every exterior assignment. Fixing those symbols under the proposal leaves a scalar train of width at most $W$ in the induced order, after normalization on positive cells. Each selected copy is now consecutive, possibly internally permuted. Apply (8) and sum with the exterior affinity weights, of total at most one. The bound is $`\rho^{\sqrt s}`$. No variables of a tested copy were conditioned on. In particular this argument does not assume scalar amplification after conditioning both sides of each separate block.

In the crossing case, across this cut let $B$ be the matrix of square roots of the target probabilities and $A$ the proposal amplitude matrix. Both have Frobenius norm one. The target matrix is a tensor product up to row and column permutations. For every nontrivial split of a chosen copy, its square-root matrix has operator norm strictly below one. Indeed rank one would give independence, but $Y$ depends marginally on every input bit by (2). Take $`\sigma\lt1`$ to be the largest such norm over the finitely many nontrivial splits of $`B_m`$. All other factors have operator norm at most one. If $`A=\sum_i s_i u_i v_i^*`$ is a singular value decomposition, then
```math
 \sum_{l,r} B_{lr}|A_{lr}|
 \le \sum_i s_i |u_i|^\top B |v_i|
 \le \sqrt W\,\|B\|_{\mathrm{op}}
 \le \sqrt W\,\sigma^{\sqrt s}.
 \qquad (9)
```
The absolute values of vectors are entrywise. The first inequality is the triangle inequality and $`\sum_i s_i\le\sqrt W`$ by the paid cut rank and normalization. This avoids assuming the rank of $`|A|`$ is bounded. Combining the two cases proves the second line of (1).

## Why product weights and scalar slices were risky tests

For any three-term mixture of product laws on a block, write the probability as $`a(x)^2+b(x)^2+c(x)^2`$, with $`a,b,c`$ themselves products of real local factors. The matrix
```math
 F(x)=\begin{pmatrix} a+ib & c\\ -c & a-ib\end{pmatrix}
 \qquad\text{satisfies}\qquad F(x)^*F(x)=P(x)I .
```
Applying it to a two-component column costs width at most six through the block. Copy the column linearly into three summands, multiply each by its local factors and combine with the three fixed coefficient matrices. Consecutive such blocks preserve the product of probabilities as the squared terminal norm. This covers the [three-product control](j20-bertini.md#the-approximation-question-needs-a-different-family). It gives no scalar realization claim. The hidden stochastic transition in (2) allows a positive product **complement** in (4), which escapes this norm composition.

A global parity constraint is another caution. Conditioning a uniform binary string on even parity changes TV by one half, independently of length. Each bit conditioned on all others is deterministic. Multiplying affinities of such two-sided conditionals would give a false bound. Equations (8) and (9) do not use that operation.

## Verification and limits

This is a sufficiency test for an obstruction to one complex amplitude. It does not preclude efficient generation with locally discarded flags. The source itself uses two classical states. The proof gives no explicit lower growth rate of the approximate width as a function of $N$. The exponential decay in (1) is of the possible overlap at **fixed width**, with nonuniform constants. For exact representation the single-block length in (3) is explicit.

The source is consistent and time dependent. Input order matters for the simple upper bound. The lower bound covers all orders and also any model permitting contraction to a bounded-bond scalar open train with constant overhead at fixed width. No inference about an unbounded external random mixture of such trains is intended. The comparisons rely on [the exact rank definitions and approximation question](https://arxiv.org/pdf/1907.03741v2#page=7), together with the elementary steps above. No assumption about the validity of the earlier geometric candidate or about current priority enters the proof.

### Reproducible controls

[Lean](j20-rank-born-tv.lean) proves the rank-tree selection from its monotonicity and bounds, existence of an equal-dimension step, linear extension from a spanning set, and the contradiction in (6)–(7) for two bijections with the transported positivity and readout identities. The matrix constructions establishing these hypotheses, compactness, affinity bounds and schedule analysis are hand proofs. Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and trust zero with warnings as errors report only `propext`, `Classical.choice` and `Quot.sound`.

[Python](j20-rank-born-tv.py) checks 1,020 dyadic probability cells, 127 readout and failed classical inverse controls, 456 exact image-rank tests including singular separators and 64 norm-preserving products. For two three-site copies it checks all 720 permutations, 72 disjoint and 648 crossing. The crossing test uses the maximum split norm as an upper bound, since distinct splits can give different norms. The singular-value and 100 singular-future calculations are numerical controls. None searches over all phases.

```sh
python3.13 -B metrics/information-dec20b/j20-rank-born-tv.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-rank-born-tv.lean)
```
