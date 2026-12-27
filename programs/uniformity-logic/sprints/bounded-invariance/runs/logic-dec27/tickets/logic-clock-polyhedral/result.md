# Exact half on a cubic polyhedral graph

CLOCK · [clock and symmetry](../../../../../../OBLIGATIONS.md) · candidate for independent review

**A prescribed-size inspector exists if and only if $`\mathrm E=\mathrm{NE}`$.** Here the witness is one simple planar cubic graph on at least four vertices that stays connected after deletion of any set of at most two vertices. Exactly half its vertices must give true when taken individually as the singleton $F$ on this same graph. The explicit ordinary first-order sentence has just equality, adjacency, $F$ and two reusable variable names. No ordering, embedding, extra relation or bipartition is given. Reject zero.

The algorithm is deterministic and uniform across descriptions, with polynomial time in the unary size plus two per fixed description. It pays for all setup, rewriting, calls and output. No degree is supplied. Even a polynomial unary algorithm for one particular fixed sentence implies the equality. The equivalence leaves the class equality open.

## Why three connections suffice

Every nonempty proper region with fewer than three exits fails the graph condition. This excludes both the [previous caps](../logic-clock-planar/planarity.md) and [two-exit detours](../logic-symmetry-bipartite/units.md). A [rigid replacement of 23 vertices](pole.md) has three exits. Using only unary set operations from the singleton, all 23 positions are readable from twelve possible voting points or from any of the three terminals when entering along an already named edge. Equal small shores of three-edge cuts cannot overlap properly. This gives unique positions even on malformed inputs.

[Directed rings](rings.md) alternate twelve and eleven eligible starts per replacement. Incoming ports encode a word, while a third port connects across to a neighboring ring. A square sits on each side of a sphere with every missing logical direction connected to its partner across the boundary. Local agreement along the boundary forces a single pair of equal squares at exact half. The core remains connected under any two deletions. Three-terminal substitution preserves both this condition and planarity for every choice of the encoded words.

For a blank machine $M$ with exact accepting transition counts $`A_M`$ the entire positive spectrum is

```math
 \{184d(t+1)^2:t\in A_M\}.
```

Choose $`d\ge3`$ with $`4d\ge q+4`$ for the finite machine alphabet of size $q$ including sheet and sign fields. All choices, including the syntax, precede the size. An initial accepting stop uses side one on each sheet. The unary map costs $`O_M((t+1)^2)`$ including writing.

## The two time implications

Use $`\mathrm E`$ and $`\mathrm{NE}`$ for deterministic and nondeterministic time $`2^{O(b+1)}`$ on $b$ bits. For the **upper implication** give the size $n$ in binary with the linearly encoded description. Reject sizes below four and odd sizes. Guess one adjacency list, check simplicity, symmetry, ranges and degree three. Check reachability after deleting every set of zero, one or two vertices, using at most quadratically many graph scans for the choices of deleted sets and polynomial time per choice.

Verify planarity by guessing a cyclic ordering at each vertex and counting orbits of the map taking an oriented edge $(u,v)$ to $(v,w)$ where $w$ follows $u$ at $v$. For $m$ edges require $n-m+f=2$ with $f$ orbits. The [rotation proof](../logic-clock-planar/inspection.md#recognition-of-an-arbitrary-witness) at `281dbaf0d35b63a0b35bc3067aa9bd47467dbbdc` checks both directions, including recovery of the sphere drawing. This certificate is hidden from all evaluations.

Evaluate the same sentence for all $n$ first points, using at most $`(n+1)^2`$ assignments per subformula and scans for quantifiers. Compare twice the count of true starts to $n$. Every branch takes a fixed polynomial in $`|\theta|+n+2`$. Thus the joint binary language belongs to $`\mathrm{NE}`$. Under the equality, deterministic time $`2^{O(|\theta|+1)}(n+2)^{O(1)}`$ suffices including conversion from unary.

For the **lower implication** use the [previous fixed test](../logic-clock-planar/inspection.md#one-fixed-sentence-for-the-hard-implication). The linear-overhead triple $`(P,x,1^a)`$ asks whether the listed nondeterministic machine accepts $x$ through $`2^a`$ steps. Reject malformed triples. A direct simulation scans the description and the used tape portions per step with an effective polynomial bound in the input length plus $`2^a+2`$. Every $`\mathrm{NE}`$ language reduces to this one with its fixed machine and $`a=C(|x|+1)`$ for a fixed integer $C$, hence linear output length.

On unary $`j\ge1`$ convert to binary $1y$ and test the triple encoded by $y$. This has an effective polynomial cost in $j+2$. Choose a fixed positive integer $D$ with $`(j+2)^D`$ strictly exceeding the cost on all branches. Apply the [SYNTH timer](../logic-synth-orders/trace.md#uniform-inspection-for-arbitrary-descriptions) at `1c40eff9c4cafd828760b547b0fee358d5b69715`. Guess the positive number of marks on the data and $D$ timer tapes simultaneously, with both delimiters, return to the left delimiter and stay once. This consumes $2j+3$ transitions. Each timer crosses the marks to the opposite delimiter in $j+1$ signals and uses the next signal to reverse in place and relay on the same transition. Send a signal to the first timer each step, run the test concurrently and store the answer. Allow acceptance only at the first final relay on success. Infinite guessing cannot accept.

This gives one blank machine accepting at exactly the strictly increasing times $`T(j)=2j+3+(j+2)^D`$ corresponding to successful indices. Compile it once by the ring construction. For every binary $y$, even empty, the triple test succeeds exactly when the resulting fixed sentence has a balanced polyhedral witness at

```math
 n=184d(T(j)+1)^2,\qquad j=(1y)_2 .
```

The binary size takes polynomial time to compute and has linear bit length in $`|y|+1`$. Writing $`1^n`$ and executing any polynomial unary algorithm for this fixed sentence cost $`2^{O(|y|+1)}`$. Composition with the triple reduction proves $`\mathrm{NE}\subseteq\mathrm E`$. The opposite inclusion is immediate. No clock for the hypothetical inspector enters the construction.

## Review decision

[Verification and prior work](checks.md) distinguish the finite certificate, the Lean arithmetic and the hand proofs. Independent review should first try to make one vertex belong to two passing pole reads, then try a partial switch of the boundary between pairs of sheets. The argument requires both the reserved starts and the full seam checks. Priority is open.

A distinct further restriction is to exclude nontrivial three-edge cuts, allowing only those isolating one vertex. Every replacement used here has a three-edge boundary around 23 vertices and therefore fails that restriction. This gives a specific next boundary without claiming an algorithm or a separation for it.
