# A clipped Poisson reading limits the information per shot

MIX · cr-steered-threshold · candidate hand proof

Use [the original experiment](../cr-click/lower.md#experiment) at `22bb1ca30db6e855e7a8ffa398ba4aa679cc9b0c` with threshold one in the prefix. After disclosure even grant both clipped counts $`\min(N,m)`$, independently generated across pools conditional on their intensities. This dominates thresholds chosen through $m$ at a common history. The full-count comparisons below also apply when $`m=\infty`$. Write $`x,y`$ for worst expected durations before and after disclosure, respectively. Use $`B_0=d n^3/T^2`$, $`H=d n^2/T`$, $`L=d^2 n^2/T^2`$.

## A scalar bound

Let $N$ have law $`\mathrm{Pois}(z)`$, $`z\gt0`$, and let $`J_m(z)`$ be Fisher information for the mean under clipping, $`m\ge1`$ finite. Differentiating each cell probability gives the conditional expectation of the original score, so

```math
 z^2 J_m(z)=\mathbb E\left(\mathbb E[N-z\mid \min(N,m)]\right)^2\le C\min(z,m). \qquad (6)
```

Indeed projection bounds this by $z$. For $`z\gt 2m`$, write $`A=\{N\lt m\}`$. On $A$ the score numerator is observed, on its complement only its conditional mean is observed. The left side of (6) is

```math
 \mathbb E[(N-z)^2\mathbf 1_A]
 +\frac{\big(\mathbb E[(N-z)\mathbf 1_A]\big)^2}{1-\Pr(A)}
 \le \frac{z^2\Pr(A)}{1-\Pr(A)}
 \le C ,
```

since $`\Pr(A)\le e^{-z/8}`$ and $`z\gt2`$. This handles every integer ceiling even if it grows with the instance.

Let $`h^2(P,Q)=\sum_a(\sqrt{P(a)}-\sqrt{Q(a)})^2`$. The derivative of the clipped square-root probability vector has Euclidean norm $`\sqrt{J_m(z)}/2`$. Integrating (6) between any two positive means $`u,v`$ bounds the squared distance by $`C m(u-v)^2/\min(u,v)^2`$. This comparison is uniform over the selected threshold by data processing.

## A single prior for all three charges

Use [the fourteen-position test](../cr-poisson/converse.md#fourteen-positions-per-hidden-orientation) and its notation at `57265b31e5be1441cafcf31bd556e8f6b2b4fe0f`. Each of $`g=d/2`$ cell pairs has an independent fair sign $`\sigma_j`$ and $`b=\lfloor n/(7d)\rfloor`$ physical pairs of seven-site blocks. A fair independent swap in each physical pair assigns the two blocks to the two cells, padded with zeros to their prescribed balanced sizes. Denote the swaps by $W$. Independently choose a uniform four-subset in every block, collectively $S$. With $`a=2/(119db)`$, damping $`3/2`$ and entries giving (mass, efficiency), use

| Positions | Type A | Type B |
|---|---|---|
| Chosen four | $`(9a,1/2)`$ | $`(8a,9/16)`$ |
| Remaining three | $`(8a,3/4)`$ | $`(9a,2/3)`$ |

One logical cell gets A throughout and its partner B as specified by the sign. The total mass is one, $`9a=O(1/n)`$, the padding fits and the partition is sampled with the world before any independent experimental coins. Grant the tester $`S,W`$ and the other signs when testing one sign. Only disclose the partition to the policy at the chosen time.

At duration $t$ put $`v=t/n`$. The pinned physical bounds give active intensities comparable to $v$ and changes of order at most $`v^2`$ on changing type, since $`\eta p`$ is unchanged at each position. For any common-history pool with $`k\gt0`$ active sites, let $`k_j`$ be the number belonging to pair $j$. A flip of sign $j$ changes the mean by at most $`C k_j v^2`$. Both endpoint means are comparable to $kv$. Thus by (6) the sum over the $g$ comparisons of the local squared distances in this pool is at most

```math
 C m v^2 \sum_j(k_j/k)^2\le C m v^2. \qquad (7)
```

A pool with no active sites has identical law. For two independent pools add the squared-distance bounds by multiplying affinities. Only a factor of two is lost per paid bipartition even for asymmetric thresholds and very unbalanced pools.

## Expected duration and adaptive histories

Condition first on the independent tape and average over it at the end. Compare the distributions of the stopped records under neighboring signs, averaged over all signs, swaps, subsets and the uniformly chosen sign to reverse. Denote the resulting average **squared** distance by $`\overline h^2`$. Use a finite shot horizon first, padding stopped records. The following two steps keep the distribution of histories in the comparison.

1. For the blind record $X$, with its stopping decision, put $`\xi_{jl}=\sigma_j\oplus W_{jl}`$. The physical orientations are independent fair bits. Blindness implies $`I(\sigma_j;X\mid W,S,\sigma_{-j})\le I(\xi_j;X\mid S,\xi_{-j})`$ by adjoining $`W_j`$ on the left side of the semicolon and using the physical likelihood. Within each pair bound this vector information by summing the single-orientation informations given all others, by initial independence. By convexity each is bounded by the expected transcript KL to a resampled orientation. A replacement touching the pool changes its mean by at most $`C v^2`$, so the Poisson KL bound $`(u-u')^2/u'`$ costs $`O(v^3/k)`$ even granting full counts. At most $k$ replacements touch the pool. Summing both pools along the actual histories by the chain rule and using $`v^3\le tT^2/n^3`$ gives a total $`O(x T^2/n^3)`$ over all pairs. For fair binary alternatives, the squared distance is at most four times their information by the triangle inequality through the mixture and $`h^2\le D_{\rm KL}`$. Dividing by $g$ gives average squared distance $`O(x/B_0)`$ up to disclosure.
2. At each subsequent node, the local squared distance is weighted by the geometric mean of the two endpoint probabilities of reaching it. This follows by subtracting the sum of child affinities from parent affinity, including stopping and any padding. Bound this weight by the arithmetic mean. Relabel by sign reversal in the second summand, so both are averaged on the true histories. Now (7) applies simultaneously at each such history. Use $`v^2\le t T/n^2`$ and divide by $g$.

Consequently for finite $m$,

```math
 \overline h^2\le C(x/B_0+m y/H). \qquad (8)
```

For clarity, the two further inequalities imported from [cr-poisson (3)–(4)](../cr-poisson/converse.md#selection-and-concentrated-spending-after-disclosure) on **this same prior** are, for fixed large $K$,

```math
 \begin{aligned}
 \overline h^2 &\le C(x/B_0+y/L),\\[0pt]
 \overline h^2 &\le 4/K+C_K\left((x+y)/B_0+y(x+y)/H^2\right). \qquad (9)
 \end{aligned}
```

To use them, run this very policy on two full counts, locally discarding the unrequested information before taking any decisions. The durations and reported answers are unchanged. The first bound uses $`\sum_j k_j^2/k\le14b`$. The second uses exact cancellation of the total intensity change on a whole seven-site block and the information bound $`I(S;\mathrm{record}\mid \sigma,W,\mathrm{tape})\le C(x+y)/n`$. The pinned proof cuts each comparison just before its cumulative post-disclosure charge $`\sum t k_j/k`$ across both pools would exceed $`Ky/g`$. It charges the entire excluded subtrees, then controls the kept squared signed scores using the posterior divergence for that pair of cells. Thus (9) allows decisions that concentrate on sites chosen by the realized prefix. At $`y=0`$ the first-stage bound alone suffices.

## All unions

These distance bounds are uniform in the horizon. Finite worst expected duration bounds the average probability of an unfinished run by Markov, since each shot costs at least one. Equivalently apply testing with a fallback on unfinished runs and pass to the limit.

The maximum union distance between two answer lists differing on fraction $f$ of signs is $`f/119`$ by selecting the cells of positive difference. Nearest-list decoding in maximum answer distance, even for an inconsistent report, makes at most $`238\varepsilon`$ fractional sign errors on success. Its expected fraction is therefore at most $`1/3+238\varepsilon\lt 7/16`$. But $`\overline h^2\le1/64`$ makes mean neighbor total variation at most $`1/8`$, so even with the testing side information the mean fraction of errors is at least $`7/16`$.

Choose $K$ large, then $`x\le c B_0`$ for sufficiently small absolute $c$. Inequalities (8)–(9) force $`y\gtrsim H/m`$, $`y\gtrsim L`$ and $`y(dn+x+y)\gtrsim H^2`$ since $`H^2/B_0=dn`$. Splitting at $`y=H`$ and using $`dn\le H`$ gives

```math
 y\gtrsim \max\{L,H^2/(H+x),H/m\}.
```

For unrestricted steering the last term is zero. The argument uses a single shared assignment of physical parameters throughout. It places no independence, maximum density or deterministic duration restriction on the acquired masks.
