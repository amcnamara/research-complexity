# What a reduction using only pointer queries would cost

The [radius construction](band.md) uses $`2^{\sqrt a+O(\log a)}`$ bits for width $a$ if all vertices are possible witnesses. Its leading exponent is necessary in a **table query model**. In this model the input may be an arbitrary pair of functions on $a$ bits. It need not have a short circuit or bounded locality. A query at one address gives the whole successor and predecessor at that address, including both full names. We give the reduction unlimited computation apart from the specified observations. The comparison does not restrict an algorithm reading an explicit description.

## An exact path test

Use mutual arcs, the valid zero source and first-bit colours as in the [control](../../../../../../CONTROL.md). On inputs with just one nonzero endpoint, every deterministic exact procedure needs at least

```math
 B=2^{a-1}-1
```

queries in the worst case. This remains true when all nonzero vertices have incoming arcs and the only missing outgoing arc at a nonzero vertex is indicated by a self successor. In that family this bound is exact. Query the nonzero blue vertices and check for a self successor with a distinct predecessor. A self successor at a loop has a self predecessor. The hard instances below have that convention. In particular they are also valid test instances for a separator on the whole agreement promise.

**Adversary.** Regard the graph as a permutation with the arc entering zero cut. Set the two resulting missing proposals to self. If the former predecessor $z$ of zero is nonzero, then zero has a mutual outgoing edge, $z$ is the unique other endpoint and every other vertex has both incidences. Fixed points give loops. The identity permutation is a convenient tentative state with tail zero. It need not be legal until completed.

Keep a set $Q$ of queried vertices. Maintain a permutation whose current tail has not been queried, and which fixes every unqueried vertex except possibly zero and the tail. A query away from the tail gets its answer in the current cut permutation. For a query at the tail, first move the tail to an unqueried nonzero vertex different from that query. Such a vertex is still available in either colour for fewer than $B$ queries including this one. Answer the query in the updated permutation.

To move the tail to a different free vertex $z$, transpose $`0,z`$ on the **outputs** of the permutation. This replaces the old tail's successor by $z$, sends $z$ to zero before the cut and changes the inverse only at zero and $z$. The predecessor at zero is always masked to itself. No past answer changes. The old tail now belongs to $Q$, restoring the invariant. Repeated queries are consistent.

When the procedure stops after fewer than $B$ queries, each nonzero colour class still has an unqueried vertex. For either class, choose one such vertex as the final tail, making the same transposition if needed. Both completions agree with every reply. They are valid with opposite required bits. Hence a single output fails. The proof only uses promised completions. One may truncate a promised-depth procedure at its stated bound on every transcript.

[Pointer.lean](Pointer.lean) proves this argument for arbitrary finite query sets and two specified sets of possible tails outside the source. `Valid` requires the three source conditions, every nonzero incoming composition to succeed, and the nonzero outgoing composition to fail exactly at the named vertex. `cut_valid` checks these equations. `move` preserves all replies on $Q$. `transcript` uses induction on a deterministic paired-query tree with a depth bound, and `lower` produces valid inputs in both classes yielding the same output if the depth is smaller than both cardinalities. Use the nonzero blue set of size $B$ and the red set of size $`B+1`$. The five axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`.

## Price of simulation

Suppose a deterministic map on such pointer tables gives the public header and supplied face after at most $p$ pointer queries. Subsequent vertex-label calls cost at most $q$ pointer queries each. Include preprocessing in the budget, even when it produces reusable state. For clarity, the target may use an oracle circuit with pointer gates. Give each such gate its ordered input and output wires with their indices and charge one paired query per call. An ordinary label circuit constructed in full during preprocessing has $`q=0`$. The map must produce a fixed legal labelling with the correct decision on **each** promised table. Neither the triangle nor any extra state may be chosen by free inspection of the input. An extra decoding cost can be added to $p$.

For fixed geometry the clipped square of radius $R$ around the supplied box has at most $`4S(2R+1)`$ perimeter steps. Its boundary charge determines the answer by [the supplied neighborhood rule](https://github.com/amcnamara/research-complexity/blob/2a0932b4734483f486e215e0be9581e65cfb017a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-neutral-patches/result.md#an-observable-valid-on-every-component). If the geometry or costs vary, take the maximum combined bound over the source inputs. It follows that

```math
 \max\bigl(p+4S(2R+1)q\bigr)\ \ge\ 2^{a-1}-1 . \qquad (1)
