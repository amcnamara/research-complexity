# What changes if every setting of the parameters must be promised?

The [construction](graph.md) varies independent data bits and lets the graph become mixed. Here is a limitation on removing that feature.

**Claim.** Fix unary records of width $`w=\lceil\log_2(m+1)\rceil+3`$. Each printed bit is constant or a literal of the raw independent bits. Suppose **every** setting gives a valid promised description, and on this family a list of $s$ literal products modulo two is exact. For $`s\gt8w`$, an exact integer list exists with

```math
 T\le2^s-2,\qquad L\le(3^s-1)/2-2^{s-1}.
```

In particular, an entirely promised literal image achieving either sharp conversion bound needs $`m\ge 2^{s/8-4}-1`$. This obstruction still allows exponential growth of mass. It gives no such saving for all unary families with mixed rows free.

## A monochromatic face after any restriction

Use the [affine three-step argument](https://github.com/amcnamara/research-complexity/blob/6579feed7ae7e5db0e347673b9cee6129c5e1043/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition/wires.md#why-three-successor-values-suffice-for-affine-maps). Write $`u=S(0),v=S(u),t=S(v)`$. After **any** partial assignment to data bits, some further assignment fixing at most $`8w`$ more bits makes the colour constant. At a chosen input, fixing a whole record costs at most $w$ raw bits. This also fixes which record to follow at the preceding step of a composition, since one unary output needs at most one earlier coordinate.

* If $`P(v)\ne u`$ somewhere, choose a witnessing coordinate $i$. Fix the traces computing $`P(v)_i,u_i,u_1`$. They use at most three, one and one records respectively. Throughout this face $u$ is a sink of the fixed colour.
* Otherwise $`P(v)=u`$ throughout the current restriction. If $`P(t)\ne v`$ somewhere, fix traces for $`P(t)_i,v_i,v_1`$ at a failing coordinate. This costs at most four, two and two records respectively. Throughout this face $v$ is a sink of the fixed colour.
* Otherwise $u$ and $v$ are distinct mutual tails and heads throughout. Indeed $`P(u)=0`$ and $`P(v)=u\ne0`$. Every unary map is affine over the binary field. Both sets of fixed points of the two compositions are closed under threefold XOR. Since zero is a tail and never a head, $`u\oplus v`$ is a nonzero tail, and being a head would force zero to be one as well. Thus $`u\oplus v`$ is an extra source. Fixing $`u_1,v_1`$ takes at most three records.

In every case the endpoint identifies the answer only because all remaining settings are promised. The result rules out a restriction to parity on more than $`8w`$ free bits. Even one unfixed parity bit would prevent the colour from being constant. In particular a full inner product image would fail by setting the second word to all ones.

## Why every sharp XOR expansion would give such a restriction

Pull the $s$ terms back to data cubes $`C_i`$. Consider their full intersection. If it is empty, the largest coefficient in the [integer expansion](costs.md#constructions-attaining-the-upper-bounds) disappears, saving one term and mass $`2^{s-1}`$.

Otherwise all literals are consistent at a common point. Suppose deleting a single term from the intersection leaves it unchanged. The equal cubes from these two subsets have coefficients $`(-2)^{s-1}`$ and $`(-2)^{s-2}`$. Merging them saves one term and mass $`2^{s-1}`$.

In the remaining case each term contains a literal whose raw variable occurs in no other term. Otherwise its deletion would leave the intersection unchanged. Keep one such variable per term free and fix everything else at the common point. The output on this face is parity on $s$ bits up to complementation, impossible for $`s\gt8w`$ by the previous argument. In both possible saving cases the resulting list uses only intersections of original printed terms. Merging on the image is legitimate because correctness is required there alone.

[projection_check.py](projection_check.py) tests this last dichotomy on every distinct nonempty-cube list up to order for three raw bits and two through five terms, and for four raw bits and two or three terms. It directly merges the expansion by satisfying masks or finds a full parity face in the truth table. All 190,116 lists passed. The trace argument and the general dichotomy are hand proofs.
