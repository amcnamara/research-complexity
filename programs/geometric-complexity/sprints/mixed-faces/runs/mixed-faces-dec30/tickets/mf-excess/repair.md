# Two anchors force a large repair even with hidden variables

**PAYMENT · [Slack](../../../../../../OBLIGATIONS.md) · Author theorem.** Use [the radial comparison](cones.md) at `821d6d25cf082cae16f37b7feefabec583a4c968`. Write $`M=M_k`$, $`q=\mathrm{xc}(M)`$, $`g=\mathrm{xc}(K_k)-q`$, $`d=m^2`$ and $`e=pm+2d`$. The anchors $a,b$ are equal mixtures over all labels. Both have $Y$ entirely zero. At $a$ all $X$ bits are zero, at $b$ all are one. Work in the affine hull of $M$. Denote its translated radial cone at $a$ by $`C_a=a+T_0`$.

## 1. A barrier to recovering the ordinary minimum by intersection

Suppose an arbitrary polyhedron $R$ with any real lift repairs the cone by sharing only displayed coordinates,

```math
 M=C_a\cap R.
```

There is **no** bound on equations, auxiliary coordinates or unbounded fibers within either description. Then

```math
 \mathrm{xc}(R)\ge (q-e)/2.                                      \qquad (1)
```

In particular at $`p=m`$, by the [ordinary block bound](../mf-payment/blocks.md) at `b208774fd70b0256e169c37a3b123368d24e4d56` this cost is $`\omega(pd)`$ for growing $`k\mid m`$. Even for an optimal lift of the cone, imposing independent additional formulations by the output alone cannot recover the body for a subcubic charge. The same applies if this intersection is only the active section of a guarded repair. By contrast, the table lift restores its deleted constraints with $`pr^2`$ inequalities on its **internal** variables.

**Facet test.** Every facet inequality of $M$ strictly slack at $a$ is valid throughout $R$. Pick a point in the relative interior of the facet. All inequalities defining the cone from incident facets are strict there. If a point of $R$ violated the given inequality, a short step towards it would still be in the cone and in $R$, contradicting the intersection. This also proves the statement for any formulation of $R$ after restricting to the affine hull for free. Conversely, any outer polyhedron satisfying these missing facet inequalities suffices to repair $`C_a`$. The description of the cone by the incident facets follows by testing a short step in the finite facet description of $M$.

Complement every $X$ bit. This is an affine involution of $M$ interchanging $a,b$. In the display it sends $`X_{ju}`$ to $`s_j-X_{ju}`$ and $`Z_{uv}`$ to $`Y_v-Z_{uv}`$. Thus the corresponding image of $R$ enforces every facet missing $b$.

**The facets that remain.** Any affine function on this display can be written on the affine hull as

```math
 f=\sum_j\left(\lambda_j s_j+\sum_u A_{ju}X_{ju}+\sum_v B_{jv}Y_{jv}\right)
      +\sum_{u,v} W_{uv} Z_{uv}.
```

Take $`f\ge0`$ on $M$ with $`f(a)=f(b)=0`$. Each constituent atom at each anchor gives zero. Thus $`\lambda_j=0`$ for every $j$. With $Y=0$ the first-bank linear form is nonnegative for all binary words at each label and vanishes on the all-ones word. Testing unit vectors gives $`A_{ju}=0`$ for all entries. Now fix a label and take $Y$ equal to the $v$th unit word. Taking $X$ to select precisely the negative entries of column $v$ shows

```math
 b_{jv}=B_{jv}+\sum_u\min(W_{uv},0)\ge0.
```

On the whole affine hull, $`Y_v=\sum_jY_{jv}`$. Consequently

```math
 f=\sum_{j,v} b_{jv}Y_{jv}
   +\sum_{W_{uv}\ge0} W_{uv}Z_{uv}
   +\sum_{W_{uv}\lt0}|W_{uv}|(Y_v-Z_{uv}).
```

Every displayed term uses an actual nonnegative cell or marginal sum on $M$, including all fractional points. The $e$ inequalities $`Y_{jv}\ge0`$, $`0\le Z_{uv}\le Y_v`$ enforce all such $f$ simultaneously. Thus using $R$, its image and these $e$ bounds reconstructs $M$. This proves (1). No facet classification or claim that all vertices of $M$ are binary is needed.

