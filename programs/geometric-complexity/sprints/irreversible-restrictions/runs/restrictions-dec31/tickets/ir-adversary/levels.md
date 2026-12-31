# Rebuilding through one smaller scalar costs quadratically many extra comparisons

**ADVERSARY · [signed](../../../../../../OBLIGATIONS.md) · author argument.** A direct stability argument would recover the parent by running the smaller circuit once and repairing the answer. Even with arbitrary signed preprocessing, output corrections and raw bypasses, this costs $`\Omega(m^2)`$ **outside** comparisons. The smaller scalar may itself have unlimited complexity. The obstruction is a property of the whole set of correlation gradients at one common value.

## Statement

Use the [sprint model](../../../../SPRINT.md) on every real price. Put $`N=m+1`$ and $`D=\binom N2=D_m`$. Encode a binary label by $`x_i=(1+s_0s_i)/2`$ with signs $`s_0,\ldots,s_m`$. Then $`4x_ix_j=1+s_0s_i+s_0s_j+s_is_j`$. This is an invertible affine change of the gradient coordinates. It changes prices by an invertible linear map and the answer by a free linear form. In these coordinates write

```math
 v(s)=(s_i s_j)_{i\lt j},\qquad h(w)=\max_s \langle v(s),w\rangle .
```

**One scalar.** Suppose there is one identity for every price,

```math
 h(w)=F\big(Aw,H(Bw+g(Aw))\big), \qquad H:\mathbb R^d\to\mathbb R . \qquad (1)
```

Here $`A,B`$ are linear, $g$ is a finite continuous piecewise affine map, $H$ is continuous, and $F$ is arbitrary. Then for some absolute $`c\gt0`$ and all large $m$,

```math
 d\ge D\quad\text{or}\quad \mathrm{rank}(A)\ge cD . \qquad (2)
```

In fact when the outside rank is small, the joint map $`w\mapsto Bw+g(Aw)`$ has linear part of rank $D$ on some open set. The bound holds even when $`d=D-1`$.

Consider a graph with one call of arity $d$ returning only its scalar and $r$ other physical binary maxima. Substitute linear operations and express each maximum as one slot plus the positive part of the gap. Keep the raw price row of each of the $r$ gaps and the final raw row as $A$. The $r$ gaps can use previous positive parts, and after the call they can use its value too. Induction gives (1), with the unrestricted direct input to the call in $B$. Thus $`\mathrm{rank}(A)\le r+1`$. This includes signs, reconverging paths, unbounded fan-out and affine shifts. A finite graph with uniformly bounded absolute error on the full real space can first be made exact by the sprint's homogeneous limit, including the graph inside the call. The general continuous assertion (1) assumes exact equality.

## A level set with all gradient directions

We prove (2) by contradiction along a sequence with $`\mathrm{rank}(A)=o(N^2)`$. Let $`W=\ker A`$, $`U=W^\perp`$, and use orthogonal projections $`P_W,P_U`$. We will find a price $`w_0`$ and a level $`L\gt h(w_0)`$ such that on the single slice $`w_0+W`$ at value $L$ the unique winning **vectors** affinely span $`\mathbb R^D`$. The same $L$ works under sufficiently small arbitrary perturbations of $`w_0`$. Uniqueness of a vector allows global sign reversal.

### Choose the reference and the prices

For a uniformly random sign word let $v$ be its vector and $`v_i`$ the vector keeping just the edges incident to $i$, with zero elsewhere. Distinct pair monomials are orthogonal in expectation. Counting each edge twice gives

```math
 \mathbb E\left[\lVert P_U v\rVert^2+\sum_i\lVert P_U v_i\rVert^2\right]
   =3\dim U.
```

Fix a word attaining at most this mean. Change signs on each price coordinate by the corresponding entry of $v$, transporting both subspaces too. The reference now has all signs positive and $`v=\mathbf1`$. We have $`\lVert P_W v\rVert=(1-o(1))\sqrt D`$. All but $`o(N)`$ stars satisfy $`\lVert P_U v_i\rVert=o(\sqrt N)`$ uniformly. For instance set $`\epsilon=(3\dim U/N^2+1/N)^{1/4}`$ and discard stars of norm above $`\epsilon\sqrt N`$ after projection onto $U$. There are at most $`\epsilon^2N`$ discarded vertices. Call the remaining $a$ vertices good, the others exceptional.

