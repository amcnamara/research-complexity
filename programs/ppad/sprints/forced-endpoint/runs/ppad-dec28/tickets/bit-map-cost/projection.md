# A circuit-value restriction of the forced bit at locality two

**Claim for lift.** On a subcube of wiring names the common endpoint colour is parity on a constant fraction of **all** printed bits. More generally, fixing constants in the description leaves an ordered circuit-value problem, with *each* source bit in exactly one remaining position. The graph has one path and isolated vertices. This gives a size-preserving restriction for arbitrary separator circuits and a tight order of growth for deterministic bit probes. The source problem itself takes polynomial time.

Use the [mutual-edge convention](../../../../../../CONTROL.md) at revision `42aa24a52fe90123a9fdf7eb7d71019900045588`. A bit probe reads one position of the complete string. Algorithms may choose positions adaptively. Computation between reads is free in that model. Charge preprocessing that observes the input, allow arbitrary length-dependent decisions, use no randomness and require zero error on the promise. In the circuit comparison count physical gates with unrestricted sharing and free constants. No gate is charged twice for reuse.

## Printed map

Let $`n=2^k`$ with $`k\ge 0`$. Source record $i$, for $`1\le i\le n`$, contains two $k$-bit names $`l_i,r_i\lt i`$ and four bits of a table $`h_i`$ in lexicographic order. Use a fixed zero $`Y_0`$ and define

```math
Y_i=h_i(Y_{l_i},Y_{r_i}).
```

The required answer is $`Y_n`$. Names may coincide. There is no promise on the table entries. The source length is $L=n(2k+4)$. Use the following target widths and print the successor records followed by the predecessor records. Each has two distinct zero-based names in argument order, then four bits. Unused arguments have fixed padding names. Length determines the parameters in each family. An extra fixed header would just add constants.

```math
d=4n+1,\qquad m=11n+2,\qquad w=\lceil\log_2 m\rceil=k+4,\qquad
N=2m(2w+4).
```

There are $d$ clock bits $`a_1,\ldots,a_d`$, one register $`y_0`$, and seven registers $`u_i,v_i,b_i^0,b_i^1,e_i^0,e_i^1,y_i`$ per gate. Put $`y_n`$ in position zero and $`y_j`$ in position $n+j$ for $`0\le j\lt n`$. Place clocks in order in the first spare positions, then the six remaining registers per gate in the listed order.

In $S$, shift the clock right with a leading one. In $P$, write $`a_j\land a_{j+1}`$ at position $j$ of the clock with $`a_{d+1}=0`$. Set $`S_{y_0}=0`$ and assign that register time one. For each data register $z$ with time $`\tau`$, set $`P_z=a_{\tau+1}\land z`$. The successor rules are

```math
\begin{array}{c|c|l}
z & \tau & S_z \\[0pt]
u_i,v_i &4i-2 & a_{4i-3}\land y_{l_i},\quad a_{4i-3}\land y_{r_i}\\[0pt]
b_i^c &4i-1 & a_{4i-2}\land h_i(c,v_i)\quad(c=0,1)\\[0pt]
e_i^c &4i & b_i^c\land [u_i=c]\\[0pt]
y_i &4i+1 & e_i^0\lor e_i^1 .
\end{array}
```

In particular, the two rows for $`b_i^c`$ each print two zeros followed by two independent source bits. The only variable names are the second names in the first row. Each is a fixed prefix followed by the original $k$ bits, since $n+j$ concatenates a one and $j$ in $k$ bits. Every other printed position is fixed. This also works with sorted names by swapping arguments and transposing tables when necessary, since each clock name is outside the entire variable block. Here the stated widths use argument order.

## No other edges

Write $`C_t`$ for the state with $t$ leading clock ones and all later clock bits zero, $`0\le t\le d`$. Each register contains zero before its time and its final value thereafter. The final values are the two addressed gate values for $`u_i,v_i`$, then $`h_i(c,Y_{r_i})`$, then that row value masked by $`[Y_{l_i}=c]`$, then $`Y_i`$. The zero register stays zero.

For $`t\lt d`$, $`S(C_t)=C_{t+1}`$. At the first two steps per gate the clock explicitly suppresses premature output. At the last two steps the preceding row values or masked terms are zero until needed. Every argument needed when a register activates was ready at the preceding tick, including when a gate reads the immediately preceding gate or the zero register. For $`1\le t\le d`$, $`P(C_t)=C_{t-1}`$. Also $`P(C_0)=C_0=0^m`$.