**Sharpness of the coefficient.** At $`k=1`$, $`q=4pd`$ by [Cells, Section 2](../mf-payment/cells.md#2-exact-rectangle-count-after-projection) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1`. The cone already imposes nonnegative label means and $`0\le Z_{uv}\le\sum_j\min(X_{ju},Y_{jv})`$. Use $R$ to impose $`X_{ju},Y_{jv}\le s_j`$ and, for each pair, introduce real variables $`z_{juv}`$ with

```math
 \sum_j z_{juv}=Z_{uv},\qquad z_{juv}\ge0,\qquad
 z_{juv}\ge X_{ju}+Y_{jv}-s_j .
```

In the intersection each label's lower endpoint is at most its upper endpoint, and $`Z_{uv}`$ lies between their sums. Split it in these intervals, independently per pair, to get the genuine one-bit tables. Conversely genuine tables meet both descriptions. This uses $`2pd+2pm`$ inequalities in $R$ and matches (1) to lower order at balance.

## 2. A comparison for every near-minimum lift

Consider **any** lift $Q$ of $`K_k`$ with $`q+g+\epsilon`$ inequalities. Restrict the output by $`H=0`$. Use LP duality to choose any one nonnegative certificate for each facet of $M$ in the restricted lift, modulo the equations. A tight row needs no positive constant. Define $`I_a`$ to be the union of the supports of the certificates of facets missing $a$, and $`I_b`$ likewise. Then

```math
 |I_a|,\ |I_b|\ge(q-e)/2,\qquad
 |I_a\cup I_b|\ge q-e,\qquad
 |\{i:i\notin I_a\cup I_b\}|\le g+\epsilon+e.                         \qquad (2)
```

Indeed drop all inequalities except those in $`I_a`$, keeping all equations. The new projection contains $M$ and enforces the required missing facets, so is a repair as above. Use the same argument for $`I_b`$. Keeping the union and adding the $e$ displayed inequalities recovers $M$ directly, proving the other two bounds. In particular the last count is $`O(d)`$ on **every** ordinary minimum at balance. If a stable replacement has $`o(pd)`$ excess, all but $`o(pd)`$ of the $`\Omega_\gamma(pd)`$ distinct broad responsive slots in [the loss argument](cones.md#2-why-the-lost-set-is-large) must also occur among these ordinary facet certificates, for **every** choice of certificates.

At one anchor let $N$ be the number of positive slacks at a chosen lift of $a$. At least $`(q-e)/2-N`$ slots in missing-facet certificates still vanish there. More precisely, let $`I_0`$ be the union of the supports of the chosen certificates for facets incident to $a$. Their homogeneous parts certify the cone using only these slots. In detail, keep the homogeneous equations and those homogeneous inequalities. Every direction projecting into the radial cone has a witness by scaling differences of lifts. Conversely the certificates enforce every incident homogeneous facet inequality. Therefore with $`t=\mathrm{xc}(T_0)`$,

```math
 |I_0\cap I_a|\ge t-(q+e)/2-g-\epsilon .                             \qquad (3)
```

These are simultaneous uses in ordinary certificates, independent of a choice of payment multipliers. Each bound remains true after any common flip of the anchor pair, including a swap of banks with the corresponding change of coordinates.

**Limit.** A radial lift can be repaired by coupling its auxiliary variables to new constraints. In that case the independent $R$ in (1) need not exist at that cost. Likewise a slot in $`I_a`$ can vanish at the anchor, and membership of a responsive slot in the union in (2) need not determine its contribution. This leaves both a large deficit and a large overlap possible. Neither (1) nor (2) gives an unconditional positive additive excess for unrestricted redesign.

## Checks and scope

[Repair.lean](Repair.lean) checks the complementary-corner implication, a full finite column bound, the two-copy inequality and the count outside the union. At trust zero Lean 4.19 reported `propext`, `Classical.choice` and `Quot.sound`. [repair.py](repair.py) enumerates 3,928 valid signed affine rows in a finite box including 144 tight at both anchors, 1,225 column tests with 179,968 aggregate readings, and 33,275 reconstructions at a single pair. The general projection, duality and sharpness arguments are hand proofs. Search limits and independent status accompany the handback.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-excess
python3 -B "$d"/repair.py
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Repair.lean")
node graph/github_math.cjs "$d"/repair.md
```
