# Rank of an exposed wire diagram

**Auxiliary lemma for the first-index failure test.** Fix any supplied directed acyclic diagram $G$ of binary maxima and sums on zero and $D$ coordinates. Let $s$ count its physical gates, including any bypassed gates. Regard every wire as the support of its lattice polytope. At $u$ define

```math
 W(u)=\mathrm{span}_{\mathbb R}
 \{a-b:a,b\text{ belong to the same exposed wire face at }u\},
 \qquad r(u)=\dim W(u).
```

For each $`0\le k\le D`$ there is a continuous homogeneous piecewise linear scalar $`R_k`$, nonnegative and zero at zero, with

```math
 R_k(u)\gt 0 \ \Longleftrightarrow\ r(u)\le k\qquad(u\ne0).
```

It has a signed expression of size polynomial in $`s+D`$ on **doubled** inputs. At a nonzero center of rank exactly $k$, every nonzero physical comparison gap $g$ of the original diagram obeys $`3|g(u)|\gt R_k(u)`$. We will only use these scalars inside parity-invisible padding. No value of a target objective is required as input.

## What the gap rows measure

Keep only the winning input at a strict comparison. At a tie choose the right input to give a fixed reference slope. This yields one reference slope per wire. Record the difference of the two reference child slopes at each tie, including ties off the output's winning paths.

Their real span is $`W(u)`$. Each recorded difference belongs to the span because both child reference points lie in the exposed hull, even if they are interior points. Conversely modulo the row span all choices give the same slope as the reference at every wire. This follows by induction, adding at sums and using equality modulo the span at each tied maximum. Every exposed vertex is obtained by some refinement, which suffices for the converse. The same induction works modulo **any additive subgroup** containing the rows. In particular if some wire changes residue, at least one recorded row has an odd coordinate. This last implication is one-way for vertex residues, since interior terms can have other parities.

Changing the reference choices does not change the real span or this implication. The proof also holds for an abstract pattern of forced slots and undecided comparisons, with all undecided rows recorded. Such a pattern need not be realizable by a single price. Repeating a shared input in the argument gives no independent circuit charge.

## Separated trials

