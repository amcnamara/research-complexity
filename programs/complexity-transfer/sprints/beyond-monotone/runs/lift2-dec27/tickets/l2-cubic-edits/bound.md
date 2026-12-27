# Two additions and two deletions suffice together

**Conditional candidate for the circuit obligation.** Fix positive edge expansion $`\alpha`$. On every sufficiently large simple cubic graph $G$ of order $v$ with this expansion and one public charge, take the [two-address ports](../../../../SPRINT.md#common-experiment), $P=8v$. A positive word contains a single global address choice, with at most two added tuples per vertex. A negative word comes from one set of Bob tables by deleting at most two tuples per vertex. Edits at different vertices may be simultaneous.

Every exact separator of these sets $`A_2,B_2`$ with one arbitrary NOT needs

```math
2^{\Omega_\alpha(v/\log_2 v)}=2^{\Omega_\alpha(P/\log_2 P)}
```

gates, under the two external results below. The same conclusion holds for every odd-total charge. In fact it suffices to demand correctness on the [projected words](projection.md), all of whose rows have size **two or three on both sides**, and whose negative witnesses have no zero masks. A port-count test alone cannot decide this via a single cutoff on maximum row size.

More generally, let $`C_k`$ minimize physical size with at most $k$ NOTs. For fixed positive constants $c,C$ depending on expansion and the external constants,

```math
D=\frac{v}{2^k\log_2 v}\ge C
\quad\Longrightarrow\quad
C_k\ge 2^{cD}.
\qquad (1)
```

Count each binary AND or OR and each unary NOT once, including shared producers and negated inputs. Depth, constants, wires, inputs and fan-out are free. Arbitrary redesign and arbitrary values off the promise are allowed. Polynomial size therefore requires $`k\ge\log_2 P-2\log_2\log_2 P-O(1)`$, with additive constant depending on the polynomial. When $D$ is bounded this follows already from its definition. There is no unrestricted lower bound here.

## The two external inputs

1. **Sparse matching separation.** Use [Cslib Frontier, `exists_hard_graph`](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L77-L94), the nonuniform separation in Theorem 4.1(a) of [note 000153](https://github.com/anthropics/crypto-notes/blob/a9d52cd52f439085d5bcb306a8c318cd258878e9/notes/000153-matching-monotone-exponential/matching-monotone-exponential.pdf). At the 25 December 2026 Cslib revision there are simple bipartite graphs $`\Gamma_n`$ of side $n$, maximum degree three, and $`\eta\gt0`$ such that, for every sufficiently large $n$, any monotone circuit accepting their perfect matchings and rejecting all their subgraphs with a surplus has size at least $`2^{\eta n}`$. The [definition of surplus](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Definitions.lean#L113-L126) requires subsets $L,R$ of the two shores such that retained edges have both endpoints in these subsets or both outside and $`|R|=|L|+1`$. The [gate definition](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Definitions.lean#L42-L89) permits arbitrary fan-in and counts input gates. I inspected these statements. The external proof artifact was not rebuilt. Use as an external preprint and formal release.
2. **Minor size.** Use [Chuzhoy and Nimavat, Large Minors in Expanders, v2, 29 January 2019, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3) as an external existence theorem. With degree three and expansion reduced to $`\min(\alpha,1/2)`$, every simple guest with vertices plus edges at most $`\gamma v/\log_2 v`$ fits as a minor for some fixed $`\gamma\gt0`$ and sufficiently large $v$. No algorithm for finding the minor is required.

## Why the sparse seed works

Let $`f=D_{\Gamma_n}`$ be the odd-component predicate from the projection lemma, on at most $3n$ **deletion** bits. It vanishes at zero. Indeed $`\Gamma_n`$ must have a perfect matching for sufficiently large $n$, since otherwise constant rejection would separate. A retained perfect matching forces all components even. A subgraph with a surplus has an odd-sized union of components, hence at least one odd component.

Consequently a monotone circuit of binary size $m$ for $f$ gives the external separator on **presence** bits by interchanging AND and OR and flipping constants. At every wire this computes the complement of the old value on the complemented input, by induction. Use a presence input wire from the full $`n\times n`$ matrix for each graph edge and ignore the other positions. Count these inputs and two constants once. We have

```math
m+3n+2\ \ge\ 2^{\eta n}.
\qquad (2)
```

Using the plain perfect matching decision lower bound instead would leave a gap. For example, a four-vertex star has an odd factor but no perfect matching. The exact surplus promise earns (2).

## Using all input words to remove the NOTs

Take $`2^k`$ disjoint copies of $`\Gamma_n`$ as $H$. The single test $`D_H`$ is the OR of these copies of $f$. The [projection lemma](projection.md) means that substituting wires into **any** separator computes that OR on the entire cube. No gate is charged twice and no new gate is used.

Here is the elimination step of [Cruz, TR26-361, 5 December 2026 draft, Lemma 1 and Theorem 2](https://eccc.weizmann.ac.il/report/2026/361/download/#page=2), also used in the [earlier project comparison](https://github.com/amcnamara/research-complexity/blob/105e3af99623beb955df7b8247f792a968541a40/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md#why-the-original-depth-survives-any-independent-root). It needs the two halves to be independent, with a common function $h$ satisfying $h(0)=0$. Write $`h(x)\lor h(y)`$ for their OR. Let $g$ be the input to the first NOT in topological order. This wire is increasing. Replace the output of that gate everywhere by a bit $u$, retaining its input wire, and denote the resulting computation by $`B(x,y,u)`$.

* If $h(a)=0$ and $g(a,0)=1$ for some $a$, then $g(a,y)=1$ for every $y$. Use $`B(a,y,0)`$ for $h(y)$.
* Otherwise $`g(x,0)\le h(x)`$ everywhere. Compute $`g(x,0)\lor B(x,0,1)`$. When the first term is zero the replacement is exact. When it is one the required answer is one. The new OR costs at most the removed NOT. For a sole NOT the remaining circuit is increasing in $u$, so $`B(x,0,1)`$ alone already works.

This leaves at most the original total size, including the shared producer of $g$. Recurse on the surviving half. If no NOT remains, set all other copies to zero. The resulting monotone circuit for $f$ has size at most the original physical size $s$. This argument allows later inversions and needs no assumption about the support of any producer.

## Parameters and sharpness

Choose $`n=\lfloor\gamma D/60\rfloor`$. The order of $H$ is $`N=2n\,2^k`$, so the guest size is at most $`30N\le\gamma v/\log_2 v`$. The minor theorem applies. Take $C$ large enough that $`n\ge\gamma D/120`$, the matching premise holds and $`2^{\eta n}-3n-2\ge 2^{\eta n/2}`$. Equation (2) gives (1), for example with $`c=\eta\gamma/240`$.

This also settles the least per-row allowances in the cubic experiment, conditionally on the stated inputs. The earlier upper bounds are unconditional.

* Against the full downward Bob closure, [one addition per Alice row](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/radii.md#one-extra-tuple-in-every-alice-row) allows a one-NOT circuit of size $`O(v^3)`$. It tests the two-choice bound by negating the existence of a triple and uses monotone pair consistency.
* Against the full upward Alice closure, [one deletion per Bob row](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bob.md) also allows one NOT and $`O(v^3)`$ gates. Every nonempty row retains at least three distinct binary triples, so affinely spans at least a plane. The unique surviving equation test and component parity apply.
* The lower bound holds already when **both** allowances are two, so also with either side enlarged. It permits edits in many rows at once. It gives no lower bound for two edits in total.

The guarantee specific to this investigation is the simultaneous restriction at cubic degree. The full-closure exponent overlaps the [SUPPORT result](https://github.com/amcnamara/research-complexity/blob/100fb5b6685812f1970da1feb6dd66f2931c09a4/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-support/proof.md). This proof uses the matching separation in place of the Walsh input.