For the converse take *any* mutual pair $`U\to V`$. In $`V=S(P(V))`$ the first clock bit is one, and each subsequent clock bit equals itself AND its left neighbour. Thus the clock of $V$ has exactly $t$ leading ones for some $`1\le t\le d`$, and that of $U$ has $t-1$. Induct on activation time. Given the correct earlier data in $V$, the masks give the correct earlier data in $U$. The successor rule therefore forces the current data in $V$, regardless of later data or data at the same time. Hence $`V=C_t`$ and $`U=C_{t-1}`$. This also excludes an outgoing edge at $`C_d`$ even if the successor proposal there repeats the state. The only answer is $`C_d`$ with first bit $`Y_n`$. Constant last tables realize both colours.

## Pullback and a matching family

For any full-promise separator, fix the constant positions and relabel the others by the source bits. On valid sources this is exact. No check of the source promise or off-promise answer is used. Thus at these lengths every separator with $q$ probes, or size $s$ and depth $D$, yields a source tree with at most $q$ probes, or a source circuit with at most $s$ gates at depth at most $D$ over the same basis. This direction also preserves formulas. Input gates, if counted, can only decrease after restriction and identification of constants under the same convention.

The address list is computable from the length with $`O(\log N)`$ work bits, using counters for records and offsets. Even a sequential transducer can scan the entire source for each output bit in $`O(N^2\log N)`$ bit steps. With random bit access, simple arithmetic on $`O(\log N)`$-bit indices gives $`O(\log^2 N)`$ bit operations per simulated read and no extra input probes. These uniform implementations require no answer advice. One can instead materialize all $N$ bits before a run of time $T(N)$, paying the transducer time and $N$ extra storage bits as well as the original run. Uniformity of a family of restricted circuits requires a uniform original generator and layout. None is inferred from nonuniform size.

Take $n=2r$, $`r=2^p\ge2`$. Set $`Y_j`$ for $`0\le j\lt r`$ to the parity of the $p$-bit index $j$ by constant tables and set $`Y_r=0`$. For $`1\le i\le r`$, use XOR gates with names $r+i-1$ and $`x_i`$, where $`x_i`$ is an arbitrary $p$-bit word padded with a high zero. All auxiliary names in constant rows are fixed. This gives

```math
Y_{2r}=\bigoplus_{i=1}^r \mathrm{parity}(x_i),
\qquad B=rp,\qquad N=2(22r+2)(2p+14).
```

Each of the $`B=\Theta(N)`$ variable wiring bits occurs once. Flipping any one stays in the promise and changes the colour. An exact deterministic tree must read **all** these bits on **every** such input, since a missing bit gives the same transcript and the opposite answer. Reading the $B$ bits suffices on this image. On the full promise, $N$ probes always suffice as a query bound. For fan-in two circuits the output cone needs at least $B-1$ gates by connectedness. These bounds concern an infinite sequence of complete printed lengths. They do not exclude even linear size on this family.

## A one-bit leak and the quantifier that repairs it

Change only the first name in the constant zero row for $`P_{a_d}`$ from zero to $`h\in\{0,1\}`$, keeping its second name two. This changes at most one printed bit. Both maps on **all** vertices are identical for either choice. On the smaller image where the encoder promises $`h=Y_n`$, one probe suffices. Producing that bit from the parity source costs exactly $B$ probes. Even with $j$ distinct source probes in preprocessing, the remaining cost of answering this request on that transcript is at least $B-j$. The encoder bears the entire probe cost of the answer.

In general, for a fixed-length map, let $`A_z`$ be known sets of source coordinates determining each printed bit $z$, with all bit rules public. A tree reading positions $Q(x)$ on input image $x$ can be simulated by requesting their supports when needed and caching the replies. Include any input preprocessing reads $`A_0`$ separately, using the union

```math
\left| A_0\cup\bigcup_{z\in Q(x)} A_z \right|
\le \min\left\{L,\ |A_0|+\sum_{z\in Q(x)}|A_z|\right\}.
```

The bound holds pathwise even when the sets overlap. Its worst-case value upper bounds the source decision-tree complexity. Including a hint with full support can exhaust this guarantee. A variable length would itself have to be supplied at its source cost.

For a **full-promise** separator, fix the helper independently to zero to recover the original pullback. More strongly, at any input with the truthful hint, flip one underlying wiring bit and leave the hint unchanged. That description still has the opposite promised colour. Thus the $B$-probe requirement holds even on the hinted image when the tree is correct on the full domain. One cannot infer a bound for image-only trees from this repair. Conversely, a syntactic leak on one chosen map does not refute a reduction using a different representative.