Give each exceptional vertex its own five good vertices, disjoint between groups. The rest of the good vertices form singleton groups. Set $`w_0`$ equal to one on the good clique, $`N/20`$ between each exceptional vertex and its five, and zero elsewhere. The reference wins uniquely since the positive edges connect all vertices. Put $`L=h(w_0)+10N`$.

We want every word changing good signs in at most two groups, with each exceptional sign the majority of its five. For a nonempty set $S$ of flipped good signs in these groups, $`s=|S|\le10`$. Take $`d_S`$ equal to minus one on the good cut from $S$ to its good complement and zero elsewhere. For the empty flip set take $`d_\varnothing`$ to be **positive** one on the good edges of one good star, zero elsewhere.

For each such $`d_S`$ we have $`\lVert P_U d_S\rVert=o(\sqrt N)`$. Indeed for a nonempty set, $`-\sum_{i\in S}v_i`$ differs from $`d_S`$ on at most $`s(N-a)+\binom s2`$ edges by at most two. The positive star case omits only exceptional neighbors. Now put

```math
 q_S=P_W d_S+\frac{\langle v,P_U d_S\rangle}{\lVert P_W v\rVert^2}P_W v .
 \qquad (3)
```

Then $`q_S\in W`$, $`\langle v,q_S\rangle=\langle v,d_S\rangle`$, and the error has norm at most $`(1+\lVert v\rVert/\lVert P_W v\rVert)\lVert P_U d_S\rVert=o(\sqrt N)`$. By Cauchy–Schwarz its absolute sum on **every** star is $`o(N)`$, uniformly over all our tests. Preserving the reference value in (3) matters. A bound on individual stars alone allows too much total error.

### Check the winners and the common value

At $`w_0+tq_S`$ for $`2\le t\le40`$ the desired vector is the unique winner.

* With the ideal direction $`d_S`$, every good edge favors the desired product with absolute weight at least one. Orient a rival by global reversal to have $`b\le a/2`$ wrong good spins. Correct those while holding its exceptional signs fixed. The gain on the clique is at least $`2b(a-b)\ge ab`$. Its loss on the links to exceptional vertices is at most $`2bN/20`$. The perturbation from replacing $`d_S`$ by $`q_S`$ costs at most $`b\cdot o(N)`$ by the star estimate. Thus every winner gets the good signs right in this orientation.
* With good signs correct, fixing each wrong majority gains at least $`2N/20`$ in ideal prices. The error costs at most $`o(N)`$ per correction even with arbitrary exceptional pair interactions. This proves uniqueness.

For nonempty $S$ write $`e=s(a-s)`$ and let $j$ count the five-vertex links disagreeing with their majority. Then $`j\le s`$. The winning vector differs from $v$ only on stars at the at most $`2s`$ changed vertices. Its pairing with $`q_S-d_S`$ is $`o(N)`$ since the reference pairing vanishes and the star errors are uniform. Hence

```math
 h(w_0+tq_S)-h(w_0)=(t-2)e-2jN/20+o(N).
```

At $`t=2`$ this is below $`10N`$, and at $`t=40`$ above $`10N`$. For the reference the difference is exactly $`t(a-1)`$ with the same strict bracketing. Choose one intermediate $t$ per test giving value $L$. The whole family is finite at each size. Strict endpoint winners and bracketing survive one common small perturbation of $`w_0`$, and the same vector wins between endpoints by linearity of every score. Keep $L$ fixed.

### Why the winning vectors span

On any one group the constant, the signs and all products of two different signs, including the attached majority when present, are linearly independent as functions of its good signs. For five good signs write a relation as $`Q+M R=0`$ with $M$ the majority sign, $Q$ multilinear of degree at most two and $R$ affine. On the radius-two Hamming ball about all plus, $`Q+R=0`$. The values on that ball determine a quadratic by evaluating on zero, one and two flips. Similarly $`Q-R=0`$ on the ball about all minus, so both polynomials vanish. Singleton independence is immediate.

