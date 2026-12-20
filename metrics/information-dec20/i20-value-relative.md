# A fixed fractional price increase still requires unbounded support

**VALUE · i20-value-relative · 20 December 2026 · seat 3.** Starting at `02e1ef611`. There exists a fixed $`\gamma\gt0`$ with the following property. For every positive integer $k$ there is a finite announced-pair experiment, with constant observation and baseline, whose operational price $R$ at TV $`2/5`$ is positive and for which **even price $`(1+\gamma)R`$ cannot suffice with $k$ shared branches**, allowing arbitrarily small rate and TV slack. This allows complete redesign of all one-site channels and the joint decoder.

Use [the criterion (1)](i20-value-subsets.md) of `028c60768`, [checked](i20-check-subsets.md) at `445f7a961`. One fixed-length message precedes any announced pair, private coins and independent shared bits are unlimited, and only the selected positions receive alternatives. Compare with independent specified rows on those positions, in TV after all randomization and worst over words and pairs. Off-pair outputs are constant. For every full-support prior the criterion permits an input-independent lottery on channels $`P(U\mid X)`$. Each branch pays $`I(X;U)`$ at that prior. The joint decoder takes two independent records given their two states and branch. TV is imposed in every state pair **after mixing**. Only the support of this shared lottery is restricted in the comparison.

The [prefix comparator](i20-value-relative-prefix.md) `25b245b5c` gives one branch at a vanishing fractional increase on `7e73cddd3`. It also handles zero price generally. The [bounded row support result](i20-value-slack-lists.md) `5a91e0659` allows a fixed extra TV. Here the tolerance stays unchanged and the positive prices can approach zero. The construction uses many incomparable labels. At vanishing information the allowed pairs of labels are forced close to a sparse graph. One branch per edge allows weakly informative samples for both endpoints. With boundedly many branches, the two independent records cannot both predict the selected endpoints very often.

## Graph and desired tag frequencies

Fix a prime $`q\gt10^{12}`$ and set

```math
\delta=1/(2q),\qquad w=\delta/1000,\qquad d=w/10^5,
\qquad \gamma=w/1000,\qquad p=\sqrt{3/5}.
```

There are $`n=2q^{a+1}`$ vertex tags where the integer $a$ will be large. Take two copies of $`\mathbb F_q^a\times\mathbb F_q`$. Join left $`(x,b)`$ to right $`(y,c)`$ when $`x\cdot y=b+c`$. The symmetric adjacency matrix $G$ has degree $`D=q^a=\delta n`$. For every nonnegative vector $l$ on the vertices,

```math
l^\top G l\le \delta\left(\sum_i l_i\right)^2+\sqrt D\sum_i l_i^2 . \qquad (1)
```

Indeed distinct left vertices with different $x$ have $`D/q`$ common neighbors and those with the same $x$ have none. On vectors orthogonal to constants the product of the left-right block and its transpose has quadratic form at most $D$ times squared norm, by subtracting $`D/q`$ times the sum of squared group sums at fixed $x$. Apply Cauchy to the centered parts. The constant parts contribute $`2D(\sum_{\rm left}l_i)(\sum_{\rm right}l_i)/(n/2)`$, as required.

Add one filler tag $0$. Call the vertices and filler the core $B$. Add a disjoint set $J$ of $T$ dummy tags specified below. Let $r$ give each vertex $`w/n`$, the filler $`1-w-d`$, and each dummy $`d/T`$. Define the symmetric probability matrix $`Q^*`$ by

```math
Q^*_{ij}=\begin{cases}
r_i r_j & i\in J\ \text{or}\ j\in J,\\[0pt]
(1-d)r_0 & i=j=0,\\[0pt]
(1-d)w G_{ij}/(nD) & i,j\ \text{vertices},\\[0pt]
0 & \text{otherwise}.
\end{cases}
```

Its marginals are $r$. The total vertex edge mass is $`(1-d)w`$.

## Target rows

A state consists of a class and one valid subset of $`[N]`$ for each tag. Within each class the sizes of the subsets are fixed and **every** choice of sets occurs. An alternative letter names a tag and a member of its valid subset. In a class with valid fractions $`f_i`$, use tag masses

