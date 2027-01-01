# A common face and a proper subface with the same hard word profiles

DUAL · [slack](../../../../../../OBLIGATIONS.md) · Fixed reversed-slot SWITCH $H$, [direct price simplex](../../../../MODEL.md) and [one-way and fixed-order checks](payment.md#1-price-and-controls). Use the [sign property](payment.md#2-one-orientation-per-word-on-each-normal-cone) and the detailed [prefix premise](prefix.md#3-which-comparisons-can-still-change) at `ba7cafe066ab78ca3b4d938cdc600990621c5666`. Take $`k=3r`$, $`d=\binom k2`$, $`L=r(r-1)`$.

**Comparison.** There is an actual mixture $`w_0`$ exposing a face $`F_0`$ of $H$ and a proper subface $`F_+`$ consisting, at its vertices, entirely of boundary-only winners. For $`u\le r`$, $`u/\log r\to\infty`$, one can arrange all the following simultaneously.

* Even restricted to the boundary-only vertices of $`F_0`$, [standalone linear charges](refit.md#3-every-separate-inward-repair-is-expensive-there) need nonnegative rank $`2^{\Omega(u)}`$. So does any contact test limited to the [comparison prefix](prefix.md) through $`d-2-u-\binom u2`$ rounds.
* On $`F_+`$ the minimum standalone rank is **one**. The same one charge works on a union of faces extending to a face with exclusively strict losers. All columns there and on every full winner have joint width at most $`\mathrm{xc}(H)+1`$ at one common dilation. This includes all words and actual gaps on the full simplex.
* Every one of these faces, including the strict one, has the **same** subset square in its [least-word profiles](columns.md#1-exact-equality-before-any-change-of-scale), up to positive column scalings. It has nonnegative rank $`2^{\Omega(u)}`$ before adding the gaps. This is no lower bound for the combined columns, as the second assertion illustrates.

In particular the face in the first assertion is fixed before the extra lift is chosen. The permission to change every factor on the full table remains open.

## 1. Keeping a spare label

Use $`p,q,U`$ and the fixed fillers of [the prefix argument](prefix.md#1-a-common-tight-span-and-its-complement), with $`|U|=u`$. Reserve $`l\in U`$. Restrict the common tight masks containing $l$ to use the pin $p$, removing the other choice $q$. They all have zero charge

```math
             H_l(w)=\frac1{r-1}\sum_{i\ne l}w_{il}-w_{pl}
                     =\Pr(l\in A,\ p\notin A).
```

Write $b$ for the slope of $`H_l`$. This is a nonnegative linear factor on **all** actual mixtures. In the cross equations at $l$ we lose only the pin exchange, since all filler exchanges and a nonzero total remain. Thus the span loses one dimension and has the additional equation $`y_{ql}=0`$. Take the new positive basis sum as before, reducing the dimension parameter by one. Omit just $`e_{pl}-e_{ql}`$ in the subsequent directions. The normalized suffix proof still applies. Use the tail on $`U\setminus\{l\}`$, of subset size $`s=\lfloor(u-1)/3\rfloor`$. Its difference from (2) of that proof has $`ql`$ entry zero and is still in the modified span. Both its full pair vector and (2) have zero charge.

Take $`w_0`$ to be the normalized centre from the modified [affine section](prefix.md#4-keeping-the-hard-table-in-the-affine-section). All chosen words are of mode $01$ with label sets $`V=\{p,q\}\cup X`$, $`X\subseteq U\setminus\{l\}`$. Use the choices of $X$ representing the shattered bits in that proof, including their auxiliary positions. The word slopes $`a_V`$ satisfy $`a_V^\top w_0=0`$. Their losses at the nearby actual rows in (4) there form the scaled square of size $`2^t`$ on each side with $`t=\lfloor s/40000\rfloor`$. All of these rows, including $`w_0`$, have $`H_l=0`$.

For $`F_0=H^{w_0}`$, every sufficiently close dual point can expose only vertices of $`F_0`$, by finiteness. The [local segment proof](prefix.md#5-charging-arbitrary-extra-lifts) therefore needs contact validity only for boundary-only vertices of this face. This proves the first prefix bound. Neither the affine comparisons used to choose the centre nor the centre itself depend on the extra test.

## 2. One line of dual contrasts

Let $T=[k]\setminus U$, take a fixed filler $`f\in T`$, and write $`D=\binom{|T|}2`$. Among masks in $T$ hitting $`\{p,q\}`$ once or twice, take any $D-1$ independent pair rows. Their existence follows from the same [facet span](payment.md#5-why-a-separate-payment-costs-exponentially-much), since $`|T|-2\ge2r-2`$. Let $`w_*`$ be their mean. Use the dual tests

```math
 y_*=w_*+\frac{e_{pl}-e_{pf}}{4d},\qquad
 y_\alpha=(1-\alpha)w_0+\alpha y_*,\qquad 0\lt\alpha\le1 .
```

They are signed combinations of actual rows by full pair span. Only the actual simplex supplies prices. Each entry of $`w_*`$ on $T$ is at least $`1/(D-1)`$ since the sole annihilator has all entries nonzero there. Thus $`y_*`$ is coordinatewise nonnegative, making every mode other than $01$ nonnegative. For mode $01$ with arbitrary indicator $v$ the change per unit perturbation is

```math
                 (v_l-v_f)\left(v_p-\frac1{r-1}\right).
```

It has magnitude at most one. Positive losses at $`w_*`$ are at least $`1/(D-1)`$. For a zero there, on $T$ the slope is a multiple of the two-pin slope and is nonzero. The multiple is positive by testing a mask in $T$ avoiding both pins. The negative coefficients identify the cut of the two pins, so the selected set in $T$ is those two pins or their complement. In either case the change is nonnegative. It is zero for every chosen $V$. This gives

```math
       a_x^\top y_\alpha\ge0\ \text{for all words},\qquad
       a_V^\top y_\alpha=0,\qquad
       H_l(y_\alpha)=-\frac{\alpha(r-2)}{4d(r-1)}\lt0.              \qquad (1)
```

Let $`F_\alpha=H^{y_\alpha}`$. For every vertex $`z\in F_\alpha`$, (1) implies

```math
                b^\top y\le a_x^\top y
                  \quad(y\in N_z,\ \text{all words }x).               \qquad (2)
```

Indeed the sign is strict at $`y_\alpha`$, and $`L(b-a_x)`$ is integral of one-norm at most $`4L+dU_0\le2dU_0`$. This uses the sign statement for integer normals in the supplied bound. In particular $`b^\top y\le0`$ throughout $`N_z`$ by the zero word, excluding full winners because some actual masks have positive charge. For sufficiently small positive $`\alpha`$ the face stabilizes at a subface $`F_+\subset F_0`$. All its vertices therefore win on the boundary. The inclusion is proper because full winners cover actual rows by closure of their regions.

At $`\alpha=1`$ the integer normal $`\mathbf1+16dL b`$ has one-norm at most $`d+64dL\lt2dU_0`$. Its reading at $`y_*`$ is $`L/2-4r(r-2)\lt0`$ and on every actual price is at least $L/2$. The same sign argument excludes actual winners in $`F_1`$ altogether.

## 3. Simultaneous payment and the two rank comparisons

By (2) the displacement $`b-a_x`$ is in the tangent cone of $H$ at every vertex in the union of the $`F_\alpha`$. Finiteness of the words and vertices gives one $`M\ge1`$ such that

```math
 z'=z+(b-a_x)/M\in H,\qquad
               M T_z+G_x=M T_{z'}+H_l.
```

On full winners use charge zero and the [original containment](../../reports/2027-01-01-exposed-list.md). Thus the same lift of $H$ plus one nonnegative factor pays everything claimed. This works even for the whole family of choices of centre, basis and fixed filler with the same $p,l$. One may take all choices of these two labels too by using at most $`k(k-1)`$ such factors and one choice per column. On the actual segment from $`w_0`$ towards a mask containing $l$ and missing $p$, the zero-word identity gives $`M T_z\ge H_l\gt0`$ away from the centre, with $`T_z\to0`$ simultaneously for all vertices of $`F_+`$.

**Least profiles on every face.** Fix one chosen $V$ and any $y$ among $`w_0,y_\alpha`$. Perturb $y$ by adding a sufficiently small positive multiple of the mean of **all** tight masks for $V$. These span $`a_V^\perp`$ by [the facet calculation](columns.md#every-nonzero-profile-in-the-list-is-a-facet), as $`2\le|V|\le r+1`$. The $V$ loss stays zero, and every profile not proportional to $`a_V`$ becomes strictly positive by (1) and nonnegativity on actual masks. Next approach this perturbed point from the negative side of $`a_V^\perp`$. By finiteness there is a vertex $z$ winning along such an approach, at the perturbed point and at $y$. Its least word must be proportional to $`a_V`$ since its loss at the perturbed point is at most zero. Its multiplier is at least one by comparison with $V$ on the negative side. In particular this vertex requires some nonzero charge in a standalone inward payment. Doing this for every $V$ proves the claimed least-profile lower bound on each face by (4) of the prefix note and the [rectangle count](https://arxiv.org/pdf/1307.3543v6#page=3). The one charge above attains standalone rank one on the union.

**Standalone cost at the larger face.** In the same argument starting at $`w_0`$, the chosen vertex is boundary-only by the negative-side sign and actual contact. Any standalone charge $`c_z`$ nonnegative on actual rows and permitting $`z+(c_z-a_x)/M_{zx}\in H`$ for every $x$ with $`M_{zx}\gt0`$ satisfies $`c_z^\top y'\le0`$ at the perturbed point $y'$ by the zero word. This point is a positive multiple of an actual mixture giving positive weight to every tight mask for $V$. Hence the charge vanishes on all those masks. It is a multiple of $`a_V`$, again with multiplier at least one by the negative-side inequality for $V$. This proves the same $`(3/2)^t`$ floor for **every** standalone choice on the boundary vertices of $`F_0`$. There is no such requirement on a general joint refit.

## Verification

[Subface.lean](Subface.lean) checks the exchanged coefficients, strict endpoint, gap, support vanishing and payment identities. The five reports used only `propext`, `Classical.choice` and `Quot.sound` at trust zero. [Exact controls](subface.py) check the extra equation and charges on 3,582 pure masks for $r=u=3,4,5$, yielding span dimensions 28, 54 and 88. They check 37,376 mode $01$ profiles at the dual endpoints, including 28 required ties, and the normal bounds. The external comparisons, limiting faces, full rank argument and adaptation of the asymptotic section are by hand. The [source and priority limits](prefix.md#checks-and-limits) continue to apply. The supervisor's [contact result](../../reports/2027-01-01-contacts.md) at `d7d32588790c955818066eabb5ff85c142033ed8` compares replacement points in a nested pair at free scale. Here one fixed body and **all words** are kept on specified subfaces. Priority and independent verification are open.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers
python3 -B "$d/subface.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Subface.lean")
node graph/github_math.cjs "$d/subface.md"
```
