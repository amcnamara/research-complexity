# Exact successful sizes and the two uniform algorithms

Use the [prefix construction](prefix.md). For each fixed nondeterministic machine $M$ on a blank one-sided tape with initial head at zero, the following extra tests give an effective sentence $`\theta_M`$. A legal branch never moves left of zero. Use stationary accepting loops, with acceptance persisting. Include the initial configuration at time zero.

**Exact spectrum.** On some labelled simple graph of size $n$ there are at least $`\lceil\log_2(n+1)\rceil`$ starts of each sign precisely when, for some integer $`a\ge1`$,

```math
 n=2^{d+2a}-1
 \quad\text{and}\quad M\text{ accepts by time }2^a-1 .
```

Here $d$ is the overhead parameter, effectively fixed by the tile alphabet. This is an equivalence of **existence**. No exact multiplicity is needed.

## Arranging the grid

Only selectors have the extra tests. Use the unary earlier and later predicates of the prefix proof. At the current selector require axis $X$ if no earlier selector exists, axis $Y$ if no later selector exists, and the opposite axis at each immediate successor. A later selector $z$ is immediate if every column incident with $z$ is incident with every later selector. More explicitly the additional part after testing later is

```math
 \forall y\,((R(y)\land E(z,y))\to
     \forall z\,(\mathrm{later}_i(z)\to E(z,y))).
```

After qualification every selector is good. Strictly nested column sets give precisely the successor by this test. Thus $`m=2a`$ for $`a\ge1`$, and axes alternate. These tests can only reduce the number of good selectors before the size argument, which used arbitrary passing subsets.

At the top level each of $A,S,H,V$ now contains exactly one vertex per address $`(x,t)\in[0,T-1]^2`$ with $`T=2^a`$. Interpret the bits in selector order, least significant first separately on $X$ for position and $Y$ for time. Equality checks and required edges from $A$ force all three copies at each such address to carry its tile. Impose the following.

* At each selector $i$, on **every** edge from $S$ to $H$, check the $i$-bit of the target. For a $Y$-bit it must agree with the source. For an $X$-bit flip exactly if the source is adjacent to every earlier $X$-selector. Use the same rule on $S$ to $V$ with axes interchanged. For example carry at $x$ uses $`\forall y\,((\mathrm{earlier}_i(y)\land X(y))\to E(x,y))`$. The carry test at the source is unary. Forbid no edges needed by the prefix construction, whose copies use separate blocks.
* At a selector with no later one, test the top level, defined now by its own marker. Zero and last coordinates are unary tests using no neighbors or all neighbors among selectors of that axis. At every top $S$ point off the right boundary require a top $H$ neighbor. At every top $S$ point off the last time require a top $V$ neighbor. Forbid such top edges out of the respective last coordinates. Enforce the horizontal and vertical tile relations on all these top pairs and the unary boundary and initial rules on top $S$.

All tests use at most two names. The bit checks recover ordinary successor. The low run of ones changes to zeros, the first zero to one and the higher bits are unchanged. The boundary rules exclude wraparound. Consequently after qualification the required neighbors are at the correct addresses, all local relations hold on the whole grid, and a second copy with an incompatible tile at the same address cannot be substituted for another neighbor. Edges elsewhere cannot dispense with a required top pair. Conversely use exactly these horizontal and vertical edges in the two extra blocks, leaving them empty below the top.

## A finite tile alphabet for blank acceptance

Each cell symbol records its tape letter and optionally one head with its state and one enabled **outgoing** instruction for that state and letter. Use a permanent accepting state, including a stationary instruction for every possible scanned letter there. A rejecting stop may have a stationary nonaccepting loop. A boundary symbol is distinct from all cell symbols.

A tile consists of a left, center and right cell symbol with boundary permitted only on the sides. Require boundary exactly at the corresponding missing position. Adjacent horizontal triples overlap on two symbols. This forces one row of symbols, including the same branch choice wherever the head is read. At time zero require blanks, the initial head at position zero and no other head. At all times forbid moves out of the tape segment. For a vertical pair compute the required next center from the lower-time triple.

* The old head, if central, writes its specified letter. Otherwise the central letter stays.
* A head arrives exactly from a left neighbor moving right, a central head staying, or a right neighbor moving left. Carry the specified next state and allow any enabled new instruction there. Forbid multiple arrivals.
* At the last time require any head to be accepting.

