# Selecting a full endpoint with the colour fixed in advance

**Result for [alternative](../../../../../../OBLIGATIONS.md).** At fixed output locality, exact search reduces to selecting a full answer on either monochromatic side separately. Blue costs one extra bit and no increase in locality. Red costs one extra bit and locality at most $`K^2+K+2`$. In each case every old answer has exactly one image and every new answer decodes. Thus even *knowing* the common colour can leave the full selection task PPAD-hard. On each of these two images by itself the decision takes constant output.

## Model and quantifiers

Use the [sprint conventions at the starting revision](https://github.com/amcnamara/research-complexity/blob/42aa24a52fe90123a9fdf7eb7d71019900045588/programs/ppad/CONTROL.md). Fix $K$ before taking input length to infinity. Each output of $S,P$ on $m$ bits is a printed truth table on at most $K$ named bits. Let $`s=0^m`$ with $P(s)=s$, $`S(s)\ne s`$, $P(S(s))=s$. Only mutual edges $`u\to S(u)`$ with $P(S(u))=u$ count. Write $E$ for the **other** vertices satisfying exactly one of $P(S(u))=u$ and $S(P(u))=u$. This excludes isolates and counts a loop in both directions. An answer here may itself be the source of a different path. Summing indegrees minus outdegrees gives zero. Since $s$ contributes $-1$, there is one more sink than source in $E$, so $`|E|`$ is odd and positive.

A full selector returns any member of $E$. A selector on side $b$ owes such a member only if every member starts with $b$. The decision separator owes just the common bit on the union of the two sides. No promise recognition is charged. All machines here are uniform, deterministic and exact, with polynomial running time in the full printed length $N$ on **all** strings, including malformed, invalid-source and mixed strings. They see all tables and all wiring. The reductions below concern valid sources. Syntax and source conditions can be tested first in polynomial time, with a fixed dummy output on invalid input.

## Two one-call reductions

Both target graphs have source $z=(0,s)$. Drop the first bit of the answer. The following identities hold for the whole graph, even when the original has mixed colours.

**Blue.** For each $`F\in\{S,P\}`$ set $`F_0(c,u)=(0,F(u))`$. The blue copy has the original graph. No map outputs red, so red vertices are isolated. The source conditions persist, and $`E_0=\{0\}\times E`$.

**Red.** Choose one index $i$ with $`S(s)_i=1`$. Use the single comparison $`D(u)=[S(P(u))_i=u_i]`$. Define

```math
\begin{aligned} S_1(0,u)&=(1,s), & S_1(1,u)&=(1,S(u)),\\[0pt]
 P_1(0,u)&=z, & P_1(1,u)&=\begin{cases}(1,P(u)) & D(u)=1,\\[0pt] z & D(u)=0. \end{cases}\end{aligned}
```

A genuine edge into $u$ implies $D(u)=1$, so every red-to-red original edge survives. Conversely, a red-to-red mutual edge requires the original two proposals. A failed comparison can only remove a nonmutual predecessor proposal. Since $P(s)=s$ and $`S(s)_i=1`$, $D(s)=0$. Hence $z$ is a valid source and feeds $(1,s)$. This is the only mutual edge from blue since all blue successors point there and its sole predecessor is $z$. No successor points to blue. Thus the old source becomes internal and every other blue vertex is isolated. In particular $`E_1=\{1\}\times E`$. Testing equality to the all-zero word at every new vertex would have used unbounded locality. The single comparison avoids that test.

**Cost.** In the red construction $`S_1`$ reads at most $K+1$ bits per output. The composed bit in $D$ reads at most $`K^2`$, the comparison one more, and the tag and a predecessor bit together at most $K+1$ more. Let $`L=K^2+K+2`$. With fixed-width names, the two target maps together use $`O((m+1)(2^L+L\log(m+2)))`$ bits including wiring. Use $L=K$ for blue. The choice of $i$ uses one evaluation at zero. The reduction gathers the named coordinates of each local expression and tabulates it on their union. Even scanning the original input anew for each output and each local row costs $`O_K(N^2)`$ bit operations at fixed $K$ with sequential scans and fixed-width records. Output length is $`O_K(N)`$ in the fixed-width format. One call and $O(m)$ decoding suffice. No advice, randomness or consistency between calls is used.

## What follows for PPAD

* **Membership direction, independent of hardness.** Exact search at any fixed $K$ has a total PPAD formulation, allowing a dummy answer on invalid syntax or source. Expand local tables into ordinary circuits. At each vertex with neither mutual edge, change both proposals to self. No such vertex had a mutual edge, and each now has only its loop. No other edge changes and the source remains valid. The two tests and multiplexers take polynomial circuit size, with no output locality requirement. Every permissive End-of-Line solution now decodes to a genuine other endpoint. A polynomial-time procedure for all PPAD searches therefore supplies a full selector and, by projecting its first bit, a separator. Even on mixed valid inputs the projection is a legal bit. A lower bound excluding every polynomial-time selector on either fixed side at one fixed locality would imply $`\mathrm{PPAD}\nsubseteq\mathrm{FP}`$ and hence $`\mathrm P\ne\mathrm{NP}`$ by the polynomially balanced witness prefix languages. The same implication holds from a separator lower bound. Indeed, if P equalled NP, prefix extendibility for the total relation would be decidable in polynomial time and the polynomially many prefix choices would suffice.
* **Hardness direction, external premise.** Liao, Sotiraki and Zampetakis, [v1, 8 December 2026](https://arxiv.org/abs/2612.13413v1), [section 2.2 and section 3.2, Definitions 3.5 and 3.7, Theorems 3.6 and 3.11](https://arxiv.org/pdf/2612.13413v1#page=10), report PPAD-completeness of exact search at some absolute $K$. Definition 3.7 has precisely these source conditions and excludes zero and isolates. Their locality counts distinct inputs in each backward cone, so traversing each cone and tabulating at most $`2^K`$ rows is polynomial in the given circuit description. Their polynomial-time result at every constant locality concerns permissive answers. The arXiv record reports ITCS 2027 acceptance. Treat Theorem 3.11 as EXTERNAL-PREPRINT here, without independent verification of hardness. Applying the two maps gives PPAD-hardness, under promise-respecting all-output search reductions, on each fixed side at some constant locality. A common upper bound $L$ works for both. This formulation avoids claiming that checking the global colour promise lies in P.
* **Boundary.** In particular a full selector on just the blue side at locality $K$ suffices for unrestricted-colour exact selection at that same $K$. The promise alone does not remove the search burden. Projecting away the suffix removes the decoder in this proof. Returning the constant colour on either image conveys nothing about which old endpoint to choose. No lower bound on the two-sided decision or unconditional separation follows.

## Verification

[Colour.lean](Colour.lean) proves the source and answer identities for arbitrary vertex types. Its read function need only distinguish $s$ and $S(s)$. For the locality bound instantiate it with the chosen coordinate. From the repository root run

```sh
(cd lean && "$HOME/.elan/bin/lean" ../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-selection/Colour.lean)
```

Lean 4.19.0 reported `propext` for `blue_source`, `blue_answers` and `red_source`, and `propext`, `Classical.choice` and `Quot.sound` for `red_answers`. Encoding costs, complexity consequences and external comparisons are mathematical arguments outside this check. No independent review or priority is claimed.
