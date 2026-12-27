# Exactly how far may local reversals go?

Use the [same model](direct.md#model) with all of the original $C$ charges. Let $`L=L(m)=\lceil\log_2(m+2)\rceil`$. Fix an integer radius $`0\le R(m)\le m+1`$ computable from the binary length track in polynomial time in $m+1$ and $`O(L^2)`$ space. No monotonicity assumption is needed.

A rightward stretch of steps $`a+1,\ldots,b`$ satisfies

```math
 p_u-p_v\le R(m)\qquad(a\le u\le v\le b),
```

where $`p_i`$ is the original proof position after step $i$. A leftward stretch satisfies the reflected test. Include the initial position and the result of the last move of each stretch. Use either sign at will. Require that every successful custom run can be partitioned into at most $dL$ such stretches for some constant $d$. The partition may depend on all of the supplied proof. No such test is added to the original host.

**Candidate sharp bound.** Define

```math
 g=\left\lceil ((m+2)L)^{1/4}\right\rceil,\qquad
 h=\max\{L,\min\{g,\lceil R(m)^{1/3}\rceil\}\}.
```

- Every fixed such $C$ source has a $W$ simulation with full length $`2^{O(h)}`$ at custom length $m$, exact on every proof and writable in time polynomial in the expanded length. The simulated outputs on arbitrary target proofs are source outputs or $`\tau`$.
- For each radius function one fixed sound source meeting the restriction with **one** stretch has the following property. For every fixed sound $W$ target, at every sufficiently large $m$ a fraction tending to one of the words require full proof length $`2^{\Omega(h)}`$. This permits any replacement proof whatsoever.

Thus $`R=O(L^3)`$ gives direct polynomial-time writing. If $`R/L^3`$ is unbounded no polynomial worst-case length is possible. For the unrestricted writer question, denote this cubic-radius class, allowing arbitrary fixed factors, by $J$. We obtain

```math
 P(W)\quad\Longleftrightarrow\quad P(J).
```

One direction uses the exact compiler below. For the other implement the sweep test in $C$ including stationary timeout on attempted violations, as in [the writer comparison](writers.md#the-separate-comparisons). Each successful sweep has radius zero. This conclusion leaves larger radii open for unrestricted release.

## Lower bound at every sufficiently large length

Let $r$ be the largest power of two at most $L$. Choose $n$ the largest power of two at most $`\max(1,\min(R(m),g^3))`$ and $t$ the largest power of two at most $m/n$. At sufficiently large lengths $`g^3\lt m`$. Treat small exceptions by fallback. Use the first $`u=tn\gt m/2`$ data bits as $t$ labels of $n$ bits, ignoring the rest. Use the [same group template](direct.md#lower-bound-with-many-independent-intervals) with $r$ repetitions per label and $m$ increasing tautological clauses at the end. A one-valued index needs no selector bits.

At each interval walk forward then backward $r$ times, returning to its first cell for the next repetition. Then go forward to the next interval. The internal cuts cost $`2r+1\le3L`$. No backward displacement from any earlier position exceeds $`n-1\le R(m)`$. This includes stationary singleton intervals. There are $`2^u`$ distinct outputs of the legal sound template. The complete branch still needs at least $`2^m`$ bits. Uniform random words induce uniform independent labels.

Put $`z=\min(g,\lceil R(m)^{1/3}\rceil)`$. Whenever $`z\ge2`$ we have $`n\ge z^3/16`$. Also

```math
 tr \gt \frac{mL}{4n} \ge \frac{mL}{4g^3}=\Omega(g).
```

Use the [same cut record and splice](direct.md#one-monotone-pair), including the monitor, middle symbol and start configuration. At full length at most $S$, for $`m\le S\lt 2^m`$ and $`b_E L(S)\lt tr`$, at most $`2^{u-n+c_E L(S)^3}`$ distinct outputs can have such proofs. The changed arithmetic uses $`O(L)`$ bits to monitor the template, with no need for the target to compute $R$. The parameters may be fixed in the counting argument.

Choose sufficiently small $`\epsilon_E\gt0`$. For $`z\ge (2/\epsilon_E)L`$ take $`S=\lfloor 2^{\epsilon_E z}\rfloor`$. The sweep inequality holds and $`c_E L(S)^3\le n/2`$ for large $m$, giving exceptional fraction at most $`2^{-n/2}`$. In the other case $`h=O_E(L)`$. At most $`2^{\lfloor u/2\rfloor+1}`$ outputs can have any proof of at most $`\lfloor u/2\rfloor`$ bits, simply by counting strings. This proves the two assertions about length and exceptional fraction uniformly over the regimes.

## A sliding neighborhood for the upper bound

Take the expanded length $`N=2^{Dh}+m`$, with a positive integer $D$ chosen sufficiently large. From the binary track recover $m$ by deleting the highest set bit of $N$, recompute the prescribed type and reject other lengths. This works even for oscillating $R$, since $`m\lt 2^{Dh}`$. Handle $N=0$ as a rejected type. Compare exponents before forming powers. Clocks and work coefficients below are fixed per source and radius algorithm.

If $`R(m)\gt g^3`$, use the [expanded simulation](direct.md#matching-upper-bound-at-every-source-length) at the same padded size, increasing $D$ if needed. Its layout and scans only require at least that much room and the original length. In the other case, set $`r_0=\max(1,R(m))\le h^3`$. Partition the marked proof positions starting at zero into blocks of $`r_0`$ positions, shortening the last if needed. Use an intermediate checked path with $`O(h^3)`$ space. The [sliced history implementation](writers.md#from-one-checked-path-to-sweeps) works verbatim with $h$ slices of $`O(h^2)`$ bits, $`O(h)`$ complete traversals including returns, and $`L(N)\ge Dh`$. The path still has time polynomial in $m+1$, since $h$ is polynomially bounded. The padded history fits by increasing $D$. The typed length determines all widths.

Choose a partition and signs and guess its boundary states, checking the chronological run as follows. At the start of a stretch place a **center** at the block containing the initial position. Before a step the head lies in that block or one of its two neighbors. After a step that moves two blocks away from the center, shift the center by one block towards the head. This means two blocks from the *old center*, never a jump of the head. At a stretch end retain the true post-state but omit a now unnecessary shift. Initialize the next center from the new position. The center is an accounting device in the checked path.

On a rightward stretch the center never moves left. Indeed after the last shift to a center $i$ from $i-1$ the physical head was in block $i+1$. A first wrong shift would put it in block $i-2$. Even from the initial block $i$ to block $i-2$ needs at least $`r_0+1`$ steps of net retreat. The intervening block is full. The same argument applies in reflection. Thus within the stretch all steps with a given center form a single piece.

### Authentication of the physical computation

Process blocks in increasing order. Guess one immutable bit per data cell and force both markers. Use the [chronological post-state lists](direct.md#connecting-the-walk-to-the-chronological-computation) only at physical **block boundaries**. These are true proof cuts with at most $bL$ crossings each. Include the center and the current stretch, running signed extremum and host state. Guess the $`O(L)`$ stretch boundaries and full states once, requiring agreement at their actual times. Check the chosen displacement test at every step before a possible reset. Allow a last-step halt and include the resulting position.

At each block merge its two lists with initial and terminal events. Check strictly increasing times and alternating arrivals and departures, and simulate each visit on that block's actual bits. This time all internal moves are allowed until the stated exit. Require agreement with the full departure state and all original rules. The decreasing-predecessor argument gives one genuine chronological run. To charge **internal** cuts, rerun all visits to the block once per internal cut, counting crossings there including the final movement. This needs one counter at a time. Reject any overrun. It avoids storing a counter array as large as $`r_0\log L`$. Check a zero-step terminal visit as usual when the machine halted on an entry. The history is accepted only after all checks, including syntax and names.

### Emission

For center $i$ keep the three neighboring blocks $`i-1,i,i+1`$ with their incident lists, clipped at the ends. They cost $`O(h^3)`$ bits altogether. Slide one block at a time, retaining the shared data and lists. A shift from center $i$ to $i+1$ occurs on an actual crossing from physical block $i+1$ to $i+2$. A shift from $i$ to $i-1$ occurs from $i-1$ to $i-2$. Include the old center with each physical record to identify shifts and exclude stretch resets. These events together with the checked stretch endpoints locate exactly the real pieces at center $i$. A piece starts in the known neighborhood, uses just its symbols, and may leave it on its last move. Retrieve its initial state from the boundary or shift record and replay it. The last move reads the **departure** symbol.

Use one signed stream per stretch. At each center emit the true pieces of positive streams in step order, and the bits of each negative piece in reverse order by repeated simulation from its starting state. Concatenation with the indicated stream reversals gives the original chronological output. The number of full path records simultaneously needed is $`O(L)`$, each $`O(L^2)`$ bits, in addition to a constant number of blocks. All repeated simulations take polynomial time with hard bounds even on rejected guesses. A short final block and a single block cause no exception.

The physical $W$ producer first checks the **entire same path** by the sliced history test. In particular no unsound output can result from guessed symbols disagreeing across neighborhoods or from a bad last move. Reject untyped or invalid histories to $`\tau`$. A supplied successful source run yields the partition by the longest-prefix rule or a polynomial interval search. The writer records the genuine path and history. Failed custom proofs have a designated fallback format at $N$, and empty and common proofs are copied. This proves the upper bound.

## A wider semantic transfer

There is an improvement of the [time partition criterion](writers.md#a-larger-class-covered-by-the-writer-hypothesis) at **polynomial** lengths. Fix positive integers $c,d,p$. Now use block length $`r_0=cL^3`$, with the same center update and resets, but **no displacement test**. Allow arbitrary motion in either direction. In each of at most $dL$ intervals, require at most $`pL^2`$ distinct names live just after shifts through any one center cut, taking the union over both directions inside that interval. Ignore movements entirely within a neighborhood for this test. Liveness still concerns the full original computation. Let $D$ comprise the $C$ descriptions for which some such constants work on all successful runs.

**Claim.** $`P(W)\Longleftrightarrow P(D)`$. This class contains both $J$ and $`C_{\mathrm{phase}}`$.

For $J$ take $c$ large enough. A monotone center uses any cut at most once per stretch. For the old phase condition each center cut between $i$ and $i+1$ sees a subset of the events at just two physical cuts, from block $i+1$ to $i+2$ or from $i$ to $i-1$. Thus doubling the union coefficient suffices. The containment of $W$ for the writer implication follows as before.

For the forward implication, on the supplied proof precompute liveness and run a polynomial interval test for each possible pair of endpoints, starting the center afresh each time. A shortest path from time zero to halt in the acyclic graph of successful intervals gives a partition of minimum size. Resolve ties deterministically. There is no reliance on heredity after changing a center's starting location.

Use the preceding cubic-space authentication of physical blocks with the [last-use annotations](writers.md#producing-a-different-tautology). All steps between successive shifts or temporal boundaries give a piece at one center. Keep the three blocks and their incident physical lists. Decode the incident center events from them. Each center cut has at most $2bL$ shifts across **all** intervals combined, by the two physical cuts just identified. Reset connections are temporal. Check every shift and interval endpoint by actual simulation and test the proposed unions. A center may now have multiple pieces in one interval. Emit their constraints in chronological order **within this center and interval**.

Apply exactly the [wire construction](writers.md#wires-in-the-printed-formula) with centers as cells and shifts as spatial connections. The two center dictionaries for the current interval, its flags, two temporal vectors and active window still take $`O(L^2)`$ wires. Keep the temporal vector through the last step even on a physical move which would have triggered a shift. All center interfaces are computed from common physical records. The time, space, name and stream counts are unchanged in order. The proof of (1) there uses only the unique chronology and equality across the connections. Thus it applies to these larger pieces. The same canonical path comparison and timed release give the exact writer into one new unrestricted system.

**Stress tests.** The [two-cell example](projection.md#the-relation) violates the old time partition even after adding contradictory units to make it sound. It has radius one, so this wider test includes it. This does not contradict the projection bound. A swept block can output both terminals in its own chosen order without that test's localization. To defeat the **wider** test as well, place the two endpoint cells of each example interval at opposite ends of a region of length $`2^a`$ at $`m=2^{2a}`$, with $`2^a`$ regions. Ignore interior data, walking through them while keeping the active wires unchanged. Each physical cut still costs $`O(L)`$. For each fixed $c$ and all large $a$, a center cut well inside a whole region is crossed on every group trip regardless of the starting center consistent with the left endpoint. Its live union contains the $k$ distinct group wires. More than $dL$ disjoint regions require a split for every fixed $p,d$. The assignment argument for discarding the gadget on release still applies. Even this larger test is sufficient only.