## Component tests at the same locality

These variations test the promise boundary. Append one clock tick and a new **first** bit $c$. Use the old activation times, extending the predecessor masks to the new clock. A tag of $`j\ge1`$ bits $z$ is copied by $S$ and updated in $P$ by $`z_i\land z_{i-1}`$ with $`z_0=1`$. Mutuality forces a fixed prefix of ones. Put $`g=p_0\land z_1`$ for a *fixed* bit $`p_0`$ so $g$ is a constant or one projection. Set $`S_c=g\lor y_n`$ and $`P_c=g`$. There is one path for each of the $j+1$ permitted tags. Indeed before the last tick the previous $`y_n`$ is zero, so $c=g$ until the last tick and $`c=g\lor Y_n`$ there. Every nonzero tag contributes two endpoints, the zero tag contributes the distinguished source and its sink. Choosing $`p_0=Y_n`$ as a **case test** gives $2j+1$ answers of one colour. The other choice produces a mixed instance. Computing that case selection is not part of the projection.

To add disjoint cycles, copy a switch $q$ in both maps, set $`S_{a_1}=\neg q`$, and give both maps the rules $`f'=q\land\neg f`$ and $`w_i'=q\land w_i`$ on a fresh bit $f$ and $l$ free bits. At $q=0$ these bits must vanish on any edge. At $q=1$ the first clock bit and hence the entire clock must vanish on an incoming target. The masks and successor rules then force all original data to zero, and $c=g$. Each legal tag and free word gives one two-cycle. No new endpoint arises. Including the extra clock tick, the new width is $m'=m+j+l+4$ and the printed length is $`2m'(2\lceil\log_2 m'\rceil+4)`$. All updates still have at most two inputs. With $j,l=O(n)$ the layouts can keep an aligned block of names for $`y_0,\ldots,y_{n-1}`$ and the same asymptotic cost.

## Evidence and comparison

* [Path.lean](Path.lean) proves `ForcedPath.Schedule.edges` for arbitrary data satisfying `Stratified`, with positive clock length. For the instance above give the zero register time one and value zero, so it precedes even the first input copies. The gate-by-gate verification of the hypothesis, printed map, costs and padding are handwritten. From `lean/` run `lean ../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-map-cost/Path.lean` with the pinned Lean 4.19.0. The reported axioms are `propext`, `Classical.choice` and `Quot.sound`.
* Run `python3 -B replay.py` here. The finite check decodes the unpadded projection, accounts for all incoming targets over 16 one-gate tables and 131,072 vertices, checks the single name change in a constant row, and tests the paths, sampled perturbations and all 2,056 directed single-bit changes on the 4 and 256 parity words for $r=2,4$. This is an author check.
* [Ladner, SIGACT News 1975](https://doi.org/10.1145/990518.990519) is the classical circuit-value comparison. The source here has prescribed order, two names per gate and a full truth table. Ordinary ordered circuits can be padded to a power of two with output copies. No completeness result is needed. [Montanaro, Theorem 2](https://arxiv.org/pdf/1302.4207) treats weighted decision-tree composition on independent input blocks. The support bound above uses only simulation and makes no optimality claim for overlapping inputs.
* [Liao, Sotiraki and Zampetakis, v1, 8 December 2026, Definition 3.7 and Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=11) concern exact search at constant locality. [Lee, 16 December 2026, Lemma 3.4 and Theorem 4.1, pp. 10–12](https://zenodo.org/records/25293698/files/Main.pdf#page=10) already uses topological re-evaluation for exact search at locality two. That preprint describes a quadratic width bound for an arbitrary input pair and computes a trace at zero in preprocessing. Here the single path encodes ordered circuit value with no trace computed during the projection. The positive restriction and its length accounting are the proposed contributions. Neither preprint is a premise.
* Search on 29 December UTC included the programs and historical indexes (historical snapshot flagged stale), semantic papers and full text, and the academic graph with arXiv updates through 25 December 2026, S2AG CS through 10 November and Crossref-to-arXiv July 2026. Searched exact EOL, wiring, parity, circuit value and decision-tree composition. Checked citation and reference coverage for arXiv 2612.13413 and 1302.4207 and the Ladner, Montanaro and Lee DOIs. The graph did not resolve a citation neighbourhood for Lee, the December arXiv item or Montanaro's journal DOI. Lee's text was available in the local DOI cache. Later versions and priority remain open. No independent review is claimed.

The first missing step for a time separation is a source lower bound strong enough to survive unrestricted computation and a full read. Bit queries alone are capped by the input length. The projection gives no such bound.
