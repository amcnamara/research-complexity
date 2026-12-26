# Reading many products from the same visible segments

COINS · `rep-dec25/cr-projected-pair` · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC · candidate lemma

Fix $`K\ge2`$ and $`\delta=2^{-32}`$. Use the [component-degree powers](../cr-fixed-contrast/power.md#truncate-by-component-degree) at `4e603a4985f1aa52eb56efe98ee18d2c50711bac`. A mark is the exponent of a vertex variable in the Taylor expansion of the normalized hidden contraction raised to $p$ near one. Retain a monomial precisely if **each** connected component of the positive marks has mark sum below $K$. Substitute $`\delta`$ for every vertex variable to obtain $`A_p`$. The construction below is for this cutoff.

**Claim.** For exponent tuples of length at most $m$ and a desired degree $`G\ge1`$, use

```math
\ell=K-1,\qquad R=m\ell^2+1,\qquad D_0=mR,\qquad N=D_0+G . \qquad (1)
```

There is one legal tree of $`O(NK)`$ Boolean leaves and bond at most two, consisting of $N$ independently activated segments with unmarked spacers. For every polynomial $F$ of ordinary degree at most $G$ in the elementary symmetric functions $`e_1,\ldots,e_m`$, there is a linear functional on visible **word values** taking $`\prod_i A_{p_i}`$ to $`F(e_1(p),\ldots,e_m(p))`$ simultaneously for all exponent tuples $p$. Pad by zeros. The functional takes the constant one to $`F(0)`$. It only uses words activating at most $G$ segments. With another block held fixed across an unmarked spacer the same functional multiplies the result by that block's own product of powers.

Here is the useful difference from the [supervisor's segment argument](../../reports/2026-12-26-093558-splits.md#interpolation-using-only-visible-inputs) at `cf79596a96f026b0d1ace651298339fd49e3b0ca`. Instead of provisioning $G$ disjoint grids, we use **one** pool, avoiding only the nodes already selected in a given product. The additive cost $`D_0+G`$ permits $m$ near $`n^{1/4}`$ while $G$ is larger than $`\sqrt n`$. This is interpolation for a lower bound. There is no claim of a short circuit computing the functional or of stable numerical extrapolation.

## A curve of legal settings

Choose $N$ distinct real numbers $t$ in $`[1/4,1/2]`$. On a comb segment for $t$, let $`x_j`$ be the observed bit at the side leaf of site $j$. Use fair hidden signs $`\sigma_j`$ between consecutive sites and let $`\sigma_0=\sigma_\ell=1`$. The table before the constant divisions to implement uniform averages is

```math
1+\delta H_j,\qquad H_j=t x_j(1+c_j\sigma_{j-1}\sigma_j),\qquad
c_1=t^{R-\ell},\qquad c_j=1\quad(j\gt1).
```

Use a deterministic side leaf selecting the specified bit. Other incident indices are trivial. Thus $`0\le H_j\le1`$ with actual minimum zero. The ratio bound includes all joins and the root. Make a chain of such segments separated by constant-one internal sites with dummy leaves, ending with a trivial leaf. The independent-sign average with mark variables $`y_j`$ gives

```math
\prod_j(1+t x_j y_j)+\prod_j(t c_j x_j y_j).
```

Indeed a selected sign term forces its neighbor to be selected, or the average vanishes. When all bits are zero the response is one. When all are one, the second product saturates the allowed degree $`\ell`$ on a connected component. In a power of the whole expression it can occur just once, with no other marks on the segment. Its contribution is therefore $`p\delta^\ell t^R`$. The first product alone has truncated power $`B_t(p)`$ with $`B_0(p)=1`$ and degree at most $`\ell^2`$ in $t$, since each site has mark at most $`\ell`$. Spacers have local perturbation zero, so all powers multiply independently across segments, including after truncation.

One active segment thus returns, on the whole tuple,

```math
P_p(t)=\prod_{i=1}^{m}\left(B_t(p_i)+p_i\delta^\ell t^R\right),\qquad
\deg_t P_p\le D_0,\qquad
[t^{jR}]P_p=\delta^{\ell j}e_j(p). \qquad (2)
```

For the coefficient statement, after choosing $a$ second terms, all remaining degree is less than $R$. Only $`a=j`$ can contribute and then all the other factors contribute their constant terms.

## Why one pool suffices

On a word activating a subset $S$ the response is $`\prod_{t\in S}P_p(t)`$. To obtain a product of $`g\le G`$ coefficients of (2), successively expand coefficient extraction by ordinary univariate interpolation using $`D_0+1`$ as yet unselected nodes. In each summand fix the selected node before expanding the next extraction. At the last step at most $`g-1`$ nodes have been used. This leaves at least $`D_0+1`$ choices. Consequently the entire expansion uses only products on sets of distinct nodes. The weights depend on the requested coefficients and the original grid, never on the exponents. Divide by the constants in (2), use the all-off word for the empty product, and take linear combinations. Taking the zero tuple confirms the assertion for one.

This step is an instance of classical symmetric Lagrange interpolation. In [Krick, Szántó and Valdettaro, Proposition 2.3](https://mate.dm.uba.ar/~krick/KrSzVa2016.pdf#page=5) use $g$ variables, individual degree bound $`D_0`$ and $`D_0+g`$ nodes for the symmetric polynomial $`\prod_{i=1}^g P_p(t_i)`$. [Theorem 1.1 and the historical discussion here](https://arxiv.org/pdf/2501.18507#page=2) also give the distinct-node statement. The new application is the segment curve in (2) and the budget it makes possible for testing projected coordinates.

## Checks

[Probe.lean](Probe.lean) proves over any field that a finite linear combination vanishing on every activation of size $g$ also vanishes on every product of $g$ chosen coefficients under the additive node budget. It proves this directly by fixing $`g-1`$ distinct nodes, using the root count on the remaining nodes, then inducting. The theorem works on any finite list of tuples, including the zero tuple with an arbitrary weight. At trust zero it uses `propext`, `Classical.choice` and `Quot.sound`. [probe.py](probe.py) uses two-site segments with $`K=3`$, exact rational sign averages, the stated $`\delta`$, two exponents and three simultaneous activations among 21 nodes. Nine products of elementary functions agree exactly, each expanding over $`19^3=6859`$ ordered choices before combining repeated sets. The general segment identity and its use in the circuit model are hand arguments. Run with Lean 4.19.0 and the built sibling Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
ticket=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-projected-pair
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Probe.lean")
python3 -B -Werror "$ticket/probe.py"
node graph/github_math.cjs "$ticket/probe.md"
```