A constant plus a linear combination of all pair products is a sum of terms involving at most two groups. If zero on our words it vanishes on the entire product of the group domains. Indeed expand each term about the all-plus assignment by subtracting its single-group variations and constant. Each remaining two-group variation is determined by values changing just that pair of groups. Finally the tensor products of the independent local lists are independent on the full product, by fixing the other groups one at a time. The constant and each distinct pair give different members of this list. This proves full affine span. It uses the actual mixed products of *every* pair of labels, including the exceptional ones.

## One scalar on that level forces full input rank

Use a small perturbation so that $`g(Aw)`$ is affine near $`w_0`$, taking a full-dimensional cell in price space. This also works if the image of $A$ lies in a boundary of the original subdivision. The same neighborhood of displacements works at every point of $`w_0+W`$. Write $K$ for the common linear part of $`Bw+g(Aw)`$ there.

The sign products have mean zero and identity second moment matrix under uniform signs. Thus $`h(w)\gt0`$ for $`w\ne0`$ and $h$ grows at least linearly in norm by compactness of the unit sphere. On our slice, $`h=L`$ is the boundary of a compact convex sublevel set containing $`w_0`$ in its relative interior. Indeed moving from any level point toward $`w_0`$ strictly decreases the value, and extending that radius strictly increases it by convexity. The boundary is connected. Radial projection from $`w_0`$ onto the unit sphere of $W$ is a continuous bijection from a compact set, and $`\dim W\ge2`$. The level has empty interior in the slice.

On this slice the outside input $`Aw`$ is fixed. The continuous scalar $`H(Bw+g(Aw))`$ is constant on the level. Otherwise its values there contain a nontrivial interval by connectedness. The inverse image of the open interval in the slice would be a nonempty open set with output $L$ by (1). This contradicts empty interior. No monotonicity, tie rule or differentiability of the scalar is needed.

Take the finite list of test prices $`w_i`$ constructed above and their unique winning vectors $`p_i`$. For $`z\in\ker K`$ and sufficiently small common $`t\gt0`$, each scalar input at $`w_i+tz`$ is unchanged from $`w_i`$. Each outside input now equals $`Aw_0+tAz`$. Therefore all outputs are equal. Yet the actual outputs are $`L+t\langle p_i,z\rangle`$, since each winner stays unique. Full affine span forces $`z=0`$. Hence $K$ is injective. A sequence violating (2) would have $`d\lt D`$ throughout and outside rank $`o(D)`$, giving a contradiction.

## Which stability mechanism fails