This part adapts the rank-one [radius calculation](../po-edge/radius.md) at `36f62235494ea83b670c2282df818456ce933f81` and its [signed predecessor](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/surviving-jumps/concentration.md#how-to-test-rank-with-signed-gates) at `c691460ccd4b460f8770211cf61912e67aab2ca0`. The trial scale and gap separation are from those arguments. We need arbitrary rank and a lower bound on every nonzero gap at the tight rank.

For comparison $i$ use left minus right gap $`g_i`$. In the following expressions the gap values at $`2u`$ use a separate copy of the supplied diagram on doubled prices. Use every trial scale $t$ in

```math
 \{\|2u\|_\infty\}\cup\{|g_i(2u)|:i\text{ a comparison}\},
 \quad q_i=3g_i(2u),\qquad
 c=\min\left(\{t\}\cup
 \{\max(0,t-|q_i|,|q_i|-2t):i\text{ a comparison}\}\right).
```

When $`c\gt 0`$ each gap is either small with $`|q_i|\lt t`$ or large with $`|q_i|\gt 2t`$. Freeze the large comparisons by their signs and make all small ones undecided with right reference. Let $F$ be the span of these small rows. Every sufficiently near refinement respects the large choices, so $`W(u)\subseteq F`$. Accept the width $c$ if $`\dim F\le k`$, else use zero. Take the maximum of the accepted widths and zero.

At nonzero $u$ the least positive trial exists and separates exactly the zero gaps as small, with $`c=t`$. Its rank is exactly $`r(u)`$ by the row lemma. This proves the positivity test on both sides.

**Tight rank.** Suppose $`r(u)=k`$ and a positive width is accepted. Then $`F=W(u)\subseteq u^\perp`$. Every frozen small row therefore evaluates to zero. Induction in the original diagram now gives the actual values for the reference choices, including the small ones. Indeed at a small comparison the two reference inputs agree at $u$, so choosing the right one gives the correct value once the earlier choices do. Thus every small comparison was a tie. Every tie is small. Apply this to a maximizing trial. Each nonzero gap satisfies $`6|g_i(u)|\gt 2t\ge2R_k(u)`$, as required.

## The rank guard is an even expression with polynomial cost

No choice of branch data from outside the diagram is needed. On each trial take $0$ and $c$ for Boolean false and true. For $`c\gt 0`$ the tests for small and for large positive have values

```math
 \min(c,\max(0,t-|q_i|)),\qquad
 \min(c,\max(0,q_i-2t)).
```

Both are either zero or $c$, by the definition of $c$. AND, OR and NOT are minimum, maximum and subtraction from $c$. When $`c=0`$ all signals in this Boolean calculation are zero regardless of the undecided data. This gives a continuous homogeneous expression, including trial boundaries.

To see the bit bound, retain one coefficient vector of $D$ integers at each physical wire. Reference coordinates are nonnegative and at most $`2^s`$ by the doubling bound. Addition and selection with the given bits therefore determine all reference rows with polynomially many Boolean gates. Zero out rows on large indices. The rank comparison on this integer matrix also has polynomial Boolean size. Here are details to fix the exact arithmetic model.

* Eliminate over the rationals with row and column swaps to put a nonzero entry first in the remaining block, terminating if the block is zero. After $j$ pivots the entries of the remaining block are bordered minors divided by the leading nonzero $j$-minor, up to permutations. This follows by eliminating the first $j$ coordinates in the bordered matrix and taking its determinant. The initial denominator is one.
* The absolute values of minors of order $h$ are at most $`h!2^{sh}`$ by the determinant expansion. Keeping reduced numerator and denominator bounds all stored lengths polynomially. One update uses a fixed number of products and sums of these integers before reduction. Long division and Euclidean reduction have polynomial bit cost, since within two successive nonterminal remainders the smaller positive argument at least halves.
* The loop lengths, including pivot scans, are polynomially bounded in $`s+D`$. Ordinary bit additions, products, shifts, comparisons and conditional selections can be unrolled to those bounds with polynomial size. All Boolean constants are at scale $c$. There is no product of two varying real signals.

Using the rank bit as the accepted width gives the claimed signed expression. Even computing each of the polynomially many tests separately preserves the polynomial cost. Signed signals are represented by two positive slots as in [the reviewed conversion](../po-check/review.md). A sum adds corresponding slots, negation swaps, and the positive slot of a maximum uses $`\max(P+S,R+N)`$ for input pairs $`(P,N),(R,S)`$, with negative slot $`N+S`$. All nonlinear work in this guard starts after doubling, so **every** slot in it has even slopes. The initial additions are linear. In particular all linear pieces of the signed guard have even integer coefficients of polynomial bit length. The rank comparison uses the supplied wiring at all prices. It extracts no optimizing word.

## Checks

[Lean](Rows.lean) proves the subgroup equivalence for all formal expressions with the forced slots suppressed, including sums and independent tie choices. It also checks the tight-rank implication for subspaces over the rationals, applicable to the integer rows at rational centers. The axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. The connection to exposed faces, evaluation induction on the supplied graph and complexity bound are written arguments.

[Exact tests](guards.py) use a four-dimensional simplex diagram, a variant with duplicated and bypassed comparisons, and a product of two segments. In each case all $2400$ nonzero points of the seven-value grid are checked for both implications at all five thresholds. The counts of tight and higher-rank positive trials respectively are $`(2820,1917)`$, $`(2770,2017)`$ and $`(3360,1216)`$. The script also checks the tied spans at zero. It compares exact rational ranks by integer elimination, with no implementation of a compiler.

```sh
d=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-lattice-flags
python3 -B "$d/guards.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Rows.lean")
node graph/github_math.cjs "$d/guards.md"
```
