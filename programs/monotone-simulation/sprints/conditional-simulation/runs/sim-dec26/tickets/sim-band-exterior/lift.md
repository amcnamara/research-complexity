# From the exposed graph vote to all K3 starts

Assume the [fixed K3 model](cylinder.md#fixed-inputs-and-cuts). Fix one sufficiently large length $n$ and width $g$ that fits in the middle third. When truncated, a width-$g$ band starting at $a$ ends at the lesser of $`a+g-1`$ and the last weight. Starts include zero. Here are four equivalent requirements at polynomial size, **at these same dimensions and width**. A polynomial bound uses one degree across lengths, starts and choices made at those lengths.

1. One positive circuit $`R(G,z)`$ for the cube in (3) on an ignored prefix chain. It must satisfy
```math
   R(G,z_t)=\mathrm{HC}_v(G)\quad\text{for}\quad
   P\le |G|+t\le P+g-1,\qquad Q\le P\le P+g-1\le D. \qquad (5)
```
Here $P$ has the fixed branch weight subtracted when (5) comes from a central window. It suffices to have any legal $P$ in (5).

2. For every native graph start $`0\le a\le Q`$, a positive answer on that band of $`\mathrm{HC}_v`$.
3. For every K3 start $`0\le a\le n`$, a positive circuit exact on **all** words of its band.
4. One positive circuit on one full central K3 window of this width.

The choices in 2 and 3 can differ by start. One fixed positive circuit for every start without a changing argument would have to compute the function globally. Here the same circuit in 1 can be used with a **positive input specifying an offset**. No ordinary-size assumption enters these equivalences.

## Native selection

From (5) pin $`z=z_{P-a}`$ to get 2. Conversely given answers $`R_i`$ of size at most $T$, use

```math
\bigvee_{i=0}^Q
\big([|G|\ge i]\land[|z|\ge P-i]\land R_i(G)\big). \qquad (6)
```

Within the desired strip, $`i=|G|`$ passes both guards. Every passing index satisfies $`i\le |G|\le i+g-1`$. The charge is $`(Q+1)T+O(n^2)`$ using shared count thresholds. This works even off the prefix chain for every ignored word of the indicated weight. It gives (5) at any legal position. Implication 3 to 4 is immediate and 4 to 1 fixes the two opposed branches. The ignored-coordinate argument adapts [the earlier endpoint test (5)](https://github.com/amcnamara/research-complexity/blob/cbf6506143530cb9c7d5157969d540ef378ec9d1/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-profile/layers.md#one-circuit-for-both-endpoint-tests). The remaining issue is to pay for **both other branches at the same graph order**.

## Small pieces of the majority tree

For each increasing piece, acceptance can be witnessed by a Boolean string making a specified verifier circuit accept. The verifier itself may be signed. For a seed at [Kardeş v1, p. 6](https://arxiv.org/pdf/2612.00464v1#page=6) the coefficients of the permitted polynomial witness the image condition. Field operations and equality have polynomial-size tables in $`m_0`$. There are fewer than $`m_0`$ evaluation points and coefficients. The verifier checks the coefficient range, all evaluations, presence on the asserted input and the required count of distinct images by equality and count gates at polynomial size in $`m_0`$. Invalid certificates give zero. For a tree of seeds use separate certificates and combine their verified bits by the given increasing majorities. Each asserted seed bit is bounded above by its true value, and all true values can be attained together. This establishes a polynomial **relation** bound per seed without assuming a small deterministic decision circuit for a seed.

For such a piece use [the record placement](https://github.com/amcnamara/research-complexity/blob/431647dec11bdb30d7b8823c15a903dfa3833dff/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-layers/review.md#an-independent-restriction) with this modification. Represent a proposed subword $`y\le x`$ by free value choices in one part per input. Give the existential bits free value choices too. A gate part has at most four records of consistent input and output values. Constants have fixed records. Require the output high by an extra singleton requesting its value. Across parts require consistency on all named wires. Add an anchor adjacent to every record except that its edge to the record assigning one to input $i$ carries $`x_i`$. **No** variable edge is charged for an existential bit. There is one variable edge even for an unused input.

A transversal is precisely an accepting record for some $`y\le x`$ with some certificate, by gate order. It exists exactly at a yes input, by monotonicity and the option $`y=x`$. With $p$ parts on at most $`v/4`$ vertices, adjoin a joined clique of size $`B-p`$ and isolate all remaining vertices. A clique of size $B$ needs every part. The resulting graph has weight $`C+|x|`$ with $C$ fixed. This construction uses existence of mutually consistent records only.

Fix a polynomial $`W=W(m_0)`$ bounding the vertex allowance per seed including its inputs, verifier, certificates, a majority, and constant overhead. Choose it large enough that any full recursive subtree of $s$ seeds uses at most $`Ws`$ vertices. Split each branch at the largest recursive height whose subtrees have at most $`v/(4W)`$ seeds. A subtree there has $`\Theta(v/W)`$ seeds since adjacent counts obey $`s'=2s+1`$. For all large lengths the original branch is larger. Use such subtrees as pieces and use every remaining fresh seed as a separate piece. There are fewer upper fresh seeds than bottom subtrees per branch, by the binary tree count. Including the identity placement of the native graph with $`C=0`$, the total number $`b_*`$ of pieces satisfies

```math
b_*=O(1+nW/(m_0 v))=O(\sqrt n\,\mathrm{polylog}(n)). \qquad (7)
```

## One shifted prefix per piece

Let (5) cost $S$. For a desired K3 band starting at $a$ and a piece with actual block weight $k$, let $t$ count **all other original inputs**, including every ignored bit. Feed that piece's graph and a prefix of length

```math
j=\min(D,\max(0,t+P-a-C))
```

to a copy of $R$. Prefix bit $i$ is the threshold $`[t+P\ge a+C+i]`$. On the requested band,

```math
P\le (C+k)+(t+P-a-C)\le P+g-1 .
```

Since $`0\le C+k\le Q\le P`$ and $`P+g-1\le D`$, no clipping occurs there. Every copy answers correctly, and the remaining positive majorities give 3. In particular the count adjustment depends on other raw inputs even if a piece is a single seed. No knowledge of their answers is needed.

Compute all thresholds of the other inputs for each piece by a positive bitonic sort at $`O(n\log^2(n+2))`$ cost. See [the sorting account](https://github.com/amcnamara/research-complexity/blob/cadc70ac4be213ecc789aabcdf39ca8b27cbf729/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-splice/review.md#recovering-every-seed-at-the-final-address). For bits one can pad to a power of two and recursively sort halves in opposite directions. The merge starts with circularly consecutive ones. Taking max and min across opposite positions makes one half constant and leaves circularly consecutive ones on the other. Merge both halves recursively. Thus a merge takes logarithmically many rounds of linear size, using OR and AND. All thresholds may be shared across starts by changing wires only. The signed selector on positive weights gives

```math
\begin{aligned}
K&=\lceil n/g\rceil,\qquad q=\lceil\log_2 K\rceil,\qquad T_*=2^q,\\[0pt]
S_{\rm union}&\le K b_* S+O(K b_*+ b_* n\log^2(n+2)),\\[0pt]
S_{\rm total}&\le S_{\rm union}+n(n-1)+4(T_*-1-q)+3K-2+q.
\end{aligned}\qquad (8)
```

Here $q$ NOTs are included. The [interval price (1)](https://github.com/amcnamara/research-complexity/blob/cbf6506143530cb9c7d5157969d540ef378ec9d1/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-profile/profile.md#cost-model-and-exact-selector) treats zero separately, where K3 is zero. With $`S\le n^E`$ for $`E\ge0`$, for example, degree $`\lceil E\rceil+2`$ eventually pays the entire bill. If starting from the separate circuits in 2, first insert (6) into this charge. The native graph selector alone uses $`\lceil Q/g\rceil`$ intervals and can use the copies in 2 with the same selector formula at length $Q$. A growing $g$ gives a growing additive saving under the indicated additional positive premise. Meeting any specified integer budget still requires comparing the actual $K$ and total degree there.

## Scope and scale

The quantifier in (5) differs from knowing a small positive answer at a single native start. The latter supplies no variable prefix interface by this argument. At the level of families, for diverging $g$ or a fixed positive multiple of $`\log n`$, 4 also has the [universal consequence](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md#consequences-with-one-size-degree) with [the reviewed schedule](https://github.com/amcnamara/research-complexity/blob/431647dec11bdb30d7b8823c15a903dfa3833dff/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-layers/review.md#equivalence-at-both-scales). Take length $`n=8(640M)^2`$ for a multiple of four $M$. This gives a common positive middle width at the corresponding scale for every increasing $M$-bit function of ordinary size at most $M$. In reverse, with the assumed ordinary polynomial size of K3, that universal premise suffices by padding to a polynomial multiple-of-four length. This last comparison changes lengths. The finite implication (5) to (8) does not.

Under the separate [sparse matching premise (4)](https://github.com/amcnamara/research-complexity/blob/b03f74276f81e6e1d1985d2787419d966db3a1df/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/caps.md#external-inputs) with exponent $`\lambda\gt0`$, an exterior answer costing $`S\le n^E`$ in (5) already forces

```math
g\le (3E/\lambda)\log_2 n+O(1). \qquad (9)
```

Indeed pin the prefix to take a middle-third native band of $`\min(g,\lfloor Q/4\rfloor)`$ weights, truncating if necessary. Apply [the native cap (6)](https://github.com/amcnamara/research-complexity/blob/b03f74276f81e6e1d1985d2787419d966db3a1df/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/caps.md#putting-the-control-inside-both-targets) at the actual price $`n^E`$. The embedded side length is first $`O_E(\log n)`$, so its quadratic count gates are negligible for $`E\gt0`$. The truncation is therefore inactive eventually. For bounded cost one can directly compare an exponential lower bound to the constant plus a quadratic in the embedded side, giving a bounded side. In particular this uses the degree **before** the replication in (8). It leaves a diverging width below this cap undecided.

## Checks

[Lift.lean](Lift.lean) checks the live-index test, the offset calculation including clipping and the use of a witness on a subword. Lean 4.19.0 with trust zero uses only subsets of `propext`, `Classical.choice` and `Quot.sound`. [lift.py](lift.py) checked 88,560 indexed outputs with varying off-band values, 3,012,135 block shifts and 16,206 prefix pins. The certificate circuits, their placement, asymptotics and selector composition are hand arguments.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-exterior
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Lift.lean")
python3 -B "$dir/lift.py"
node graph/github_math.cjs "$dir/lift.md"
```