[Golovnev, Hirsch, Knop and Kulikov, ECCC TR16-119, `3.1 and Theorems 1–2](https://eccc.weizmann.ac.il/report/2016/119/download/#page=5) count how many Boolean variables are replaced. Their replacing functions can read **all** unsubstituted variables. Theorem 1 uses the ability to force either gadget value on the remaining wires independently of the replaced wires. A fresh evaluation per touched gadget restores the original composite through one evaluation of the restricted composite. Theorem 2 adds a dependence guarantee for the measure also charging inputs.

For an explicit test take $`k=\lceil2\log_2(m+1)\rceil`$ register bits and $`n=m-k`$ retained bits. Maximize $`-(U-\sum_{i=1}^n x_i)^2`$ as in the [brief](../../../../SPRINT.md). Every retained word has exactly one completion and the low register bit is parity of **all** retained bits. This is still a substitution of size $k$ at the level of words. Even weak stability of majority on $`2k+1`$ Boolean inputs survives it, by forcing all remaining inputs of a touched gadget to the intended bit. Thus global dependency is no refutation of the Boolean argument.

The parent's real inputs are prices. Recovering a Boolean bit of a winner does not restore the price response on all incident products. In the common level test each exceptional spin can already be reconstructed as a Boolean majority. Nevertheless the identities $`v_{ij}=s_i s_j`$ leave **no affine dependence** among the full winning vectors there. The missing premise is an inexpensive repair of the real scalar through one lower-dimensional evaluation, even if the gadget can ignore arbitrary faulty bits. The lower bound on that repair is independent of the number and choice of register weights.

In particular one may give the repair the entire ambient directional support $`h_F`$ of **any proper face** of the parent instead of the projected child. After removing a linear term it factors through $`\dim F\lt D`$ inputs by using differences from one face point. The linear term costs at most one extra outside row. More precisely, if its input is $`B'w+g'(Aw)`$, adjoin the raw row obtained by evaluating $`B'w`$ on the chosen point and recover the rest of the offset from $`Aw`$. Thus (2) still applies. This includes the nonlinear completion above even when the extra product coordinates are left visible.

**Boundary.** A comparison with the supplied graph allows all price wires and any scalar core. If the repair reads internal wires of the child too, it may have several outputs across the cut. Connectedness of a level no longer forces those readings to be constant. An internal graph fed additional price directions may also have full input rank. A cheaper completely different child by itself entails no one-call repair. The result is a constraint on one way to prove stability, with no bound on the difference of unrestricted minima.

## Comparisons and verification

* For stability, distinguish [the conference record](https://doi.org/10.4230/LIPIcs.MFCS.2016.46), [JCSS 96 (2018), 107–119](https://doi.org/10.1016/j.jcss.2018.04.005) and the cited ECCC edition. The [20-page author copy, pp. 8–10](https://golovnev.org/papers/limits.pdf#page=8) retains the weak stability proof in Theorem 1. Its Theorem 2 is a coding result. The comparison above uses the 17-page ECCC numbering. No Boolean lower bound is imported.
* [Hanin and Sellke, v2, March 2018, Lemma 6](https://arxiv.org/pdf/1710.11278v2#page=11) use bounded levels to test width in a layered ReLU network. Here the slice is chosen against arbitrary extra observations, the core may have any internal width and the target gradients on one level rule out even a single missing input dimension. [Jacot, v4, March 2023, Definition 2](https://arxiv.org/pdf/2209.15055v4#page=4) minimizes inner dimension over compositions of two finite piecewise linear functions. A scalar output alone already gives inner dimension one in that definition. The restricted access to raw prices through $A$ outside the call is essential to (2).
* The [earlier projection argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/fixed-fields/projection.md) at `ef06f7e813176f45e28ae09d457cefa947bd6912` covers sums of arbitrarily many functions of proper linear projections. Here we allow nonlinear preprocessing and decoding around one scalar. The [ordered cut review](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-cut-sum/review.md) at `10f5582a179c2b292fb90ee959cf2af95eaf2d3c` prices ranks across the graph. This proof tests a different cut against a level chosen from its outside price rows.

I used program and historical lexical and semantic search for scalar calls, projections, gradient rank, stability and bottlenecks. The local history index signaled staleness. I also searched the offline academic graph and public primary texts. The available S2AG CS snapshot was 10 November 2026 with citing years since 2020 and abstracts since 2018, arXiv 316 with updates through 29 December and Crossref links through July 2026. S2AG returned eight citations and no references on the MFCS identifier, including the reference back from arXiv:2602.17942. The JCSS identifier had no local match. The Hanin–Sellke and Jacot arXiv identifiers and corresponding preprint DOIs returned 232 and 38 citations, zero and 27 references respectively, with overlapping Crossref coverage. These are search counts. I sampled comparisons, did not reconcile every edition and make no priority claim.

[CommonLevel.lean](CommonLevel.lean) checks constancy given continuity, a connected level and empty relative interior, then the dimension implication given common scalar readings, the local response identity and the separating slopes. Lean 4.19.0 with trust zero reports only `propext`, `Classical.choice` and `Quot.sound` for both lemmas. The geometry, existence of the input cell, graph reduction and asymptotics are hand proofs.

[levels.py](levels.py) checks augmented rank 154 on 2,977 one- or two-group changes including the reference with three majority groups. For seven and fourteen spins it checks 63 and 4,083 words respectively against a dense outside row, with 55 and 3,739 nonzero projection corrections. It checks the margin inequalities and the common value by exact integers, and compares 63 and 11 selected tests exhaustively with all 64 and 8,192 possible gradients respectively. Modular full rank certifies real full rank. The fixtures specify the good sets directly. They do not test the asymptotic averaging argument. There is no independent verdict.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-adversary
python3 -B "$d/levels.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/CommonLevel.lean"
)
node graph/github_math.cjs "$d/levels.md"
node --test graph/test_markdown_math.cjs
```
