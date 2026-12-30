# Which dependencies must move at an intersection?

Use the notation of [the contact test](contact.md) and natural logs. The following counts charge a physical inequality only once. They apply on every independent box, and a version already applies at fixed positive weights. They are separate from the [numerical rank test](branches.md).

## From an entire patch to a smaller contact

For a patch $f$ over $F$ put

```math
 H_f=\{(u,\alpha)\in U\times\mathbb R^b:\space
      \pi^*u=\sum_\ell\alpha_\ell a_\ell,\space
      \alpha_\ell=0\text{ for }\ell\notin I_f\},\space
 \qquad \nu_f=|I_f|-\mathrm{rank}\{a_\ell:\ell\in I_f\}.
```

By (2) this space projects onto $W_F$ with kernel dimension $\nu_f$. Suppose $G\subset F$ has relative codimension $c$ and $g$ is a patch over $G$ with $f\subset g$. Then $H_g$ is obtained by zeroing the coordinates in $I_f\setminus I_g$ in $H_f$. A basis of these coordinate functionals restricted to $H_f$ has size

```math
                       c+\nu_f-\nu_g .                               \qquad (19)
```

Thus **just that many indices** specify the subspace inside $H_f$. They recover $G$ by projection and intersection with $K$, since $K\cap W_G=G$. They even recover $g$, since the union of coefficient supports in $H_g$ equals $I_g$ by the positive multiplier observation after (2), and the tight set recovers the entire lifted face. The difference $\nu_f-\nu_g$ is exactly the rank of the projection of the dependencies on $I_f$ onto the released rows. Dependencies restricted to persistent rows are free in (19). The differences telescope on any compatible flag.

Allow arbitrary changes of patch. Let

```math
 H(F)=\sum_{f\text{ over }F} H_f,\qquad
 \Delta_F=\dim H(F)-\dim W_F .
```

By (3) every $H_g$ over $G$ lies in $H(F)$. Thus $H(G)\subseteq H(F)$, and zeroing outside $I_g$ in $H(F)$ recovers exactly $H_g$. This costs

```math
 c+\Delta_F-\nu_g=c+(\Delta_F-\nu_f)+(\nu_f-\nu_g)                    \qquad (20)
```

indices, taking any compatible ancestor $f$ in the last expression. The excess over $c$ is again a rank on actual coordinates, now the rank outside $I_g$ of the kernel of the projection from $H(F)$ onto $W_F$. No index for the ancestor patch is needed here.

## A version for the row functions actually used

Discard rows tight everywhere on the lift. Fix **any** one choice of nonnegative optimal multipliers at each relative interior price of $F$, for example those given by the row factors in a common table. Denote these by $\sigma(w)$, scaling from unit prices by homogeneity. Let $H$ be the linear span of $(w,\sigma(w))$ on this domain and put $d=\dim H-\dim W_F$. Equivalently, $d$ counts independent scalar multiplier functions modulo linear functions of the prices, by taking the rank of the joint coordinate functions. No continuity, minimum-support rule or global agreement between dual representations is assumed.

Given a patch $g$ over $G$, the subspace of $H$ obtained by zeroing outside $I_g$ projects **onto** $W_G$. Containment follows from (2). For the reverse, approach prices exposing $g$ by the chosen interior prices of $F$. The multipliers stay bounded near each such price. Indeed at any fixed relative interior point of the lift all retained inequalities have positive slack, and their slacks times the multipliers sum to the support deficit of that point, bounded on convergent sequences of tested prices. A polyhedral support finite there is the maximum of finitely many linear forms there, by writing the polyhedron as a polytope plus its recession cone. Every limit of a convergent subsequence is optimal at the limiting price and supported on $I_g$. All such pairs belong to the closed linear space $H$. The prices exposing $g$ span $W_G$, proving the assertion.

The same argument works restricted to the homogeneous slice $X=\lambda\bar X$ for **any** fixed interior $\bar X$. Replace $F,G$ and their spans by the sliced contacts and spans, and use any optimal face $g$ exposed on a relatively open part of the sliced $G$. Its directions contain $V_G$ of the original contact and annihilate the sliced span. Thus the projection inside the sliced parent lies in the sliced span, since the sliced span is the intersection of the original span with the slice space. Indeed the slice meets the relative interior, by using strict internal splits. Each free block still contributes its full internal zero-sum space, so the relative codimensions are unchanged.

