# A lower test for adaptive lists of joint choices

This is a restriction on **how a positive is certified**. It charges the actual shared NOTs even if every producer sees every raw input. It does not require returning a particular solution. On the [same ordered host and both closures](joint.md#model-and-quantified-test), the following class has a lower bound

```math
 k\ \ge\ \ell-\log_2(1+\log_2 J)-O(1).                          \qquad (12)
```

Here $`J\ge1`$ is an upper bound on the number of live alternatives **at any one input**. Both the fixed list of graphs and the default constraints of [the preceding tree test](trees.md) are removed. Instead we require persistence and restricted ambiguity, defined below. The condition is imposed only inside the actual smaller disagreement. The lower argument at the cap retains the [three stated premises](joint.md#model-and-quantified-test) for its hard factors. The additional comparison (12) needs only the indicated physical placement and no size bound.

## One domain for every record

Take [the mixed construction](banks.md) with a separate tree on three spare guest vertices as $K$. Set the series tasks to top and the parallel tasks to bottom. Keep the $s$ independent data tasks. Use the [guest removal argument](trees.md#a-part-of-the-guest-without-bridges) after removing all the tasks and those three vertices. On an unused guest expander $W$ of order $`\Theta(P)`$ let $E$ be its internal edges, $`n=|E|=\Theta(P)`$. Here $W$ is **separate** from $K$. Permit independently every bit on each of these edges. On any subset of $E$ one may pin either bit at **both** ends, removing exactly the stars violating it. At vertices of $W$ all remaining incidences are zero. Write $`x(p)`$ for this subproduct with partial edge assignment $p$.

Every pin pattern extends coherently on $W$. Neither the signs of the data nor the moving-defect proof nor the homogeneous obstruction on $K$ changes. For the primal tests just fix one extension on $W$ per input. Thus all words still lie in $`Z^\dagger`$ with the earlier joint tests. These independent choices are literal additions or deletions of ports on the fixed graph. All upper and lower comparisons on the full signs keep the original gate cost. It suffices for (12) to fix the data at top so that **all** these words are positive.

Call an alternative live if it certifies acceptance on this input. Allow arbitrary names per actual NOT record, arbitrary circuits or implicit sets, and no bound on the total number of names across records. Impose the following requirements.

1. At every test word at least one and at most $J$ alternatives are live. Each live alternative admits a **nonempty** set of common assignments on $E$ respecting the pins. These can in particular be projections of honest joint solutions or of [corrected assignments](references.md#which-corrections-are-sufficient). For the latter, the slope supported on any single pinned edge gives a true homogeneous solution, so (10) forces that bit.
2. If $`y\le x`$ have the same record and an alternative is live at $y$, it is live at $x$ and every one of its admitted assignments at $y$ is also admitted at $x$. It suffices to have this for pin refinements. For example a live bit and retained lists computed by circuit wires persist this way, since fixing the NOT outputs leaves positive gates. A common assignment meeting those retained lists remains valid. Also, (10) remains true when the input grows, since the homogeneous solution space shrinks.
3. For some constant $`\delta\gt0`$ each live alternative fixes at least $`\delta n`$ edge bits across all its assignments. These positions and bits can differ arbitrarily with the input and the alternative. They need not be reported.

Condition 3 holds when the graph of edges varying among the admitted assignments has a sufficiently small linear separator leaving sufficiently small linear components. Indeed by expansion of $W$ there are linearly many edges crossing between those components, by the [two-side count](trees.md#a-single-choice-against-all-defaults). None can vary. This applies even when the graph of ambiguous edges is chosen from the raw word and not exposed to the proof in advance. It includes sublinear treewidth. It suffices to bound ambiguity just on this unused region. For a statement about the whole host restrict any such graph to $W$.

## Adversarial refinements

At any word with fewer than $`\delta n/2`$ pins, choose one currently free edge uniformly and one of its bits fairly. For any one live alternative this pin is incompatible with all its assignments with probability at least $`\delta/4`$. Try

```math
 t=\left\lceil(4/\delta)\ln(2J)\right\rceil
```

**distinct** edges chosen successively without replacement, with independent fair bits. More precisely the bound $`\delta/4`$ holds conditionally, using the original fixed bits of that alternative, as long as the total number of pins including these trials stays at most $`\delta n/2`$. Thus its survival chance is at most $`\exp(-\delta t/4)`$. By union bound one can kill every currently live alternative at once. No channel is presumed live along intermediate refinements.

At the endpoint there must be an accepting alternative. If the record were unchanged, its name would have been live at the start, with its new admissible assignment allowed there. This contradicts the chosen pins. Comparable words have nonincreasing records under deletion. Hence each such step forces a strict decrease. Repeat with fresh live sets at each new word. We obtain

```math
 2^k\ge 1+\left\lfloor\frac{\delta n}{2t}\right\rfloor .
```

This proves (12) even if the circuit can use arbitrary earlier responses to redesign every later list. The pins are chosen in the proof, with no random gates, advice about the input or allowed error. Only the first two conditions relate channel names across words. They are substantive. The output (9) need not admit such alternatives.

## Simultaneous high arity

There is a variant even when every individual edge remains free in each alternative. Partition the $n$ positions in advance into $`q=\lfloor n/b\rfloor`$ disjoint groups of $b$ positions for $`1\le b\le n`$, dropping a remainder. At every word reached by pinning whole groups, require each live alternative to miss at least a fraction $`\eta`$ of the possible patterns in the projection on at least $`\delta q`$ groups. Here the denominator is all $`2^b`$ patterns on that group. A single nontrivial parity dependency on that group gives $`\eta=1/2`$, including the case with full projections on **every** strict subset. Require this while at most $`\delta q/2`$ groups are pinned. Previously pinned groups can be included in the count.

The same argument pins distinct fresh groups, testing a uniformly chosen entire pattern on each. The conditional chance is at least $`\delta\eta/2`$ until that budget is spent. Taking $`t=\lceil2\ln(2J)/(\delta\eta)\rceil`$ gives

```math
 2^k\ge 1+\left\lfloor\frac{\delta q}{2t}\right\rfloor,\qquad
 k\ge\ell-\log_2 b-\log_2(1+\log_2 J)+\log_2(\delta^2\eta)-O(1).
 \qquad (13)
```

These groups may themselves be contained in overlapping scopes with arbitrary further consistency requirements. The argument only uses the missing projections on the chosen disjoint groups. It imposes no restriction on how the circuit obtains them. A uniform support gap on a common distribution of fresh bounded-size probes works by exactly the same conditional count if earlier pins spoil only the stated budget. No missing marginal was inferred from a single parity constraint on the whole domain.

In particular at a fixed positive density and fixed $`\eta`$, $`b(1+\log_2 J)=O(\sqrt\ell)`$ gives the halfway lower target, even with both parameters growing. A bounded product gives the rival $`\ell-O(1)`$. Any $`b(1+\log_2 J)=o(\ell)`$ saves an unbounded $`\log_2(\ell/(b(1+\log_2 J)))-O(1)`$ over the ordinary lower estimate. For arbitrary polynomial $J$ these bounds by themselves need not improve the estimate. These are conditional interface bounds for every sufficiently large order and any fixed degree, including eight.

## Predecessors and scope

The persistent-alternative test comes from [PRIOR's block comparison](../l3-reference-unions/blocks.md) at `c3a39e7d761080fe0bc6f94081a39021df73f42d`. There the sparse controls support the short-path promise and a low treewidth condition **within the socket instance**. Here we use unrelated independent physical edges in $`Z^\dagger`$ and test low ambiguity on those edges. This removes the path and block losses in (12) under a different condition. We obtain no better bound on that short-path supplier. [PREFIX's deletion argument](../l3-row-mass/alternation.md#even-when-the-assignment-can-adapt) forces an actual returned assignment to change on the active core. Here arbitrary sets of joint assignments can remain implicit and the proof can discard alternatives with new names at a strict transition. A single-bit decision can avoid both requirements. No universal prefix score or fresh minimization is claimed.
