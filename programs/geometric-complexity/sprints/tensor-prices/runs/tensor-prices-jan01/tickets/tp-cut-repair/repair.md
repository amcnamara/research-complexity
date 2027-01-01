# Fixed-cone repair after testing the guarded sums

CUT · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. The universal polynomial bound remains **open**. Two restrictions on the method fail even on inputs close to the minimum exact price $B(n)$. One is to cut an existing lift without adding variables. The other is to separate the offending prices into convex sets avoiding genuine prices before accounting for their heights. The guarded test also distinguishes taking an exact half mixture from choosing any allowed inner body.

## Exact question and first missing bound

Use [condition (3)](../tp-cut-ever/ever.md#same-size-geometric-criterion) as of `0c6b20b2948260dc454261616e110d5b131a9c1d`. Let $a,b$ count the physical and homogeneous cone lift inequalities. Keep the body $P$, cone $C$ and all price lists fixed. A repair $`R\subseteq P`$ preserves the support of $P$ on **every** genuine mixture and misses every full maximizing face at a cone graph contact violating any word sign. Write $u$ for its least lift cost. Use $`r=\lfloor n/12\rfloor\ge6`$, $k=3r$, $`d=\binom k2=\Theta(D)`$ in pair coefficients.

Let $U$ be the vertices winning uniquely somewhere in the projected body and $J$ the bad graph contacts on a finite generating list of $C$. For rows $`(y,t)\in J`$ and columns $`v\in U`$ put $`A_{(y,t),v}=t-y^\top v`$. This matrix is strictly positive. Let $s$ be the least nonnegative rank after subtracting one common positive constant from its entries, keeping the remainder nonnegative. Set $s=0$ for an empty list.

```math
       s-1\le u\le a+s,\qquad
       u\le a+(b+1)(2^k+d).
```

For the first bounds see [the height and shifted formulations](separator.md#general-charge) at `90edaef9c8d7aaa0a7ea29ef51bb10fa92e41ab5`. For the last, take one strict-cone cut per potentially violated pair or mode $01$ sign. Intersect $C$ with that sign being at most minus a small positive multiple of a functional strictly positive on the pointed cone away from zero. Choose the multiple for the finite list of generators violating the sign. Each such constraint gives a cone of cost $b+1$, strict on $U$ off zero by (3). Together they cover $J$. The first unpaid bound is polynomial $s$ on these **actual** partially specified lists, or equivalently a polynomial lift of a cone covering $J$ and strictly above every mandatory vertex off zero. A negative word can depend on the generator.

The [fixed-cone payment](guards.md#fixed-cone-requirement) at `529207bdf758af98c31ecf78b1581a59fb29e9a7` interpolates all legal supports and uses the entire supplied cone. Every successful repair gives, after one finite dilation, one dictionary of width at most $b$ for the exact paired table on the resulting design. Boundary ties and losing vertices are included. The passage back from projected coefficients to a supplied physical lift costs at most an additional $a$ by intersection. No charge for bit precision or equations is assumed.

## What the examples decide

* [The guarded conflict cone](guards.md#simultaneous-conflicting-endpoints) exposes exponentially many mutually disjoint bad faces at once. Keeping the upper pair endpoint fails there. One node inequality per added prior interval together with a prior repair handles the sum.
* [Two sections](sections.md#comparison) at `6b6ab1bedafe2feaee620284e6835295dee5276e` go in the other direction. For an arbitrary prior, two additions chosen after seeing it have repair prices $`u_i\le u+O(D)`$ with $`u\le a+2(b+1)+u_1+u_2`$. The two reference laws keep the uniform pair probability and give shears fixing the boundary pointwise. A uniform guarantee over these sums would settle the question. The reduction does not require a repair to contain every old tied vertex.
* [The exact midpoint](midpoint.md#a-slice-of-the-midpoint) at `61a7398b57d9ba781d85323faf117cabeda8935e` retains an exponential face obstruction on the guarded family over any prior, at every positive weight on the winner hull $H$. There are cheap simultaneous repairs even containing the whole midpoint. Separately, [signed comparisons](levels.md#simultaneous-rounding-and-the-upper-inclusion) at `a1cbb87dcd111ed95758b3d1ec005a0aecce0121` give a linear lift between $H$ and $(9P+H)/10$ on the guarded body over a point. The extra conflict intervals allow weight $1/14$ with the stated conditional center. The half weight inside this sandwich remains open for the guarded case.
* [The projection count](dimension.md#a-necessary-resource) at `28c20af7c5802beb245f7cf472ea88d27a50a5ee` applies to every eligible inner body. On a [nearly optimal input](efficient.md#result) at `0d60dea5faab5e17c3512711c191d6dd2e0ea363` with $a+b=B+o(B)$, let $`\ell=\lfloor(d-2)/4\rfloor`$. Every $O(B)$-size repair lift needs at least $`(1/2-o(1))\ell`$ extra dimensions over one face. The supplied lift has none there. Adding $`\lceil\ell/2\rceil-1`$ variables suffices. Even polynomial cost requires a growing number of new variables.
* [All central cardinalities](layers.md#which-method-is-decided) at `be3add497c39607462f04edc13bd806188067978` force at least $`2^{3r}-2(27/4)^r`$ convex price tests individually disjoint from the genuine cone, even allowing fractions and alternative exposing prices. The general upper count is $`2^{3r}+d`$. On that input one $O(D)$-size cone in price and height covers the offending faces, with both supplied and repaired total price at most $B+O(D)$.

The dimension and price-test examples admit inexpensive unrestricted lifts. They give no improved lower rate for $B$ or the separate virtual price. The two-section test is a reduction, with no assumed control of the prior repair price.

## Verification

The eight linked arguments give local checks, source comparisons, search limitations and replay commands. The proof status is author derivation. Priority and independent review are open. In particular the polyhedral constructions, cost comparisons and asymptotic statements are hand proofs. The Lean files cover 30 selected implications at trust zero. Their axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. Reproduce the supplied controls, five exact-arithmetic scripts and eight Lean files from the repository root as follows.

```sh
set -e
p=programs/geometric-complexity/sprints/tensor-prices
d="$p/runs/tensor-prices-jan01/tickets/tp-cut-repair"
python3 -B "$p/controls.py"
for file in stress pairs faces layers levels
do
    python3 -B "$d/$file.py"
done
(
    cd lean
    export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
    for file in Guards Contact Dimension Truncate Layers Sections Corner Levels
    do
        "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$file.lean"
    done
)
```
