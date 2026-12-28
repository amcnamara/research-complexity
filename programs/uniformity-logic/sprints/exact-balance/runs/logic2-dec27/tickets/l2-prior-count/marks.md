# Fixed colours and a bounded number of names

PRIOR · [Realization](../../../../../../OBLIGATIONS.md) · Source comparison, with a test of what a lifted model count observes

## Fixing the input colours costs one division per row

Use the statement of [COUNT, §4](https://github.com/amcnamara/research-complexity/blob/e7af61d56f389c888ed85fada41bb2dbdcdeb6ad/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-four/count.md). For one fixed finite nonempty palette and a histogram $h$, write $`a_c`$ for the number of roots of colour $c$. This is a sum of entries of $h$, even when all edges on the rim and the ambient degrees are recorded. Let $`N(h)`$ count pairs of a simple subcubic graph on $`[n]`$ and a colouring with histogram $h$. The number with a particular prescribed colouring $`\chi`$ is

```math
 N_\chi(h)=
 \begin{cases}
 N(h)\,\prod_c a_c!/n! & \text{if }|\chi^{-1}(c)|=a_c\text{ for every } c,\\[0pt]
 0 & \text{otherwise}.
 \end{cases}
```

Every permutation taking one such colouring to another gives a bijection between the graph sets by relabelling. There are $`n!/\prod_c a_c!`$ assignments. Reverse the conversion with one canonical assignment for each colour population, polynomially many for a fixed palette. The empty size has one empty pair. The calculation assumes we have **labelled** counts of **decorated** histograms. Forgetting the palette in the observation, using arbitrary weights depending on individual labels or counting unlabelled isomorphism classes changes the argument.

There are at most $`(n+1)^d`$ rows for fixed type count $d$. Lists of at most three neighbours per vertex show that each count, as well as each factorial, uses $`O((n+1)\log(n+2))`$ bits. Exact multiplication and division cost polynomial bit time on unary size. No independently chosen colouring for each centre is needed.

## What a fixed logical lift buys

For a mark sentence $`\theta`$, write $`b_G`$ for the number of successful singleton choices on **one** graph $G$. With $k$ named distinct singleton predicates, one copy of the sentence per predicate, and the same adjacency relation, a model count gives

```math
 M_k=\sum_G (b_G)_k,\qquad
 \sum_G z^{b_G}=\sum_{k=0}^n \frac{M_k}{k!}(z-1)^k .
```

Here $`(b)_k`$ is a falling factorial. Simplicity, symmetry and degree at most three all fit two-variable logic with counting, denoted by $`C^2`$. [Kuželka, Definition 3](https://arxiv.org/pdf/2007.05619v3#page=5), [Proposition 4](https://arxiv.org/pdf/2007.05619v3#page=8) and [Theorem 4](https://arxiv.org/pdf/2007.05619v3#page=17) ([JAIR](https://doi.org/10.1613/jair.1.12320)) give polynomial time in domain size and rational weight encoding length for fixed syntax and extraction of fixed relation counts. This suffices for each fixed $k$. [Tóth and Kuželka, Theorem 1 and Appendix A](https://arxiv.org/pdf/2404.12905v2#page=4) distinguish operation counts from bits. [Sun et al., Theorem 2](https://arxiv.org/pdf/2605.03391v1#page=20) allow modulo counting as well. In these bounds the normal-form parameters enter the exponent. In particular the cell vocabulary for the tuple construction must already realize $k$ different singleton profiles.

[COUNT's coefficient comparison](https://github.com/amcnamara/research-complexity/blob/8720ad4e15b55732b1d611c4f9662ae149e21c50/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count/coefficient.md) accounts for inversion once **all** moments are available. Its full-population separation changes the sentence with the truncation. Naming one predicate for all successful vertices instead requires imposing its pointwise definition. Replacing $`F(t)`$ by $`t=r`$ while quantifying over the prospective mark $r$ can require a third name. A cardinality test on an unconstrained predicate does not supply that definition.

## A test with one fixed sentence and all relabellings

This strengthens the [fixed-block parity control](https://github.com/amcnamara/research-complexity/blob/cfb276cfacc3a7dd84b8a1682f27081df890e7f5/programs/uniformity-logic/sprints/exact-balance/CONTROL.md#matching-many-moments-on-actual-graph-families) in two ways. The two populations are closed under all relabellings, each graph has weight one, and the observations may include the entire $`C^2`$ theory with the indicated names. The restriction to two externally chosen populations remains important.

Use the ordinary two-variable, rank-three test for a triangle through a singleton.

```math
 \exists x\big((\exists y\, (F(y)\wedge E(x,y)))\wedge
      \exists y\, (E(x,y)\wedge\exists x\, (F(x)\wedge E(y,x)))\big).
```

Take the following two connected cubic components on eight vertices.

* $A$ is an eight-cycle with all opposite pairs joined. There are no triangles. A rim edge belongs to one square and an opposite edge to two, since a square uses two opposite edges joined by two rim edges. Hence the rim is invariant. Its dihedral group of order 16 preserves the extra edges too.
* $B$ consists of two copies of a complete graph on four vertices with one edge deleted in each copy. Join the two pairs of degree-two tips by a matching. Every vertex belongs to a triangle. Edges outside triangles identify the matching, so the two diamonds may be exchanged, their pairs of central vertices swapped independently and their tips swapped simultaneously. The group again has order 16.

For positive even $m$, take all labelled disjoint unions of $m$ such components. Split by parity of the number of $B$ components. The difference of their vote polynomials, even minus odd, is

```math
 \frac{(8m)!}{16^m m!}\,(1-z^8)^m .
```

Indeed each unordered partition of the labels into groups of eight has $`8!/16`$ choices per group once its kind is fixed. For exact half the number of $B$ components must be $`m/2`$, hence just one side admits a witness.

**Indistinguishability.** Fix any ordered tuple of fewer than $m$ singleton names. Take the component with least minimum label among the untouched components. Exchange its kind using a fixed bijection of the equally many labelled realizations on its labels, with the inverse for the reverse direction. This gives a parity-changing involution preserving everything outside that component. It maintains all fixed observations of the components of the named vertices, including their edges and labels.

It also preserves the truth of every $`C^2`$ sentence with those unary names, including quantification over vertices **outside** named components. The vocabulary has no order or other individual identifiers. Compare pairs of assigned vertices by requiring identical outside labels, the same inside or outside statuses, and the same equality and adjacency pattern. Atomic tests agree. To replace either variable, keep the other fixed. Match all outside vertices identically. Inside, if the retained point is outside, take any bijection. If inside, match the retained point, the three neighbours and the four other points by cell. This gives a bijection of choices preserving the pair comparison. Induction handles every fixed numerical counting threshold and Boolean operation. Compare the equitable partition description in [Kiefer, Schweitzer and Selman, §2](https://arxiv.org/pdf/1503.08792v1#page=5).

The involution may depend on the tuple. Thus even counts of **all** these tests, separately for every tuple of length below $m$, do not determine exact half on arbitrary populations. A fixed unmarked formula defining the successful-root set directly on every graph in $`C^2`$ would also fail on $A,B$ with no names. These observations leave open lifts with new auxiliary structure, algorithms exploiting a population description and any method restricted to the full graph class. They yield no running-time lower bound.

## Coverage

[Marks.lean](Marks.lean) proves the formula induction `MarkTests.invariant` from atomic agreement and injective reply maps both ways for each variable. It formalizes at-least counting by distinct witnesses. Exact counts use two thresholds. Lean 4.19.0 at trust zero reports no axioms. The graph interpretation, existence of the maps, symmetry counts and population argument are hand deductions.

[marks.py](marks.py) enumerates both automorphism groups, checks every retained point pair in both directions, and tests the polynomial identity's vanishing low moments and nonzero middle difference for four even component counts. It also checks the prescribed-colour factor on all 1,024 binary-coloured simple labelled graphs of order four, yielding 90 histograms. These tests concern the comparison, without implementing either parent construction.

```sh
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-count
python3 -B "$D/marks.py"
(cd lean && "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true --stdin < "../$D/Marks.lean")
```
