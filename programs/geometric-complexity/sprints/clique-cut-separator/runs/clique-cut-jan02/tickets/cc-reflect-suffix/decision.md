# How accurately must one list pay the decrease?

**REFLECT · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** At one inverse square root threshold, an approximate payment recovers an exact payment at a positive shift on the full signed grid. Every fixed smaller exponent admits a polynomial list even on **all distinct words**. At the threshold, that universal construction fails for every choice of products. On the actual disjoint lists, exponential variation in individual factors is necessary even after removing close pairs and allowing arbitrary exceptional entries. **The unrestricted number of products remains open.**

## First result to check

Take the [registered grid](../../../../MODEL.md#the-registered-test). Use either the [packed integer](https://github.com/amcnamara/research-complexity/blob/3ac2b7c461fa173cab9af3b5405c8818bac71e6a/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect/packed.md) of the decoded array or the original reflected position translated and divided by two. Write $D$ for squared differences. Allow a single list $P$ of $u$ real nonnegative products at one common $`\epsilon\gt0`$ per size. Use every required row against every forbidden column.

[Theorem and proof](threshold.md) · [finite checks](threshold.py) · [formal steps](Threshold.lean)

* If $`|P-(D-\epsilon)|\le\epsilon/\sqrt{u+4}`$ entrywise, there is an exact list for $`D-\epsilon'`$ with $`\epsilon'\gt0`$ at width at most $`u+2(u+3)^2+1`$. At tolerance $`\epsilon/(2\sqrt{u+3})`$ the extra cost is at most $`4(u+3)+1`$.
* If the tolerance is $`\epsilon/(u+4)^\alpha`$ for fixed $`0\le\alpha\lt1/2`$, polynomial width always suffices at each $`0\lt\epsilon\le1`$. Randomly partition the digits into two parts, pay for one final parity disagreement per part, and average one fixed polynomial list of partitions over all input pairs. Some list works by simultaneous concentration over the difference patterns.
* At the endpoint a guarantee for all unequal pairs in a common set of $M$ positions requires $`(u+3)^2\ge M`$. This last condition is stronger than the actual observation schedule. The proof uses the missing diagonal only for this control.

The repair selects $`h^2`$ residual rows with $`h=u+3`$. Each other residual row is a combination with coefficient one-norm squared at most $`h+1-1/(h^2-h+1)`$. Splitting by coefficient sign absorbs the errors and leaves a **strictly** positive reserve. Check the last inequality and the fact that the selection uses the residual of the *given* list. There is no bound on the precision of its real coefficients or an efficient procedure assumed for finding a good list.

For exact recovered width $v$, the cost in inequalities is $`v+4N`$ in packing or $`v+6N`$ on the original strings, with the cube included. The previous [comparison (8)](https://github.com/amcnamara/research-complexity/blob/3ac2b7c461fa173cab9af3b5405c8818bac71e6a/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect/packed.md) and the [checked grid transfer](https://github.com/amcnamara/research-complexity/blob/0229dcfad04f55ed1f5223e97474fc43c76e6d8e/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-grid/review.md) give both growth equivalences through one separator, one competing lift and one dictionary for all mixtures. This retains every zero name, cancellation, strict boundary sign, free corner, common winner, tie and strict loser. The comparisons are nonuniform. No direct lower rate on the mixture or cancellation prices follows.

## Which comparisons can be dropped?

1. [Window theorem](window.md). Require payment only if some bit differs in a specified suffix. Logarithmic length is cheap. For any superlogarithmic length polynomial price is already equivalent to polynomial full price. The analogous quasipolynomial distinction is between polylogarithmic length and length growing faster than every fixed power of the logarithm. This works also on any packed interval and any specified set of physical positions. More copies than residual rank force an untested column strip to agree exactly. For the endpoint tolerance use more than the square of that rank bound.
2. [Exact ties](copies.md). Two pinned labels let the smaller signed problem occupy any prescribed band in the larger fields. Every designated loss is scaled exactly. Even errors on $`2^{2L-L^{7/9+\delta}}`$ arbitrary comparisons for fixed $`0\lt\delta\lt2/9`$ leave the growth equivalences unchanged, where $L$ counts packed bits on decoded arrays or raw bits on names.
3. [Interior comparisons](interior.md). With a fixed background subtracted to recover old word losses, require products only on positive arrays away from ties, at genuine rows interior to the cone, for numerically separated pairs differing in close to half the digits on every long interval. At the same time allow $`2^{2L-L^{2/9+\delta}}`$ arbitrary exceptions for fixed $`0\lt\delta\lt7/9`$. Even this test at the [endpoint tolerance](threshold.md#paying-for-the-full-comparison) gives the same polynomial and quasipolynomial decisions. A power below $`2/9`$ in this **ambient count** would allow erasing the whole promise. The large readings in this version can be positive at old ties. The proof recovers the exact smaller lift before using the grid theorem.

## What prevents a local repair?

The [initial interpolation](https://github.com/amcnamara/research-complexity/blob/3ac2b7c461fa173cab9af3b5405c8818bac71e6a/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect/loads.md) had a final paying block. The [switch family](switch.md) forces agreement on a proposed block while moving the disagreement elsewhere. A prefix-independent allocation across short blocks requires exponentially many products. But [batching the switches](context.md) permits one polynomial list on that entire section. [Two parity halves](replacement.md) even permit replacing every comparison touching a second structured code at unchanged shift and additive linear cost. These controls leave the rectangle outside the codes unpaid.

On the [parity section](walsh.md), the context and word each have $m$ bits. A low-width list must already have individual factors of ordinary rank $`2^{\Omega(m)}`$ under every nonnegative completion on that split. The [mean square argument](energy.md) retains an exponential obstruction at the endpoint tolerance on almost every interior copy, including the exceptions above. The bound concerns variation inside the individual factors, a resource allowed to be large.

[Simultaneous signed formulas](signed.md) remove the need for nonnegative extensions for the count construction. Each factor may read the whole context, up to $s$ individual word bits adaptively and a polynomial of degree $d$ in the number of jointly marked coordinates. For $`s+d\le m/128`$ no width suffices on the full parity section at the endpoint, even granting additional products such as fold corrections. A polynomial rank continuation on one side alone was already possible. Allowing linear degree on the other side recovers the count lookup on that section.

## Decision and evidence

These arguments settle the block, accuracy and count tests as stated. The [rank tradeoff](energy.md) survives arbitrary replacement and shift choice. To advance the unrestricted price now requires either a promise-dependent list meeting the endpoint tolerance on the retained comparisons or a constraint on such lists that charges width even for arbitrary individual functions. In particular exponential rank across a split of **one** factor does not by itself charge exponentially many products. A distinct next test would be whether low ordinary ranks on both sides with fully arbitrary **signed** extensions force a similar mean square obstruction, without the count model. A failure there would delimit the role of nonnegative extensions.

The [source comparison](threshold.md#comparison-and-verification) credits the row selection and random parity estimates. The [signed comparison](signed.md#sources-and-verification) identifies the discrete root pairing precedent. Each note records its dependencies and evidence separately. No priority or independent verdict is claimed. The checked grid comparison is inherited. These new global proofs are by hand.

The sprint controls, all ten Python files and all nine Lean files replayed. The 39 declarations at Lean 4.19.0 trust zero reported only `propext`, `Classical.choice` and `Quot.sound`. The formal steps and finite checks are scoped in the individual notes. They do not verify the full transfer.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect-suffix
python3 -B programs/geometric-complexity/sprints/clique-cut-separator/controls.py
for file in "$d"/*.py; do python3 -B "$file" || exit 1; done
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  for file in "../$d"/*.lean; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$file" || exit 1
  done)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