```

This includes cases where the supplied answer is always one member of the very same public pair. It is insufficient to charge just the cost of decoding the address. If the output also has a separate active-word description on $m$ bits with probe cost $q$ per word and at least one active word, all reporting the correct bit, exhaustive evaluation similarly gives

```math
 \max(p+2^m q)\ \ge\ 2^{a-1}-1 . \qquad (2)
```

Here the maximum concerns the costs for that representation. Two separate decision verifiers may be combined with one extra selector bit. Thus even a polynomial-query verifier of a guessed word cannot use just $`O(\log^2 a)`$ guessed bits and polynomial setup on unrestricted pointer tables of width $a$.

## Consequence for the capped radius

Let $N$ bound the printed target length and $`S\le N^c`$ for a fixed $c$. The geometry alone gives $`\log t\le N`$. As $`t\ge2`$,

```math
 R\le 2^{(\log\log t)^2}\le 2^{(\log N)^2}.
```

Suppose $`p,q\le(a+N+2)^d`$ at a fixed exponent $d$. For $`a\ge2`$, (1) implies

```math
 2^{a-2}\le 13(a+N+2)^{c+d}\,2^{(\log N)^2}.
```

If $`N\lt a`$ this fails for all sufficiently large $a$. Otherwise set $`x=\log N`$. Taking logs gives $`a\le x^2+(c+d)x+O_{c,d}(1)`$, and completing the square gives

```math
 \log N\ \ge\ \sqrt a-O_{c,d}(1).
```

In particular no polynomial-size reverse transformation with polynomial setup and local queries works in this model. This statement even allows public parameters that depend on the setup transcript.

**Matching leading term.** In [the band](band.md) set $`m=a`$, with activity meaning a genuine endpoint other than zero. The flag and first bit use a constant number of paired queries by checking mutuality. Use the actual input table also as the global graph. The width additions, column ownership, ascent and descent heights, and tag reversals still use only constantly many such queries per vertex label, since the base placement composes the proposals a constant number of times. The distinguished inlet and spare address require no pointer queries. In the oracle format the constant number of calls costs $`O(a\log(a+h+2))`$ bits of wiring in addition to the ordinary gates. Choose $h$ of order $`2^{\lceil\sqrt a\rceil}`$, large enough for the [band inequalities](band.md#radius-and-printed-cost). Then $`q=O(1)`$, $`p=0`$ and

```math
 N=O((1+\sqrt a)2^{\sqrt a}),\qquad
 \log N\le\sqrt a+O(\log(a+2)).
```

All charged and neutral boxes are as in the band proof. A promise of exact unanimity would invalidate the upper example. With that promise the supplied vote itself works in two label probes, giving the stronger lower constraint $`\max(p+2q)\ge B`$.

The same example also prices short certificates when only the public geometry, the fixed pair and **label access** are available. With setup and per-word label cost polynomial in $N$, composing with (2) forces a worst-case word budget at least $`a-O(\sqrt a)`$, taking $N$ to be the common length of the oracle construction. Since $`\log N=\sqrt a+O(\log(a+2))`$, this is at least

```math
 (\log N)^2-O(\log N\log\log N).
```

Guessing a charged box uses at most $`2(\log N)^2+O(1)`$ bits. So the order is sharp in this model. No optimal constant for the guessed bits is claimed.

## Scope and attribution

[Babichenko and Rubinstein, v2, 13 September 2016, Definitions 4.1 and 4.3, Lemma 4.2](https://arxiv.org/pdf/1608.06580v2#page=12) already give a first-bit path lower bound and formulate the common first bit for multiple paths. They use a bounded-degree host graph and a triple of local bits. Here we prove the elementary exact bound with a pair of entire pointers on unrestricted addresses and compose it with all preparation and perimeter queries. We use no claim about the query complexity of a printed local description. See also the [access comparison](https://github.com/amcnamara/research-complexity/blob/17772ebda14ba30a4e0bccdc0f7b4d987c61187a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-access/decision.md) on why those observations differ.

The arithmetic lifting, perimeter use and gate accounting are hand proofs. To check the decision-tree argument run from the repository root with the pinned Lean and built sibling Mathlib.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-radius-margin
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  ~/.elan/bin/lean --threads=1 "../$ticket/Pointer.lean"
)
```
