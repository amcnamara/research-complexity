# Where reachable inputs must differ from their linear span

TIMING · `rep-dec25/cr-paired-chain` · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC

**Unconditional necessary condition on every solution.** There are four explicit quadratic forms at each chronological cut, determined by the solution and the positive chain. They vanish on every reachable prefix. Call a cut exceptional if at least one of the four forms has a strictly negative subspace of dimension at least one sixteenth of the actual prefix rank. If the solution uses $m$ outputs and there are $h$ exceptional cuts, then

```math
 k\le 8h + 3\log_2 m +5 . \qquad (1)
```

Thus polynomial output count requires linearly many large failures of extending the equalities from the reachable prefixes to their spans. There is no chosen transition factorization, bound on the prefix ranks, or restriction of the target layout. The test also holds afresh on **every subsequence** after the positive fixings specified below. It does not exclude solutions with many failures. Even the [chunk construction](chunk.md) has some.

## The four tests are intrinsic

Take the binary slice of the [assigned polynomial](chunk.md), keeping one coordinate per state, with $`k\ge3`$. In fact we allow arbitrary positive two-state links of positive determinant. Write the solution vector as a sum over binary words $z$ with coefficient $`V_z\in\mathbb R^m`$. Each word contributes the product of its chosen real variables. On a cut after $i$ sites, a prefix assignment to real inputs leaves an array of vector coefficients indexed by the suffix words. Call such an array **reachable**. Let $`S_i`$ be their linear span, with the usual Euclidean norm on all the entries together. Equivalently it is the span of the rows

```math
 (V_{p s})_{s\in\{0,1\}^{k-i}},\qquad p\in\{0,1\}^i.
```

These rows are reachable by basis inputs. Put $`r_i=\dim S_i`$. Every $`r_i`$ is positive, $`r_0=1`$, $`r_1=2`$ and $`r_k\le m`$. For $`r_1`$, the two rows are nonzero and orthogonal by comparing the two choices at the first site with every remaining letter fixed. We only need that a one-site exchange has two orders.

Let $`T_a:S_i\to S_{i+1}`$ select the subarray with first remaining bit $a$, suppressing the index $i$ on these maps. Then

```math
\lVert v\rVert^2=\lVert T_0v\rVert^2+\lVert T_1v\rVert^2,
\quad S_{i+1}=T_0 S_i+T_1 S_i,
\quad r_i/2\le r_{i+1}\le 2r_i . \qquad (2)
```

The first equality holds on the entire space by splitting coordinates. The ranks are those of the **given output vector**, well defined even when no chronological cuts appear in its target tree.

For $`0\le i\le k-2`$ write $`\pi_{ab}`$ for the classical probability of bit $b$ at site $`i+2`$ given bit $a$ at $`i+1`$ when summing over the remaining words with the chain weights. More explicitly, if $B$ is this link and $`h_b`$ is the positive suffix weight starting just after $b$ including the right boundary, then

```math
\pi_{ab}=\frac{B_{ab}h_b}{B_{a0}h_0+B_{a1}h_1}.
```

The rows sum to one, all entries are positive, and $`\pi_{11}\gt\pi_{01}`$ by the determinant assumption. For $`x=(x_0,x_1)`$ write $`T_x=x_0T_0+x_1T_1`$ when the subscript is a vector. Define the following real quadratic form on $`S_i`$.

```math
 D_i(x,b)[v]=\lVert T_b T_x v\rVert^2
 -\sum_{a=0}^1 x_a^2 \pi_{ab}\lVert T_a v\rVert^2 . \qquad (3)
```

Composition selects the earlier site first. On every reachable $v$ this is zero. Indeed evaluate the next site on $x$, choose basis input $b$ at the following site, then sum squared norms over all basis choices of the rest. The given identity on real tuples gives the left term. For the classical chain one can sum independently conditional on the bit $a$, giving exactly the subtracted term. This comparison requires **only** the final norm.

Use just the following four evaluations. Let $`n_-(D)`$ denote the maximum dimension of a subspace on which $D$ is strictly negative away from zero, equivalently its negative eigenvalue count in any basis.

```math
 N_i=\sum_{b=0}^1 n_-(D_i((1,1),b)),\qquad
 M_i=\sum_{b=0}^1 n_-(D_i(e_b,b)).
```

Here $`e_b`$ is a binary coordinate vector. The number $h$ in (1) counts indices $`0\le i\le k-2`$ where **an individual summand** is at least $`r_i/16`$.

## Two steps of rank growth

For every $`0\le i\le k-3`$ we claim

```math
 r_{i+2}\ge 2r_i-N_i-M_{i+1}. \qquad (4)
```

Let $`U_b=T_b S_{i+1}\subseteq S_{i+2}`$. For each $b$, on the kernel in $`S_i`$ of $`T_b(T_0+T_1)`$, the form $`D_i((1,1),b)`$ is strictly negative off zero. Indeed the positive combination subtracted in (3) is positive definite by (2). Thus rank-nullity gives

```math
 \dim U_0+\dim U_1\ge 2r_i-N_i.
```

To bound overlap put $`W=U_0\cap U_1`$. Choose linear liftings $`L_b:W\to S_{i+1}`$ with $`T_bL_b w=w`$, by taking preimages of a basis. Use now the probabilities $`\pi`$ for cut $`i+1`$. On $W$ one has