Consequently for each $G$ a subset of at most $c+d$ coefficient indices determines $G$ even in this last model. More precisely, the number needed equals $c$ plus the rank outside $I_g$ of the kernel on $H$. Here we recover only the contact. Different multiplier choices may give different subspaces.

## How much rank this requires

For $0\le u\le b$ let $B_b(u)=b H_2(\min(u/b,1/2))$, where $H_2$ is binary entropy in nats. For any distribution on a finite family of contacts $G$ at one relative codimension $c$, choose patches and ancestors as above. Writing $\mathcal H$ for entropy gives

```math
 \begin{aligned}
 \mathcal H(G)&\le\mathcal H(f)+B_b(c+\mathbb E[\nu_f-\nu_g]),\\[0pt]
 \mathcal H(G,g)&\le B_b(c+\Delta_F-\mathbb E\nu_g),\\[0pt]
 \mathcal H(G)&\le B_b(c+d).
 \end{aligned}                                                       \qquad (21)
```

Extend $B_b$ constantly beyond $b$. The last line also holds with $d$ replaced by the expected kernel rank outside $I_g$ for the chosen multipliers. Indeed an index subset of expected size at most $u$ has entropy at most $B_b(u)$ by summing the individual bit entropies and using concavity. Apply this to (19) and (20) and to the row-function version. Alternatively the number of distinct records of size at most $u$ is at most $`\sum_{j\le u}\binom bj`$. Either argument permits arbitrary subdivisions, even on lower-dimensional intersections.

Suppose $F$ retains the blocks of [the pair test](branches.md) with $t',p',q'=\Theta(n)$, and put $M=p'+q'$. Split each of the $t'$ blocks into $h=\lfloor n/\log n\rfloor$ ordered mixed pieces, with a fixed different left and right marker in each piece at each selector. For large $n$ there are enough labels. Each other label chooses its piece independently. These are distinct contacts, because the payment between a label and its opposite marker is free precisely in its own piece. Hence

```math
 c=t'(h-1)=o(D),\qquad
 \log N=t'(M-2h)\log h=(1-o(1))t'M\log n .                            \qquad (22)
```

Take uniform contacts. At $b=O(D\log D)$ the following are necessary for **each** such parent.

1. Every choice of the actual multipliers has $d=\Omega(D\log D)$, even on any one fixed interior weight slice. For all but an exponentially small fraction of the $N$ children this much kernel rank must be visible outside $I_g$, for **every** choice of the child patch, with the exceptional family allowed to depend on the multiplier functions. Indeed choose a sufficiently small constant $\epsilon$ so that $B_b(c+\epsilon D\log D)$ is below half the entropy in (22). All children admitting even one cheaper record are counted by subsets of that size, at most $\exp(B_b(c+\epsilon D\log D))$ by the entropy bound on a uniform record. The same statement holds for $\Delta_F-\nu_g$ in the full model.
2. Either the ancestor label has entropy $\Omega(D\log D)$, or the **mean rank lost on released rows** is $\Omega(D\log D)$, in the sense that the larger of the two has this order. This holds for any choices. In particular a subexponential number in $D\log D$ of parent patches forces the rank loss on almost all children, by the same count times the number of patches.
3. If any such rank upper bound is $o(D\log D)$, with $\mathcal H(f)=o(D\log D)$ needed only for (19), then $b=\omega(D\log D)$. More quantitatively suppose the corresponding excess in (21) is at most $\alpha n^2$ for a fixed $\alpha\gt0$ and the same entropy proviso holds. By $B_b(u)\le u\log(\mathrm e b/u)$ for $0\lt u\le b/2$ one obtains
```math
 b\ge n^{\,2+t'M/(\alpha n^2)-o(1)}.                                \qquad (23)
```
The regime $b\le 2(c+\alpha n^2)$ is already excluded by the elementary entropy bound $b\log 2$. In particular an upper bound $(1+o(1))t'M$ on the excess gives $`n^{3-o(1)}`$.

This is an author deduction. The [local basis count](../merged-fan/incidence.md) charges whole active bases and the [block test](../wall-bases/result.md) controls local cone covers after exceptional rows and dimensions. Here dependencies entirely on persistent rows cancel, and one can measure the dimension of the **supplied functions** on the parent. A bound on that dimension does not follow from counting patches. Even the [uniform incidence control](incidence.md) can require high dimension under (21). The inequalities alone give no strict improvement over counting without extra information.