```math
a_i=r_i f_i L_i,\qquad \sum_i a_i=1,
```

and the uniform valid member given the tag. We first specify limiting fractions. A class-independent decoder with tag pair distribution $Q$ and independent uniform members of $`[N]`$ has overlap, for classes with parameters $`f,L`$ and $`f',L'`$,

```math
\sum_{i,j} f_i f'_j\min\{Q_{ij},r_i r_j L_i L'_j\}. \qquad (2)
```

The same expression upper bounds average overlap for any state-independent member selection with tag law $Q$, by averaging over independent uniform sets. Indeed each tag cell contributes at most its target mass and at most the actual probability of two valid names. This bound also applies in a vanishing-information limit below.

Set $`L_i=2/\sqrt{w\delta}`$ on vertices. On dummies choose values in $`(.98,1.11)`$. Fill the remaining target mass by choosing $`L_0`$. All limiting $`f_i`$ will lie in $`(.76,.79)`$, so $`L_0\gt1.15`$ since $`w L_i=2/\sqrt{1000}`$ on the vertices. Thus at $`Q^*`$ every positive cell of (2) has strict room under its target cap except possibly dummy pairs. Use $`L_i=1.1`$ on dummies except where explicitly changed.

### Ordinary and sign classes

The ordinary class has all $`f_i=p`$. For each $`j\in J`$ include both sign classes

```math
f=p(\mathbf1\pm 10^{-3}(e_j-r_j\mathbf1)).
```

Here $`e_j`$ is the coordinate vector. All pairs among these classes have overlap $`p^2`$ at $`Q^*`$, since $`Q^*(e_j-r_j\mathbf1)=0`$. Conversely, for any symmetric probability matrix $Q$ meeting (2) at level $`p^2`$ throughout, dropping the caps and testing the two signs against ordinary gives $`(Q\mathbf1)_j=r_j`$. Then testing sign against sign gives $`Q_{ij}=r_i r_j`$ on $`J\times J`$.

### Main controls and a clipping identity

For each $`i\in B`$ put

```math
v_i=e_i-\frac{r_i}{1-d}\mathbf1_B,\qquad
M_{ij}=v_i^\top Q^* v_j .
```

In particular $`\sum_{i\in B} v_i=0`$ and $`r^\top v_i=0`$. The matrix $M$ depends only on the core block. We use dummy values $`\ell_s\in(.98,1.02)`$ with

```math
K_{st}=(1-\ell_s\ell_t)_+,\qquad
a_*=\mathbf1/T,\qquad K_0=a_*^\top K a_* .
```

For sufficiently small $`\alpha\gt0`$ there are positive probability vectors $`b_i`$ on $J$, as close to $`a_*`$ as desired, satisfying

```math
b_i^\top K b_j=K_0+\frac{\alpha^2}{d^2}M_{ij}. \qquad (3)
```