```math
\begin{aligned}
 D_{i+1}(e_0,0)[L_0w]+D_{i+1}(e_1,1)[L_1w]
 &=\lVert T_0 w\rVert^2+\lVert T_1 w\rVert^2
 -(\pi_{00}+\pi_{11})\lVert w\rVert^2\\[0pt]
 &=(\pi_{01}-\pi_{11})\lVert w\rVert^2.
\end{aligned}
```

This is strictly negative for every nonzero $w$. The map $`w\mapsto(L_0 w,L_1 w)`$ is injective, and the direct sum of the two forms has negative index $`M_{i+1}`$. Thus $`\dim W\le M_{i+1}`$. Applying the subspace sum formula to (2) proves (4).

## Summing the comparison

When neither $i$ nor $`i+1`$ is exceptional, $`N_i+M_{i+1}\le (r_i+r_{i+1})/8\le3r_i/8`$. Hence $`r_{i+2}\ge(13/8)r_i`$, and the base-two logarithm of the ratio is at least $`2/3`$ since $`13^3\gt4\cdot 8^3`$. On a remaining pair that logarithm is at least $`-2`$ by (2). At most $`2h`$ of the $`k-2`$ pairs touch an exceptional cut. Summing gives

```math
 \frac23(k-2)-\frac{16}{3}h
 \ \le\ \log_2\frac{r_{k-2}r_{k-1}}{r_0 r_1}
 \ \le\ 2\log_2 m+2.
```

The upper bound uses $`r_{k-2}\le4m`$, $`r_{k-1}\le2m`$ and $`r_0r_1=2`$. This yields (1), which is also trivial at smaller lengths. In the special case of all four tests extending identically to the spans, (4) directly gives $`r_{i+2}\ge2r_i`$ and $`m\ge 2^{(k-4)/2}`$ by the same summation. Every output is charged in the target convention, so an exponential output bound implies exponential compiled cost regardless of the ranks of the proposed tree.

## Repetitions, controls and scope

* **Every subsequence.** Retain any subsequence of sites. At each retained site choose any fixed nonzero real two-vector within each state and scale it by that state's fresh scalar. At every omitted site fix actual real pairs with positive squared norms in both states. The effective link between retained sites is a product of positive links interleaved with positive diagonal matrices, so all entries and its determinant are positive. Absorb end factors into the boundaries and the statewise positive squared lengths by diagonal scaling. The restricted vector satisfies the binary identity with at most $m$ outputs. The argument above applies from scratch on every such restriction, also in reverse order. Its ranks and four tests must be recomputed on the restricted vector. It makes no simultaneous assertion about the locations of the exceptional cuts.
* **Rank-one reset.** At a rank-one link $`\pi_{01}=\pi_{11}`$, so the overlap argument loses the strict sign. With only all-ones links and unit boundaries, the binary real and imaginary parts of $`\prod_i(x_{i0}+\mathrm i x_{i1})`$ give two outputs. After any prefix, arbitrary complex inputs to the remaining product have exactly the same norm law by multiplicativity, hence all four forms vanish on the whole span. This is also the binary slice of a quaternion product for the four-variable version. Positivity of the link entries alone would be insufficient.
* **Span extension fails on real solutions.** For the [signed construction](chunk.md) at `a818dcf81351ba1cde660a1e300728548b2aa459`, take $`k=7`$, chunk length two, unit boundaries and the assigned full-rank link. On the binary restriction the ranks in order from zero are $`1,2,4,8,16,16,16,16`$. At $`i=4`$, each of the two tests with $`x=(1,1)`$ has negative index eight. Both vanish on every product input at that cut. Thus the large negative subspaces are compatible with the final norm. In general the signed construction has subexponential outputs, so (1) itself forces a linear count of exceptional cuts for that family.

The [rectangular composition test](../cr-build/defect.md) at `9c79bbde58e6ae68cf9070860b9518946ee1fc87` motivates measuring a defect on the span of reachable states. It uses a growing alphabet to force growth in a proposed compiler. The [fixed-link transport result](../cr-switch/link.md) at `56b972c0ee379624a0b86730288326bba0043a5f` imposes square local register maps and equality for every incoming vector. Here the strict difference of two classical transition probabilities forces growth or a large negative subspace with **two** letters. The four tests are computed from the actual coefficients without choosing any internal register. They locate a necessary failure of extension and give no upper bound on its frequency for arbitrary cheap solutions.

## Verification

[Python](inertia.py) checks 156 quadratic tests by grouping every prefix monomial, computes the indices by symmetric congruence over the reals using exact arithmetic in $`\mathbb Q(\sqrt2)`$, and verifies (4) in seven full-rank cases. Using all prefix rows as coordinates only introduces a kernel since these rows span $`S_i`$. It also replays the rank-one control. [Lean](Inertia.lean) checks the kernel sign, common-image sign, local growth arithmetic, cube comparison and final charge. Its five trust-zero reports list `propext`, `Classical.choice` and `Quot.sound`. The derivation of the forms, subspace and rank comparisons, telescoping and transfer to restrictions are hand arguments.

```sh
python3 -B "$T/inertia.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Inertia.lean")
node graph/github_math.cjs "$T/inertia.md"
```
