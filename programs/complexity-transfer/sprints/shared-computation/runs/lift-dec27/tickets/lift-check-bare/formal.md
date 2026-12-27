# Field coefficients and ordered ports

These are independent checks of two steps in the [pinned pyramid proof](https://github.com/amcnamara/research-complexity/blob/e31188d28ab4d4057ea30893667b7fe9f825dc01/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-bare/words.md). They use Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Neither needs an axiom about a lifting theorem or a bound on coefficient size.

## Arbitrary weighted terms

[FieldCount.lean](FieldCount.lean), theorem `Bare.masked`, takes a matrix $W$ on Alice words indexed by a finite site type $V$ and arbitrary finite column type $Y$. Let $A$ be the finite word alphabet on Alice's side. For term $i$ take arbitrary factors $`f_i(x),g_i(y)`$ over a field $K$. Assume their products sum pointwise to one. The only other condition is

```math
f_i(x)g_i(y)\ne0\ \Longrightarrow\quad W(x,y)=\sum_{S\in\mathcal F_i} c_{i,S}\prod_{v\in S}p_{y,v}(x_v).
```

The site functions can vary with the whole column. An empty family works when the test vanishes on the term. The implication need only hold where the term is nonzero.

Choose a distinguished letter $`z\in A`$. A tag is a word $`t\in A^V`$. It is allowed for $i$ if its coordinates different from $z$ are contained in a single member of $`\mathcal F_i`$. The theorem proves

```math
\mathrm{rank}_K W\le\sum_i\#\{\text{tags allowed for }i\}.
```

The proof factors $W$ directly through the pairs consisting of a term index and an allowed tag. At a single letter use a constant feature indexed by $z$ and one point indicator for each other letter. A function $p$ has constant coefficient $`p(z)`$ and point coefficients $`p(a)-p(z)`$. Products over the sites expand using exactly these features. A tag using a nonconstant feature outside the monomial has zero coefficient. Multiply the feature on the left by $`f_i`$ and its combined coefficient on the right by $`g_i`$. The matrix product is $W$ by the pointwise identity, even when terms cancel. Rank is at most the dimension of the intermediate space.

The application supplies disagreement as $`p_{y,v}`$. The logical answer determines the restricted polynomial on the term support. Under a uniform tag the nonconstant coordinates occur independently with probability $`1-1/|A|`$. This counting interpretation, the support calculation and the bound on its probability are by hand. The [parent's separate full-rank check](https://github.com/amcnamara/research-complexity/blob/e31188d28ab4d4057ea30893667b7fe9f825dc01/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-bare/Spare.lean) supplies the other side of the rank comparison when the top coefficient is one.

## Ordered interpolation

[Ports.lean](Ports.lean) checks the [given floor rule](https://github.com/amcnamara/research-complexity/blob/e31188d28ab4d4057ea30893667b7fe9f825dc01/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-bare/words.md#L86-L100) with signed integer division. The positive length $L$ is even in this application. The endpoints $r,s$ are odd, so write $`r=1+2a`$ and $`s=1+L+2b`$. At elapsed time $i$ the two forms in `Bare.affine` are

```math
r+i+2\left\lfloor\frac{i(s-r-L)}{2L}\right\rfloor
=1+i+2\left\lfloor\frac{(L-i)a+ib}{L}\right\rfloor.
```

* `ends` verifies arrival and departure. `unit_step` verifies successive positions differ by exactly one when $`|s-r|\le L`$.
* `ordered` takes two paths separated by at least two at both ends. It proves separation by at least two at every intermediate time. Neighboring ports of one split or merge attain the gap of two.
* `shift` proves the displacement bound for centers at distance at most $`F=8(D+1)`$, capacity $D$, pitch eight and $`L=4F`$. Here $D$ is the number of available slots in a block. `blank` excludes departures from other slots at both immediate neighbors of the designated rule.
* `floors` checks the final loss in passing from logical side $s$ to physical side $n$ for dilation $C$. If $`C\ge1`$, $`n\ge42C`$ and $`n-1\lt(s+1)C`$, then $`s\ge2`$ and $`n\le (2(s+1)-40)C`$. The logarithmic comparison is by hand.

The schedule, its size bound, the Boolean interpretation of the wires and the fixed answer map are hand arguments. The pin has its own [local Boolean checks](https://github.com/amcnamara/research-complexity/blob/e31188d28ab4d4057ea30893667b7fe9f825dc01/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-bare/Disagreement.lean).

## Replay

Run from the repository root with the pinned sibling Mathlib checkout.

```sh
set -e
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
cd lean
for f in FieldCount Ports
do
  "$HOME/.elan/bin/lean" --trust=0 -j 3 -DwarningAsError=true "../programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-bare/$f.lean"
done
```

The nine printed declarations use only subsets of `propext`, `Classical.choice` and `Quot.sound`.