To see this, use the signed-block construction from [`710e73824`](i20-value-branches.md#building-the-tag-table) with both signs available. Take one block per core index and seven pairs per block, so $`T=14|B|`$. Across the blocks in order take consecutive interleaved numbers $`.99\lt u_1\lt z_1\lt u_2\lt z_2\lt\cdots\lt1`$. Use lows $`\ell=u`$ and highs $`\ell=1/z`$. In each half-block restrict signed vectors to annihilate $`\mathbf1,\ell,K a_*`$. Both dimensions are at least four. Within the block the low-high matrix is invertible upper triangular, so the two allowed spaces have a nonzero pairing. A vector on either half has self-pairing zero by the first two constraints. Distinct blocks are orthogonal since cross rectangles are zero or $`1-\ell_s\ell_t`$. Scale the low and high vectors $`x_i,z'_i`$ in block $i$ to have pairing one. Taking $`y_i=x_i+\frac12\sum_j M_{ij} z'_j`$ gives $`y_i^\top K y_j=M_{ij}`$ by symmetry. Now take $`b_i=a_*+(\alpha/d)y_i`$. This proves (3).

Write $`c=(1-d^2 K_0)^{-1/2}`$. For each core index $i$ use **all permutations** of the following dummy entries, permuting both parameters together. Set

```math
f_j=pc(1+\alpha v_i(j))\quad(j\in B),\qquad
f_s=pcT b_i(s),\quad L_s=\ell_s\quad(s\in J).
```

Choose $`\alpha`$ small enough to keep all fractions in the stated interval. At $`Q^*`$ the overlap with ordinary or a sign class is $`p^2 c`$. For main controls $i,j$, before clipping the overlap is $`p^2 c^2(1+\alpha^2 M_{ij})`$. The dummy pair subtraction is $`p^2 c^2 d^2 b_i^\top K b_j`$. Thus (3) gives overlap exactly $`p^2`$, unchanged by either permutation.

### What every limiting center must satisfy

For any symmetric $Q$ meeting all the inequalities (2) at level $`p^2`$, the dummy block has already been fixed. In a main pair drop all clipping except on dummy pairs. Average the two permutations independently, even for the same index. The subtraction is unchanged and the mean fraction vectors are $`pc(\mathbf1+\alpha v_i)`$. Subtracting the equality at $`Q^*`$ gives

```math
\alpha(v_i+v_j)^\top Q\mathbf1+\alpha^2 v_i^\top (Q-Q^*)v_j\ge0 .
```

Summing over all $i,j$ gives zero, so every inequality is tight. Summing over $j$ alone yields $`v_i^\top Q\mathbf1=0`$. This fixes the remaining marginals to $r$ and gives $`v_i^\top(Q-Q^*)v_j=0`$.

Write $H$ for the difference of the core blocks. Its total is zero and the sum of the absolute values of its row sums is at most $`2d`$ by the fixed marginals and the dummy mass. Expanding the last bilinear equality gives

```math
H_{ij}=\frac{r_i(H\mathbf1)_j+r_j(H\mathbf1)_i}{1-d},
\qquad \sum_{i,j\in B}|H_{ij}|\le4d . \qquad (4)
```

## Finite experiments at positive prices

For a fixed graph take $`s\downarrow0`$, for instance reciprocals of integers. In ordinary states replace $p$ by

```math
p_s=p-s(1-.30w)+O(s^3)
```

using the same rounded fraction for every tag. In all other classes multiply all limiting fractions by $`1+\sqrt s`$ before rounding within $`s^3`$. Use one sufficiently large finite $N$ per experiment. Recompute $`L_0`$ by normalization. The room in the positive cells outside dummy pairs persists. The alternatives are now fixed finite tables. Measure information in **nats** for the proof, multiplying all wire prices by $`\ln2`$. Define

```math
B_s=\frac{s^2}{2p(1-p)} .
```

### An unrestricted lottery at every prior

Draw the ordered tags from $`Q^*`$. In each site record make one candidate for each distinct tag drawn. In nonordinary states, draw independent uniform members of $`[N]`$. In ordinary states, for each such tag independently choose a valid member with probability $`p_s+s/\sqrt h`$ where $h$ is the number of distinct tags drawn, either one or two. Sample uniformly within the indicated valid or invalid set. The decoder takes the first site's candidate for the first tag and the second site's candidate for the second tag.

Relative to independent uniform candidates the per-state divergence is zero or

```math
h\,D_{\rm Ber}(p_s+s/\sqrt h\Vert p_s)=B_s(1+o(1))
```

by Taylor expansion. The maximum of these two nonzero costs bounds the branch information under **every** prior, since mean divergence to a fixed proposal dominates information.

In two ordinary states the overlap equals the two-valid probability by strict cap room and uniform conditional sampling. This probability is

```math
p_s^2+2p_s s\,\mathbb E_{Q^*}(1/\sqrt h)+O(s^2),
\qquad
\mathbb E_{Q^*}(1/\sqrt h)\ge1-(1-1/\sqrt2)(w+2d)\gt1-.294w .
```

Here only a pair other than two fillers could need two candidates. The overlap exceeds $`p^2`$ for small enough $s$. With at least one nonordinary state the factor $`1+\sqrt s`$ on that side more than pays for any ordinary loss and rounding. Indeed (2) for uniform members has all limiting positive contributions multiplied by the two fraction factors, up to $`O(s^3)`$ with the graph fixed, since only dummy pairs can clip and the dummy multipliers $`L_s`$ stay fixed. The ordinary bias only increases valid probabilities. This proves $`R\ln2\le B_s(1+o(1))`$.

The price is positive for small $s$. A state-independent pair law on ordinary states has average probability $`p_s^2\lt3/5`$ of two valid names under independent uniform subsets. The zero-price observation in [`25b245b5c`](i20-value-relative-prefix.md) rules this out.

## A converse for bounded support

Fix $k$. Take a full-support prior giving ordinary states mass $`1-\gamma`$ and splitting the remainder equally over the other classes. Conditional on each class, take independent uniform valid subsets. We will rule out $k$ branches at cap $`(1+2\gamma)B_s`$ in nats and TV $`2/5+s^2`$ for all sufficiently small $s$ on a sufficiently large fixed graph. Suppose otherwise along a sequence tending to zero. Each branch decoder can be symmetrized by swapping the two records and reversing the answers with probability one half, by convexity and both orders of the guarantee.

Let $Q_s$ be the mixed tag law on two independent ordinary inputs. Pass to a limit $Q$. This limit satisfies (2) at level $`3/5`$ for **every** class pair. Indeed in each branch replace each record by an independent draw from its marginal under the full prior. The mean TV cost for a state conditional on a given class is $`O(s)`$ by Pinsker and the positive fixed prior mass of that class. Thus in average row TV one can replace the outputs by an input-independent law at cost $`O(s)`$. Its tag law tends to $Q$ by the ordinary comparison. Apply the upper bound in (2) and pass to the limit. In particular (4) holds. This step does not assume a bounded record alphabet or regularity within the state rows.

### How much can each record predict?

In a fixed branch, with two independent ordinary inputs, let $U$ be the first record. Write $`\rho_i(U)`$ for the conditional chance its announced answer has tag $i$. The other site has the same rule by symmetry. We show, averaging also over branches,

```math
A_s=\mathbb E\sum_i\rho_i(U)^2\le1-.65w+o(1). \qquad (5)
```

First retain vertex-edge outputs by symmetric thinning depending only on the two tags, so their mixed masses are the entrywise minimum of $Q_s$ and the vertex block of $`Q^*`$. The retained probability is at least $`(1-d)w-4d-o(1)`$ by (4), and the first tag is a vertex with probability $`w+o(1)`$. This retention is for analysis.

In each branch make a list at each record of the vertices whose conditional probability of being the site's retained tag is at least $`\tau=1/1000`$. Let $l_i$ be the probability of listing vertex $i$ there. With $`t_0`$ the branch retention probability and $`\lambda\gt0`$ its lottery weight,

```math
\sum_i l_i\le t_0/\tau,\qquad l_i\le w/(n\lambda\tau) .
```

Delete retained pairs where both tags were on their respective lists. The two lists are independent given the branch. Such a pair needs an edge between the lists, so its probability is at most (1). Using the two displayed bounds and summing with the branch weights, the deletion costs at most

```math
\frac{\delta}{\tau^2}\mathbb E t_0+
\frac{k\sqrt D\,w}{n\tau^2}\le .0001w .
```

Here $`\mathbb E t_0\le w`$ and we fixed the graph large enough in terms of $k$ for the second term. The argument includes arbitrarily small branch weights.

Call the surviving event good. Within the branch let $`t=\Pr(\text{good})`$, let $`v(U)`$ be the conditional chance of good and $`b(U)`$ that of good with the first tag on its list. Let $`z(U)`$ be the conditional chance of a vertex first tag outside good. Then

```math
\sum_i\rho_i(U)^2\le(1-v(U))^2+b(U)^2+\tau v(U)+2z(U). \qquad (6)
```

Indeed the nonvertex probabilities have sum at most $`1-v`$. Among the good vertex masses the listed ones have sum $b$ and every unlisted mass is below $`\tau`$. Adding back the remaining vertex masses increases the sum of squares by at most twice their mass.

Two consequences of independent records give

```math
\mathbb E v^2\le(t+t^2)/2,\qquad
\mathbb E b^2\le\min(t/2,1/3). \qquad (7)
```

For the first, subtract from the centered good indicator its two conditional means given each record separately. These are orthogonal and each has variance $`\mathbb E v^2-t^2`$. Their sum of variances is at most $`t-t^2`$. For the second, at most one end of a good pair has its own tag listed. This gives $`\mathbb E b\le t/2`$. Draw three independent records in this branch, testing each unordered pair with fresh decoder and thinning coins. At most one record has two good incident pairs with its own tags listed on both. Each has probability $`\mathbb E b^2`$ of doing so, by conditioning on that record. This proves (7).

Now $`2t-(t+t^2)/2-\min(t/2,1/3)\ge2t/3`$, by splitting at $`2/3`$. By (6)–(7) the mean loss from one is at least $`(2/3-\tau)\mathbb E t-2\mathbb E z`$ across branches. Since $`\mathbb E t\ge .999w-o(1)`$ and $`\mathbb E z\le .001w+o(1)`$, this proves (5).

### Turning predictability into a wire gap

Under the ordinary source let $`\rho_{ij}(U)`$ be the finer conditional probability of tag $i$ and member $j$ at the first position, with the branch understood. Define the centered validity score

```math
g(X,U)=\sum_{i,j}\rho_{ij}(U)(\mathbf1_{\{j\text{ valid at }i\}}-p_s).
```

Under the reference law replacing $X$ by an independent ordinary state, its mean is zero and its variance is at most $`p_s(1-p_s) A_s`$. Indeed distinct tags have independent sets. Within one tag each centered indicator has standard deviation $`\sqrt{p_s(1-p_s)}`$, and its weights sum to $`\rho_i`$.

The divergence from the actual single-site joint law, including branch, to this reference is at most $`C_s=(1+2\gamma)B_s/(1-\gamma)`$ by the information chain rule conditioning on class. For any fixed $`a\gt0`$,

```math
as\,\mathbb E g\le C_s+\log_e\mathbb E_{\rm ref}\exp(asg)
\le C_s+\tfrac12 a^2 s^2 p_s(1-p_s)A_s+O_a(s^3).
```

The first inequality follows by nonnegativity of divergence to the normalized exponential tilt, as in [MIT 6.441 Spring 2016, Theorem 3.5](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/5d8f16adc3385c9ff2975b121bd620e4_MIT6_441S16_course_notes.pdf#page=34). The remainder is uniform since $`|g|\le1`$. Divide by $`as^2`$, take limsup and minimize over $a$. By (5),

```math
\limsup \mathbb E g/s\le
\sqrt{(1-.65w)(1+2\gamma)/(1-\gamma)}\lt 1-.32w . \qquad (8)
```

In the actual experiment the two validities have joint success probability

```math
p_s^2+2p_s\mathbb E g + O(s^2).
```

To see this, condition on the two records, branch and proposed outputs. The two state posteriors factor, each using only its own record. Expand the two posterior validity probabilities around $`p_s`$. Each linear deviation has mean $`\mathbb E g`$. Each absolute deviation is at most that record's posterior TV to the ordinary source. The expected product is at most $`C_s/2`$ by independence within each branch, Pinsker and the per-branch information cap.

The row guarantee requires this joint success to be at least $`3/5-s^2`$. Substituting $`p_s`$ implies $`\liminf\mathbb E g/s\ge1-.30w`$, contradicting (8).

Take the graph first for the proposed $k$, then fix all controls, then choose one sufficiently small positive $s$ and a finite member alphabet as specified. Since $`(1+\gamma)R\ln2\lt(1+2\gamma)B_s`$ for small $s$, the strict gap allows arbitrarily small additional rate and TV slack. The same $`\gamma`$ works for every $k$. No bound on total shared bits of general protocols follows. The argument leaves fixed extra TV open.

## Verification scope

[Python](i20-value-relative.py) via `python3.13 -B metrics/information-dec20/i20-value-relative.py` checks 1,422 graph Gram entries at small sizes, 25 clipping identities on 70 dummy tags and 1,728 symmetric kernels on three records with at most one listed endpoint per good pair. It also checks the rational coefficient margins. The small graphs test algebra only. The large graph and small perturbation are selected by the proof.

[Lean](i20-value-relative.lean) with project Mathlib and `--trust=0 -DwarningAsError=true` verifies `degree`, `impurity`, `slope` and `upperGain`. The printed dependencies are only `propext`, `Classical.choice` and `Quot.sound`. The construction, limiting arguments and information inequalities remain mathematical. Author checks only. No priority claim.
