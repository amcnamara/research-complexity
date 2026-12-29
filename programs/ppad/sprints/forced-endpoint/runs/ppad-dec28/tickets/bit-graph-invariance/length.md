# The length events with both invariances

**Candidate answer for [uniform](../../../../../../OBLIGATIONS.md).** In the [shared binary layout](https://github.com/amcnamara/research-complexity/blob/39fac30d14077b94d3ae469ddd1ef2e3f7d6e532/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-length-space/length.md#a-fixed-width-gate-list), require replies to agree at each length whenever the two labelled maps and the predicate agree **as functions on all raw names**. Include mixed instances. Every disjoint pair of tally $`\Sigma_2^{\mathrm P}`$ languages occurs, up to one common polynomial padding, as the two failure languages of fixed deterministic polynomial-time tests. This holds on all ordinary graphs with at most $`(M+2)^3`$ invalid names at bit length $M$. The upper bound is the same level. All predicates that fit are admitted. The programs are fixed once for the given language pair.

We use the [ordinary source and failure convention](outputs.md#when-every-useful-prefix-gate-has-to-be-an-output). Equality of labelled maps is stronger than equality of just the set of valid witnesses. Neither invariance under vertex relabelling nor a reciprocal first edge is assumed.

## Charging the full print

A nonnegative integer $d$ has a header consisting of as many ones as the binary length of $d+1$, a zero and the binary digits of $d+1$. Put $`H(d)=2\lfloor\log_2(d+1)\rfloor+3`$. Print raw width $n$, prefix count $g$ and suffix count $s$ by these headers. Follow the $n$ raw wires and two constants by $g$ binary gates, the $2n$ map references and one shared verification reference, then $s$ binary gates and the predicate reference. References use earlier wires, with width $W$ below. Each gate has four truth bits in order $00,01,10,11$ and two references. No trailing bits are allowed. Thus

```math
W=\lceil\log_2(n+2+g+s)\rceil,\qquad\space
N(n,g,s)=H(n)+H(g)+H(s)+(g+s)(4+2W)+(2n+2)W .
```

Gate order, tables, repeated inputs, unused gates, the split between fields and fanout are unrestricted subject to this syntax. A verification reference can be required to compute the genuine $R$ on the whole cube. The construction supplies exactly that reference. Even if this field can name an arbitrary wire, the result holds with validity always determined by the actual maps. Verification consumes no hidden circuit budget in the active graph. Its Boolean result is a mandatory map coordinate and every prefix gate can be tapped.

## Forcing the split at one exact length

Use the [construction](outputs.md#two-ordinary-maps) with $`p=2^\lambda-1`$ for some positive integer $`\lambda`$, and choose $m$ so that $`H(g_*)=H(g_*+p)`$. Put $`q_*=g_*+p`$ in this section. Any implementation of these maps at $`N(n,g_*,p)`$ necessarily has $`(g,s)=(g_*,p)`$.

Indeed the outputs force $`g\ge g_*`$. Let $`W_*`$ be the reference width. We have $`H(q_*)\le 2W_*+1`$ since $`q_*+1\lt 2^{W_*}`$. If $`g+s\lt q_*`$, the two headers together could grow by at most $`H(q_*)-H(p)`$, smaller than the cost $`4+2W_*`$ of a single reference-list gate at the original width. Every other term is nonincreasing. If $`g+s\gt q_*`$, one header is at least $`H(g_*)`$ and the other at least three, so the saving is at most $`H(p)-3`$, again too small. Width changes in either direction strengthen the inequalities. If totals agree, $`g_*\le g\le q_*`$ leaves the prefix header unchanged. Now $`s\lt p`$ would strictly shorten its header by the choice of $p$. This proves the claim.

This calculation permits a different split in the proposed replacement. It rules one out by exact lengths for these maps. The [gate theorem](outputs.md#exact-predicate-cost) then applies to every prefix implementation. It charges the computation of the predicate inside the print, including any computation performed in order to choose or encode an exceptional list.

## Building one common padding

Fix disjoint tally languages $`L_0,L_1`$ in $`\Sigma_2^{\mathrm P}`$. For $`d\ge0`$ take fixed deterministic polynomial clocks for their matrix predicates so that

```math
1^d\in L_i\quad\Longleftrightarrow\quad\exists y\in\{0,1\}^{p(d)}\ \forall z\in\{0,1\}^{k(d)}\ A_i(1^d,y,z)=1.
```

Start with increasing positive polynomial bounds on the two widths dominating $d+1$. Round the row bound up to the next integer of the prescribed form, including equality. Ignore excess bits. For each $d$ generate the two bounded computations by time unrolling, keeping a state, head and tape track over polynomially many steps and cells, and build the block operations and trees. This takes polynomial time including all gate addresses. The construction is the same on both sides.

Before extra operations let the padding width be $`b_0(d)`$. Choose a fixed increasing integer polynomial bounding $`64(b_0(d)+p(d)+d+10)`$, and let $B$ be the least power of two at least this polynomial at $d$. Append operations on $c,c$ in step 3 until $b$ first reaches $`3B+16d`$. Their two port tags and all five implemented gates are genuine required coordinates. Each operation increases $b$ by seven. Thus

```math
3B+16d\le b\le3B+16d+6,\qquad\space
4B\le g_*+1\le g_*+p+1\lt 8B .
```

This ensures the required header equality. It also makes $b$ strictly increasing even when $B$ stays fixed. Define

```math
n=(p+2)(2p+k+1)+3+b,\qquad h(d)=N(n,2b+1,p).
```

The map $h$ is strictly increasing, at least $d+1$, bounded by a polynomial, and polynomial-time computable on unary inputs. The bit charge includes every duplicated block and each gate exposed in the graph. No answer is assumed to transfer between two lengths.

## A polynomial clock including recognition

On a query of length $M$ check syntax with range checks before allocating any large tables. Look for $`h(d)=M`$ by scanning $`0\le d\lt M`$. If there is a match, construct the unique reference graph at $d$. Check width and both counts, then use [the identity tests](recognition.md) on the submitted prefix. These steps accept **all and only** implementations of the reference maps at the length, by the preceding split calculation. They do not test whether the predicate uses an intended row construction.

On acceptance apply the [two tests](outputs.md#two-tests-on-one-graph) to the submitted predicate. This takes one evaluation at $`e_0`$ and $2(1+tp)$ more on the explicit invalid list, which meets the domain bound since $tp\le n\le M$. Otherwise both tests return the value of the predicate at the first valid name in binary order. For the latter rule inspect at most $`(M+2)^3+1`$ names, stopping at the end of the cube if smaller. Check validity by direct composition. There is such a name on the domain by totality and the bound on invalid names. Outside the domain, use a fixed default for an unsuccessful scan or parsing failure.

All calculations, reference generation, checking local identities, stored addresses, table lookups and evaluations use one polynomial bit clock $`(M+2)^a`$ for a fixed $a$ chosen for the language pair. Test programs are algorithms on the supplied print. They receive no advice, oracle, random bits, extra list or per-length preprocessing. Invariance follows because the branch used depends only on length and the maps, and the final evaluations depend only on those data and the raw truth table of $C$.

## Classification and limits

Call $`B_i`$ the set of $`1^M`$ for which a length-$`M`$ eligible request has **no** valid witness attaining test $i$'s prediction. The common fallback never contributes. On the reference maps either polarity of the designated singleton gives a miss, and every miss is one of these polarities. By (1) and exact splitting,

```math
B_i=\{1^{h(d)}:1^d\in L_i\}.
```

This proves realization. Disjointness gives the menu promise that a single coordinate works for the entire length. Disjointness is needed only for this promise.

Conversely for any two fixed polynomial-time programs in this model, guess one whole length-$`M`$ request and universally exclude a valid witness matching the prediction. Domain membership can be included in the universal check. Too many invalid names are certified by a polynomial list of distinct invalid words. A false verification reference, when disallowed, is refuted by one word. Typing and the ordinary source condition take polynomial time. This gives tally $`\Sigma_2^{\mathrm P}`$ for each event, with disjointness under the menu promise.

* A general tally $`\mathrm{NP}`$ upper bound for failure holds here if and only if every tally $`\Sigma_2^{\mathrm P}`$ language is in $`\mathrm{NP}`$. For necessity take the other language empty and unpad using $h$. No strict class separation is inferred.
* Choosing one good index in deterministic polynomial time from $`1^M`$ for each such fixed pair is equivalent to polynomial separability of all disjoint tally $`\Sigma_2^{\mathrm P}`$ pairs. The selector must be one on $`B_0`$ and zero on $`B_1`$. Use the same unpadding in the reverse direction. This would imply $`\mathrm E=\mathrm{NE}`$ by [the earlier padding implication](https://github.com/amcnamara/research-complexity/blob/4128eea6056f6998d40494e911a0a90b56beac7b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-calibration/length.md#unpadding-the-exact-condition).
* If a certificate must actually identify a failing query, the [marking distinction](https://github.com/amcnamara/research-complexity/blob/39fac30d14077b94d3ae469ddd1ef2e3f7d6e532/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-length-space/comparison.md#what-the-one-clock-requirement-buys) persists. From the named outputs of any accepted equivalent print, trace the submitted cone and read its one column per index in polynomial time. The comparisons prove that these bits are a good row. Thus a uniform polynomially verifiable marking method for all such pairs would give, for every fixed polynomial-time matrix, an $`\mathrm{NP}`$ subrelation of the universally good rows with the same unary domain. Dummy row bits can be projected away. Conversely, given that refinement property for every such matrix, apply it to the universal failure check on a guessed request.
* An existential proof that a predicate would be easy to list outside the layout says nothing about its exact gate cost there. At the fixed budget the negative case excludes **every** replacement, regardless of the time spent looking. A proof of a length event by some other means is subject to the preceding class implication. Deterministic polynomial-time finding and checking of certificates whenever the event holds would even put it in polynomial time by truncation.

The scan already gives one uniform agreement procedure on the entire bounded-invalid-name domain. It need not choose a fixed test at each length. The implication for arbitrary canonical-pair inputs would require an additional argument making this length choice necessary for every uniform separator, or a different obstruction. The proof supplies neither.
