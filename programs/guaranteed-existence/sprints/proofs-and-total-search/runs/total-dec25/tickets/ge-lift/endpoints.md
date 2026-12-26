# Two cheap endpoint protocols and an expensive one

**Candidate communication separation.** For the single clause search relation in [equation (4)](transfer.md), take odd primes $p$, full Index with $m=64p$, and the prefix CNF of $`K_{p-1,2p-1}`$. Write $`S_p`$ for the lifted relation. Use [GKRS, ITCS 2019, Appendix A, Definitions 15–17](https://doi.org/10.4230/LIPIcs.ITCS.2019.38), including fixed outputs at vertices. Then

```math
\max\{\mathrm{PPA}^{cc}(S_p),\mathrm{PPADS}^{cc}(S_p)\}
 \le \log_2(11(2E+3p-2)+p)+3(1+\lceil\log_2 m\rceil),
\qquad \mathrm{PPAD}^{cc}(S_p)\gt p/3 ,
```

where $E=(p-1)(2p-1)$. In particular this witnesses $`\mathrm{PPA}^{cc}\cap\mathrm{PPADS}^{cc}\not\subseteq\mathrm{PPAD}^{cc}`$ under the polylogarithmic convention. Pad the shorter side to the same bit length if desired, map every unused address code to address one and ignore padding. For lengths outside the resulting increasing prime subsequence use a trivial single-answer relation. Restriction to legal encodings preserves the lower bound. Verification at a proposed clause costs at most three decoded bits. The input length is $`\Theta(p^3)`$, not the number of possible assignments.

There is a further quantifier distinction. For **every fixed field** $K$, eventually $p$ is invertible in $K$. The very same rational identity from [the matching calculation](transfer.md) specializes to $`\chi_K(S_p)\le 10E m^3`$. Each fixed positive characteristic has at most one exceptional prime in this sequence. In the lower bound it is the field that changes with the instance. Even simultaneous polynomial bounds in this fixed-field sense do not imply a polylogarithmic PPAD communication protocol.

## One wiring for both upper bounds

A site is a prefix update or a terminal check at one vertex of the bipartite graph. Give it a distinct port vertex per incident wire and two further vertices per local clause, each with that clause as fixed output. Port and root vertices may carry arbitrary fixed clauses since they never need to report. There are $2E$ updates and $3p-2$ terminal checks, at most three wires and four clauses per site. Use a fixed order for all local choices.

1. On the right, update $i$ has an incoming wire for $`s_i`$ and outgoing wires for $`s_{i-1}`$ and $`x_i`$, omitting the nonexistent $`s_0`$. The right terminal has an incoming permanent wire and an outgoing $`s_\Delta`$ wire. Reverse the directions at left sites. Each prefix wire links consecutive sites, ending the chain at the terminal. The two occurrences of each edge bit form a single right-to-left wire. A variable wire is present exactly when the decoded bit is one.
2. Permanently wire the left terminals to distinct right terminals. Supply the $p$ unmatched right terminals from $p$ separate root vertices, with the first root distinguished. This uses the permanent terminal ports and gives every root exactly one outgoing edge and no incoming edge.
3. At a site let $a,b$ be the numbers of present incoming and outgoing wires. The difference on right updates is $`s_i-s_{i-1}-x_i`$ and at a right terminal is $`1-s_\Delta`$. The left differences have opposite signs. Thus $`|a-b|\le2`$, and imbalance is equivalent to at least one failed local clause. In particular two selected inputs to an OR cause imbalance even with OR output one.
4. Within a site start paths at the $a$ incoming ports and end them at the $b$ outgoing ports. If unequal, add $`|a-b|`$ vertices carrying the first failed clause to the **shorter** list. Pair starts with ends, inserting all unused site vertices into the first path. With both lists empty make a cycle through all site vertices, of length at least four. The lists are disjoint, so all paths have distinct ends. Every port now has indegree and outdegree one, as do unused clause vertices. The only additional sources or sinks carry actual violations. This check is local and survives any simultaneous set of errors.

For **PPADS**, use the directed graph. A missing predecessor or successor is proposed as the vertex itself. There are no isolated vertices, so this creates no mutual self-loop. Actual edges are proposed at both ends. The distinguished root is always a source with an outgoing edge. Every sink reports a valid answer. Other roots need no valid output in Definition 16. They are precisely the problem with using this construction as a PPAD protocol.

For **PPA**, forget direction and match the last $p-1$ roots in pairs using new undirected edges. No doubled edge is lost. External edges use distinct ports in different sites, internal paths are simple, cycles have length at least four and roots were not adjacent. The first root has degree one. Every other vertex has degree two unless it is a clause endpoint carrying a valid label. These are all possible exceptional outputs of Definition 17, including degree zero, which never occurs here.

Both local protocols read at most three Index blocks and know the public wiring. Each block costs one address and a reply. They construct proposals for the given vertex only. The graph is an implicit communication witness, with no cheap deterministic algorithm to follow a whole path asserted.

## Why the PPAD lower bound applies

For clarity the degree premise of (4) can also be seen directly in this encoding. This is the matching functional and prefix substitution of [Braulov–Filmus–Smal, v1, Lemmas 5.3–4](https://arxiv.org/pdf/2612.37676v1). Work over $`\mathbb F_p`$ through degree $p-1$. Replace each prefix variable by the sum of its edge bits, expand and multilinearize. Evaluate a squarefree edge monomial at zero for nonmatchings and at $`c_j`$ for a matching of size $j$, with $`c_0=1`$ and $`(-1-j)c_{j+1}=c_j`$ through $j=p-2$. This is well-defined on the Boolean quotient in that degree. A substituted prefix square minus itself is a sum of collisions modulo edge Boolean axioms, and collisions remain nonmatchings under further products. Equivalently, reduce powers one at a time without increasing degree.

A nonterminal falsifier after substitution vanishes at every local assignment of weight zero or one, so every surviving multilinear term contains a collision. For the final falsifier multiply $`1-\sum_{e\ni v}x_e`$ by an edge monomial of degree at most $p-2$. A nonmatching contributes zero. If the matching covers $v$, precisely its incident edge survives and cancels the constant contribution. Otherwise either side gives $-1-j$ possible extensions in the field, giving cancellation by the recurrence. This annihilates every literal refinement of width below $p$ while sending one to one.

The field-uniform lower bound of (1)–(4) now applies to every PPAD protocol by its integer endpoint weights, regardless of how an alternative protocol would wire or label its vertices. No hypothesis on a particular decoder or a proposed simulation is needed beyond the three cited definitions.

## Attribution and checks

GKRS §4.3 uses many sources for PPADS versus PPA and §4.2 Remark 9 gives the partition obstruction. [Li, Pires and Robere, ITCS 2024, Theorem 39 and Lemma 45](https://doi.org/10.4230/LIPIcs.ITCS.2024.74) give an intersection separation in the **decision-tree** model, with SOPL on the upper side. The present upper side uses PPADS, permits cycles and prices the two actual local protocols in communication bits. No novelty claim for the class relation, the wiring technique or the matching family. The conclusion concerns communication only.

[The finite check](ports.py) tests all 28 oriented site patterns including the reversed orientation of terminal ports relative to update ports. Using the same orientation there in an initial implementation produced duplicate successors. The corrected version also checks mutual proposals and the undirected interpretation on all 4096 inputs of $`K_{1,4}`$ (wiring only), and 932 inputs within Hamming distance two of either constant assignment for $`K_{2,5}`$. The proof above, including all other assignments and input lengths, is by hand.
