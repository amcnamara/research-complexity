# The cost of discovering or certifying a second port

Keep the [signed promises](result.md#problem-and-comparison). The supplied triangle is in a charged box. Let $p$ be **any named actual port** of it, with its original orientation known. A witness for a second port in the same direction costs one more index and two label checks. Such a pair certifies the net sign. A witness that $p$ is wrong costs the two strictly increasing opposing indices and four label checks. This witness is unique. Absence of that witness is the hard case. Knowing that the total count is odd still permits a singleton.

For clarity these are different tasks.

| Question on an odd box with $p$ known | Evidence or worst-case observation cost |
|---|---|
| Is there another port in the same direction? | One guessed index verifies yes. Even on a yes instance deterministic discovery can require $`\Omega(S)`$ label reads. |
| Is the vote of $p$ wrong? | A unique sorted opposing pair verifies yes. A single additional index in the opposite direction is insufficient. |
| Is the vote of $p$ correct? | A matching pair suffices when there is one. On singleton inputs even verification of an arbitrary accepting name can require $`\Omega(S)`$ reads. |
| Is the count exactly three, given only odd parity? | A sorted triple verifies yes. Certifying a singleton can require the same linear cost. |
| Is the **actual count supplied**? | For known count $c$ there is one sorted tuple of length $c$ containing only ports. This certifies either sign using at most six vertex reads. |

For the insufficient-index claim, one port of each direction forces a third because the box is charged. Either direction for the third makes a nonzero charge. In the top row of [the layout](seam.md#independently-supplying-a-face) keep the first two opposite and use either sign in the last slot, with the graph below chosen to have that same final bit. This shows the information limit of just those two directions. The following experiment allows queries **anywhere**, including to the exterior.

## One inlet and two optional edges

Let $Z$ ask for existence on a Boolean circuit $C$ with at most one accepting word. For $k$ input bits write $`B=2^k`$. Use $t=2$, $S=36B$, $W=2S$. Take the [earlier two-pair construction](https://github.com/amcnamara/research-complexity/blob/3c8bf59bd99097072b3e9ad8b53e4ed66f026135/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-sparse-ports/geometry.md#a-sparse-change-along-the-seam) with both pairs in the same row of boxes. This is the previously available special case, now used with parity and a specified minority test.

In background $2$ place the mandatory bottom edge and the detached diagonal from $`(W-S/2,S/2)`$ to its northeast neighbor, both with colours $0,1$ in that order. Give the lower triangle of the diagonal, word $021$, and parity **odd**. The fixed exterior port $p$ enters the bottom left box on the seam. Every active word $i$ contributes two upward seam edges with lower heights $8i+2$ and $8i+6$, each of word $`(z,1-z)`$.

No height pair overlaps or meets the inlet or a corner. All remaining vertices near each active edge are background. Thus each gives one full triangle on each side with opposite signs. The inlet gives a positive left face, the diagonal gives opposite full faces, and nothing else is full. The only possible occupied boxes are precisely the ones in the table, with the right one empty on blank.

| Situation | Ports left, right | Charges left, right | Status of $p$ |
|---|---|---|---|
| No active word | $1,0$ | $1,0$ | Sole port |
| One active word, $z=1$ | $3,2$ | $-1,2$ | Minority |
| One active word, $z=0$ | $3,2$ | $3,-2$ | One of three entrances |

All cases meet radius zero with the correct exterior total and parity. Take $z=1$ for the reduction from $Z$. The right sum is twice the existence bit. One computes the candidate word by dropping three low height bits, tests the range and offset, and evaluates $C$ once. With $g$ gates in $C$ this takes $O(k+g+1)$ gates and $`O((k+g+1)\log(k+g+2))`$ printed bits. The supplied component and all labels strictly inside its box agree between the three cases.

## Label observations

For fixed size give access only by vertex labels. On blank consider **any** acceptance transcript certifying decision zero. Count all setup, verification and decoding for that name. For every $i$ the change at $z=1$ is confined to a disjoint set of four vertices. Missing one set preserves the transcript, even adaptively, on a legal input of decision one. Thus every such acceptance reads at least $B=S/36$ labels. The same applies to certifying a singleton or that the named vote is correct. The $z=0$ controls give this bound for verifying **absence** of a second entrance. A deterministic finder promised a second entrance must query at least $B-1$ labels in the worst case. With two untouched slots either one can be activated and no one answer works on both. If the blank computation failed to stop within its budget, an untouched activation would preserve that failure. Scanning the perimeter gives the matching order for each task.

This rules out cheap conversions to the [earlier joint problem](https://github.com/amcnamara/research-complexity/blob/92cf44ec8296170e6aba006b98dceee6d6ef01ce/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-port-parity/result.md) regardless of how the names are chosen. Any active word of its unanimous tagged circuit gives a correct vote. The graph alone would also give a correct vote by guessing a nonzero endpoint, checking mutualities and reading the first bit. With $u$ setup probes, $v$ probes per proposal pair and $c$ decoding probes that requires $u+4v+c\ge B$ on this family. If a proposal bit costs $v'$ separately and vertices have width $m$, the safe bound is $u+8mv'+c\ge B$. Only one accepted transcript on blank is needed. The [new majority representation](result.md#from-the-grid) avoids the conclusion because a single active tag can be outvoted.

An explicit exhaustive candidate list for the supplied perimeter permits testing each position and summing the signs. The parity field and even a known **bound** on the count give no such list. The one-slot experiment also survives disclosing port parity for every box and the exact set of all exterior labels.

## Individual bits of the printed circuit

Here is a separate ordinary gate-list family at infinitely many printed lengths $N$. On its blank instance every accepting name certifying the zero answer must read $`\Omega(N)`$ individual bits. This proof uses the [aligned parent-index idea](https://github.com/amcnamara/research-complexity/blob/a72bd885742e10158e39bded149d72661afc0115/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-to-one/bits.md#print-the-addresses-without-revealing-their-values-elsewhere) in a special case with a single sensitive list, without a coding argument.

Take $z=1$ above. Compute all $B$ indicators of the candidate $k$-bit word by a binary prefix tree using $O(B)$ gates. After padding to a wire number divisible by $B$, print $B$ earlier wires, one false at offset zero and the rest true. For each word $i$ use an AND gate with first argument the base wire and second argument the indicator for $i$. Take the OR of these ANDs as the activity signal. Use fixed arithmetic to suppress the signal except on the seam at the allowed heights and supply the correct vertex label. On the original description there is no activity.

For any one of the $Bk$ low argument bits of these ANDs, changing that bit alone selects a true earlier wire. The base is aligned, so upper bits and gate order are unchanged. Exactly the chosen word activates. The geometric promise still holds with the same supplied data and now the decision is one. Syntax and length are unchanged. Each bit must therefore be read on every accepting zero transcript. The gate count is $`\Theta(B)`$ with $`\Theta(k)`$ bits per index. All printed fields including wiring, unary gate count and geometry give $`N=\Theta(Bk)`$. This proves the bound. The box side here is linear in $B$. The label-only obstruction can instead use a short oracle description. A full scan is polynomial in $N$ and the printed bound does not rule it out.

[The printed check](printed.py) builds the acyclic binary gates, computes the exact lengths and tests all $258$ individual bit changes for $k=1$ through $5$. It checks the seam near the changing region, the detached pair and neighboring positions. The exterior is supplied by the fixed override. [The separate cell check](access.py) compares all four candidate positions at $S=36$, including the two orientations. Arbitrary length follows from the construction.

## Ordinary complexity and the promise

For this paragraph take a polynomially bounded polynomial-time verifiable set of answers that is nonempty on the promise, with the correct decision read from **each** answer. Existence of such a representation for the supplied parity decision is equivalent to the existence of polynomially checkable certificates for $Z$ being zero, sound on every singleton. One direction uses the preceding fixed supplied grid and guesses a zero answer. For the converse use the [majority description](result.md#what-the-supplied-face-gives). Accept a sorted active triple with its majority, or one active word accompanied by a zero certificate for the circuit testing an active sorted triple. That circuit is always promised. The singleton branch is disabled exactly when there is a triple. This argument imposes no ambiguity cap on the zero certificates.

In particular a reduction to the old unanimous description or a polynomial-time decoder from an arbitrary supplied face would collapse the polynomial hierarchy to its second level. The implication uses the **promise** certificate for zero, with no condition on circuits with two or more answers. Here is the [prior argument](https://github.com/amcnamara/research-complexity/blob/3c8bf59bd99097072b3e9ad8b53e4ed66f026135/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-sparse-ports/result.md#why-a-reduction-would-collapse-the-hierarchy) in brief.

Write a second-level existential formula as $`\exists u\,\forall v\,D(x,u,v)`$ on $p$ and $n$ bits with polynomial-time predicate. Restrict the counterexample circuit for each $u$ using random binary matrices applied to $`(v,1)`$, demanding all-zero output, at every row count from one to $n+1$. For a nonempty set of $s$ counterexamples take the row count $`\lceil\log_2(2s)\rceil`$. The expected surviving count $`\mu`$ is between one quarter and one half. Pairwise independence gives probability at least $`\mu(1-\mu)\ge1/8`$ of exactly one. Indeed for survivor count $X$ the singleton indicator dominates $X-X(X-1)$. This is the isolation step of [Valiant and Vazirani, Theorem 1.1](https://ics.uci.edu/~vazirani/ValVaz.pdf#page=3).

Use $8(p+1)$ independent trials with the same matrix collection for every $u$. If every $u$ has a counterexample, a union bound gives a collection simultaneously isolating at least one singleton restriction for every $u$. For this collection no $u$ can have zero certificates for all its restrictions. If some $u$ has no counterexample, every collection allows that $u$ with all zero certificates. Hence the original formula is equivalent to a universal choice of collection followed by existence of $u$ and all certificates. All lengths are polynomial. This gives $`\Sigma_2^p=\Pi_2^p`$ and collapses higher alternations. It leaves the unrestricted reduction open.