This is an effective finite list of unary and pair tests on tags. From the initial row, induction gives exactly one head and a valid transition at every step, so the last test enforces acceptance. Conversely an accepting branch of at most $`T-1`$ steps uses only positions $0$ through $`T-1`$, since each step moves by at most one. Extend by the accepting loop. Fill the top with its triples and use any matching tags below. The prefix construction gives exactly the claimed size. At all other sizes equality or axis alternation fails. This proves both directions of the spectrum statement.

## From a logarithmic detector to full bounded inspection

Suppose one computable algorithm decides the logarithmic question through a unary bound, in polynomial time for each fixed first-point sentence. Fix a least fixed-point sentence $`\chi`$ with auxiliary order over a relational vocabulary. Let $`W_\chi(j)`$ say some structure of size $j$ admits two orders giving different answers.

Compile a blank machine first. Guess $`j\ge1`$ in unary by continuing or stopping, guess one labelled table for each relation and two permutations of that same domain, validate them and accept precisely on disagreement on those tables. Infinite guesses never accept. For each fixed $`\chi`$ there is an **effectively constructed** increasing polynomial upper bound $`P_\chi(j)\ge1`$ on the time of every branch finishing that length guess. Indeed table and permutation lengths are polynomial. Evaluate subformulas recursively, iterating a positive fixed point of arity $r$ through at most $`j^r`$ strict increases and a final test, enumerating all tuples for each update. Multiply the bounds for nested evaluations and allow full scans for each lookup. A fixed number of tapes can be simulated on a one-sided tape by storing tracks and head marks and sweeping the used interval per step, increasing the bound quadratically up to machine constants. This clock belongs to the evaluator alone.

Compile the machine to $`\theta_M`$. Given a positive horizon $J$, choose

```math
 a=\lceil\log_2(P_\chi(J)+1)\rceil,\qquad
 N=2^{d+2a}-1\lt 2^{d+2}(P_\chi(J)+1)^2 .
```

Compute by integer doubling and write $`1^N`$ in polynomial time per description. Ask the bounded logarithmic detector once. If there is a disagreement through $J$, the machine accepts by $`2^a-1`$ and **exactly** $N$ works. If the detector answers no, return invariance. If it answers yes, some disagreement exists at a finite size, possibly **above** $J$. Enumerate all structures and order pairs at successive sizes $1$ through $J$, stopping at the first disagreement. Return the exact answer.

For a globally invariant $`\chi`$ the scan is never entered. Otherwise, with first disagreement $`j_*`$, it examines at most the sizes through $`j_*`$, even for arbitrarily large inputs. Its enumeration cost is bounded by a constant for this $`\chi`$ apart from polynomial unary handling. This is a single algorithm. It does not compute $`j_*`$ in advance or require an effective bound on that constant. The rounded query **alone** need not decide the input. A bound of zero needs no query. The same argument would work from an exact-size detector by asking just at $N$.

## From full bounded inspection back to the logarithmic question

Given any first-point sentence, guard a binary input relation to be simple and symmetric on a positive domain. Replace $F$ on an argument by equality to a fresh variable $z$, avoiding capture. This gives an order-independent unary test $U$ in the larger logic. In the auxiliary order form the following test on each of $`X=U`$ and $`X=\neg U`$.

Use ranks starting at zero. Truncated addition on ranks is a positive least fixed point. Start with all triples $`(v,0,v)`$ in rank notation, and advance the second and third coordinates simultaneously by immediate successor. Define a partial map sending rank $r$ to $`2r+1`$ when present by adding $r$ to itself and taking the successor. Pair the first $X$-point with rank zero and close under simultaneous next $X$-point and this partial map by another positive least fixed point. Accept the test if a reached pair has second component with **no** image under the map. The map is already defined independently of the pair construction.

Indeed the $j$-th $X$-point, one-based, reaches rank $`2^{j-1}-1`$ while that rank exists. The first impossible next rank occurs precisely at $`2^j\gt n`$, giving the required $`|X|\ge\lceil\log_2(n+1)\rceil`$. An empty $X$ fails. The conjunction therefore does not depend on which order was used. Conjoin it with membership of the first point in $U$. On a qualifying graph both first-point choices occur and give disagreement. Everywhere else the output is constant false. This direction preserves each exact size and the identical inclusive bound. Complement the invariance answer.

These directions compare existence of algorithms at the stated quantifiers. They make no effective-exponent or exact many-one claim for the rounded direction. Global existence without a bound is already undecidable by the exact spectrum for blank machines. The bounded comparison needs both algorithms above.
