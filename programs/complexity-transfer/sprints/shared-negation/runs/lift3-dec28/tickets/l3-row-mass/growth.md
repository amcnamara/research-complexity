# Growing the residual test at fixed degree

**PREFIX · circuit · candidate.** Here we let the placement scale grow, still fixing the graph, templates and all raw gates as in [the joint construction](components.md) and [the release test](release.md). The scaling calculation is adapted from [PRODUCT's estimate for direct images](../l3-projected-budget/scales.md) at `267b8654e80896fdf7ddae1f697216f2dd9ca205`. We use it on the remaining components, on the all-owner cube inside the old disagreement, and on actual scores before and after enlarging the catalogue. Keep the original reviewed pair fixed. All logarithms are base two except in $e$ as the base of natural exponentials.

Fix any prescribed $`X=X(P)\ge1`$ with $`G=1+\log_2 X=o(\ell)`$. Include all the specified expanding owner pieces of size at most $`C X\ell`$ at once, for a fixed $C$ large enough for the original hard comparison. Choose the owner catalogue on that scale. All statements are for sufficiently large orders of this family. They hold along a subsequence with the same scale assumptions there. No gate exponent depends on the rate.

## Uniform prices

Write $`a_0=1+h/\Delta`$ for the owner expansion growth factor. Take the net radius $`r=\lceil r_0+K_1\log_2 X\rceil`$ with $`K_1\log_2 a_0\ge2`$. The number of vertices needed to connect the centers in [the net argument](components.md#which-data-stay-large) is at most

```math
 1+(4r+1)CX\ell/a_0^r\le\delta\ell
```

eventually with $`r_0`$ a sufficiently large constant, since $`(1+\log X)/X`$ is bounded. The ambient neighborhoods and all their corresponding supports are bounded by

```math
 V=\lceil H\ell X^\gamma\rceil=P^{o(1)}
```

for constant $`\gamma\ge\max(1,2K_1\log_2\Delta)`$ and large fixed $H$. This accounts for the length of the seed tree and a constant number of bits per owner, including the large but fixed boundary-list capacity. Keep at most $`O(P^{5/4})`$ sets. All the original fixed predicates and those of the new catalogue together number $`O(P^{3/2})`$.

Take $`w=\lfloor c\ell/G\rfloor`$ for sufficiently small fixed $c$. This tends to infinity. The log of the number of cleared sets for one cut is bounded by

```math
 w\log_2(eV/w)
 \le(c\ell/G)\big(\log_2(2eH/c)+\log_2 G+\gamma\log_2 X\big)
 \le\ell/2 .
```

The estimate uses monotonicity up to $V$ of the function on the left as a function of $w$. The signed local cost $`O(V^3)`$, all cuts and all cleared sets therefore cost at most $`P^{1/2+o(1)}`$ per predicate, absorbed by its $`O(P^2)`$ outside table. The release and component marking scans cost $`O(P^3)`$, including $`O(P^{5/4} V P)`$ to check the catalogue. The other bounds of the cited proofs are unchanged.

Thus the following use $`O(P^{7/2})`$ gates, including all selectors and shared signals.

* [Equation (11)](release.md#two-physical-bounds) on the new scale still returns the original pair and satisfies both one-sided guarantees everywhere. It decides the full generated closures of all the indicated released products, with
  $`k_0=\ell-L+\log_2 G+O(1)`$.
* On arbitrary raw inputs use [the joint construction](components.md#statement), including (11) if desired. Compute small and marked components for this enlarged catalogue. For $`1\le f\le\ell/G`$ set $`A=\lceil P/f\rceil`$, $`B=\max(1,\lfloor\ell/(fG)\rfloor)`$. The number of NOTs is $`\ell-\log_2 f+O(1)`$ since $`N=\Theta(P)`$ and $`B\lfloor N/w\rfloor=O(P/f)`$. The decision is correct on both promised sides where the marked rank $`T\le A`$. Using (11) as outer pair also covers **all** promised inputs outside its disagreement. One may require rejection on all negatives by the extra level of clipping from the same construction.
* For full correctness take $A=5v$ and $`B=\lfloor b\ell/G\rfloor`$ with sufficiently small fixed $`b\gt0`$. Then $`K=2^k=\Theta(P)`$, and every positive path changing only initial small components has score at most $`2^j+O(PG/\ell)`$ by (2). The [interface obstructions](alternation.md) still hold because the giant exceeds $V$.

For example $`X=2^{\sqrt{\ell}}`$ gives the halfway upper count up to constants on the released products, and on the joint rank restriction $`T=O(P/\sqrt{\ell})`$ with a suitable constant in $A$. At $`X=\ell^d`$ for any fixed $`d\gt0`$, the count on all these released layouts is $`\ell-L+\log_2 L+O_d(1)`$. At bounded $X$ the endpoint $`\ell-L+O(1)`$ holds on the earlier restrictions. These are genuine unbounded savings on the restricted demands. A full raw decision with a growing saving has not been obtained.

## Test an actual score after enlargement

For this stronger pair take the [logical probe and auxiliary pin test](next.md) at `41ee6349a02c54fcf9da918dbfe1acfffc546f5e`. The only change required in the hardness calculation is to charge the local column rejection tests by $`O(P^{5/4}V2^V)`$ monotone gates instead of $`P^e`$. This is at most $`2^{c_3 V}`$ for an absolute family constant $`c_3`$. It is used only in contradiction arguments. On full skeleton comparisons it is negligible compared with $`2^{2a}`$ for $a$ a small linear multiple of $P$. On the trials take

```math
 t=\lceil c_4 V\rceil,\qquad M=\lfloor c_5 P/t\rfloor .
```

Choose $`c_4`$ large enough both for a cycle longer than $V$ owners and for
$`\lambda t\gt768\lceil\log_2(4\cdot 2^{c_3V+20\ell}+2)\rceil`$.
Then adjoining the local test still leaves hardness above $`P^{15}`$ on retained trial columns. The choice of $`c_5`$ absorbs the $O(Mt)$ edge-symbol density price and auxiliary pin supply. Those budgets are linear with arbitrarily small leading coefficient. In particular $d$ pins per variable still suffice for **constant** $d$, since a changed group has bounded capacity independent of $V$. At designated steps the hard permission coordinates stay high, including the auxiliaries.

The large law and the zero extra conditioning cost are unchanged on that path. For arbitrary producers the [prescribed and adaptive vector lists](residual.md#ordering-the-strict-drops) continue to work with this $M$ and the displayed $`S,S_0,n_i`$ there. Their costs in bits are bounded respectively by $`O(\ell)`$, $`O(1+\log_2 t)`$, $`O(1+\log_2(t/\ell))`$ and $`O(1+M\log_2(t+1))=o(P)`$, including the mixture. These particular paths have $`\Theta(P/t)`$ steps and therefore give only that count for arbitrary producers. They do not replace the original baseline on the full promise.

For the full joint separator just constructed one bin of the same $`n_*=\Theta(P)`$ eligible positive batch transitions gives

```math
 \begin{aligned}
 m+1&=\Theta(P/t),& k&=\ell+O(1),\\[0pt]
 j_*&=\lceil\log_2(2P/M)\rceil=L+\gamma\log_2 X+O(1),&
 j_{1/2}&=j_*-\lfloor L/2\rfloor .
 \end{aligned}
```

The **same product** and maximum-below-negative choices give $`\alpha=1`$, $`W=2^{-j}`$, actual effective count $`(m+1)2^j`$ and no further conditioning. At $`j_{1/2}`$ the count is $`\Theta(P/\sqrt{\ell})`$, and at $`j_*`$ it is $`\Theta(P)`$. Both depths are $`o(\ell)`$ even as $X$ grows. They are $O(L)$ for all fixed powers of $`\ell`$.

## A competing implementation on the entire range

For a fixed sufficiently large constant $`c_6`$ enlarge the release scale to $`X'=c_6 X^\gamma`$. It covers all the new trials and probes. Thus $`1+\log_2 X'=O(G)`$, so [the routing construction](release.md#consequence-for-arbitrary-producers-under-a-saving-hypothesis) for this enlarged range still has price

```math
 s'=s+O(P^{7/2}+k),\qquad
 k'\le\max(k,\ell-L+\log_2 G+O(1))+2 .
```

Here $s,k$ belong to **any** full source. Taking the preceding joint circuit gives an unconditional full separator at $`P^8`$. Taking a hypothetical source with $`2^k=o(P)`$ preserves that hypothesis with the literal-cap qualification of [equation (7)](routing.md#physical-routing). For every nonnegative prefix score of depth at most $j$ on distinct actual positives of the covered products, the bound becomes

```math
 \alpha(m+1)/W=O(2^j+PG/\ell).                              \qquad (12)
```

In particular $`2^{j_*}=P^{o(1)}`$. Even allowing the path and weights to depend on the new circuit, the linear target fails for every prescribed subpolynomial scale in this class. The halfway target fails when $`G=o(\sqrt\ell)`$. For any proposed improvement factor $`g(P)\to\infty`$ over $`P/\ell`$, this rules out guaranteeing it on the covered products for $G=o(g)$ and $`2^j=o(gP/\ell)`$. For example choose $`\log_2 X=\sqrt{\min(g,\ell)}`$ to test a growing family at such a deficit. A fixed larger catalogue may depend on the chosen scale bound, not the observed placements or trajectories.

The restriction to released products, a fixed physical control template and a prescribed upper scale is material. This implication does not exclude selecting a different class of substitutions or a larger scale after seeing the separator. In particular, at $`X=P^\epsilon`$ with fixed $`\epsilon\gt0`$ the argument supplying a growing width already breaks down.
