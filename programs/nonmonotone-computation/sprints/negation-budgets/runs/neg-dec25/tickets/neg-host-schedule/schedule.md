# Uniform circuits at the prescribed quadratic budget

Fix the following functions of the **final** input length $N$ before making any graph or circuit choice. All logarithms are base two unless a base is shown.

```math
L=\lfloor\log_2 N\rfloor,\quad
p=d=\lfloor\log_2 L\rfloor=\lfloor\log_2\log_2 N\rfloor,\quad
K=2^p .
```

**Claim for `reuse`.** There is a single explicit increasing language in P, essential in all $N$ inputs, with a logspace transducer producing its exact source DAG from $`1^N`$. For all sufficiently large $N$ the source uses $p+d=2p$ NOTs and at most $`N^2`$ gates. For the same function on the very same $N$ bits, let $u$ be minimum size at most $p$ NOTs. Then at **every sufficiently large length**

```math
\log_N u
=\Theta\!\left(\frac{K}{p+1}\right)
=\Theta\!\left(\frac{\log N}{\log\log N}\right).
\qquad (1)
```

Use one output, binary AND and OR, paid unary NOTs including on inputs, free wires, arbitrary depth and fan-out. The source count even includes two constant gates. Targets may redesign every gate and share arbitrarily. Equation (1) holds for deterministic exact targets. It also holds separately for finite input-independent distributions with success at least $2/3$ on each input, counting the worst-case size and NOT cap per draw. This stronger lower bound requires only **exact** monotone hardness of one component. The upper bound is deterministic with zero NOTs.

## The language

At $N=1$ or $`p\lt10`$ take AND of all input bits, using $N-1$ gates. Assign the empty string value one separately. For $`p\ge10`$, define the integers

```math
D=\left\lfloor\frac{L}{8(p+1)}\right\rfloor,\qquad
B=2^{2p}=K^2,\qquad T=6(K-1)+1,\qquad
e=\left\lfloor\frac{BD-1}{T}\right\rfloor,\qquad M=Te .
\qquad (2)
```

Use $T$ copies of the [explicit seed graph](host.md) on $e$ edge bits each. Add $N-M$ fresh isolated pairs after the copies. Every edge gets its own bit. The single predicate on the resulting graph is EVEN, meaning that all connected components of the spanning subgraph of high edges have even order. Equivalently the answer is the AND of EVEN on the $T$ seeds and **all** fresh bits. Every edge belongs to a perfect matching. On that matching deleting this edge leaves two isolated vertices, giving an essential witness even for every padding bit.

The parameters are computed with bit lengths and integer division. Here $`K\le L\lt2K`$, $`D\ge1`$, $`M+1\le BD`$ and $`e\ge1`$. For positivity use $`B\ge T+1`$ in this range. Also $`D=\Theta(L/(p+1))`$, $`e=\Theta(KL/(p+1))`$ and $`M=O(L^3)`$. The graph is constructed by [palette.py](palette.py) and `graph` in [source.py](source.py). A polynomial-time decider can simply form the graph and count component parities by traversal. This already gives language uniformity. The construction below supplies a uniform generator for the specific charged source circuits.

## Upper bound with a single weight partition

Let $f$ be EVEN on the first $M$ bits jointly. Keep all fresh bits out of the weight computation. Group the $M+1$ weights into $B$ consecutive intervals $[jD,(j+1)D)$, $`0\le j\lt B`$, allowing a truncated last interval and empty intervals. There is no binomial search for the support and no merger of separate scores for the $T$ components.

### Signed evaluation

Write $V$ for the number of vertices in the core graph on both shores, so $`V\le2M`$. Construct a monotone DAG $P(x,y)$ in two banks of $M$ variables such that $`P(x,\neg x)=f(x)`$. With consistent signs compute reflexive reachability by Floyd–Warshall on the selected undirected graph. Initial pairs are $(1,0)$ on the diagonal, $(0,1)$ on nonedges and $`(x_i,y_i)`$ in both directions of edge $i$. Each update forms both signs of a disjunction of the previous value and a conjunction, using four binary gates. Compute both parity bits of each final row with six gates per entry, using the two conjunctions and a disjunction for each sign of XOR. Conjoin the even bits of all rows starting from one. A row counts precisely its own component. The signed DAG uses $`4V^3+6V^2+V`$ gates and **no** NOTs. Its extension on inconsistent pairs is monotone in both banks, which suffices below.

### Positive interval circuits

Use [Kardeş v1, Lemma 5.1, p. 10](https://arxiv.org/pdf/2612.00464v1#page=10) in a fixed rectangular implementation. Let $`W_b(x)`$ denote $`[|x|\ge b]`$, using the evident constants for out-of-range cuts. For a lower endpoint $a$ and width $r$ define

```math
F_{a,r}(x)=W_{a+r}(x)\lor(W_a(x)\land f(x)).
```

At $r=0$ this is just $`W_a`$. For $`r\gt0`$ replace the second input bank to $P$ by

```math
H_i(x)=F_{a,r-1}(x^{i\gets0}),
```

then use $P(x,H(x))$ in place of $f(x)$ in the display. The two exterior regions are decided by the thresholds. On the interval, if $f(x)=1$, then every zero position gives $`H_i=1`$. Thus $`H\ge\neg x`$ and monotonicity of $P$ gives one. If $f(x)=0$, clearing a one keeps $f$ false and brings the weight strictly below $a+r-1$. Every one position gives $`H_i=0`$, so $`H\le\neg x`$ and $P$ gives zero. This argument works when a position was already cleared. Use the complete $M$-ary tree of depth $D$ for each lower endpoint $jD$, including repeated choices.

Each node reads the original input with every path position set to zero. Use a threshold table on these $M$ inputs. For prefix length $i+1$ and cut $k$ form the OR of the old cut $k$ with the new input AND the old cut $k-1$. Store all $M$ positive cuts for every positive prefix in $`2M^2`$ gates, using constants at the boundaries. A leaf adds one OR with zero to give a regular output position. An internal node costs the table, the signed DAG above and two final gates. Thus the exact node and tree costs in [source.py](source.py) are

```math
C_0=2M^2+1,\qquad C_1=2M^2+4V^3+6V^2+V+2,\qquad
C=M^D C_0+C_1\sum_{j=0}^{D-1}M^j .
```

### Paying for the NOTs

One extra table computes weight cuts on the entire core. Initially only the empty prefix is active. In round $`t=0,\ldots,2p-1`$, set $`\delta=2^{2p-t-1}D`$. For the $`2^t`$ current prefix indicators $`A_i`$, compute the **one** wire

```math
b_t=\bigvee_{i=0}^{2^t-1}\left(A_i\land W_{(2i+1)\delta}\right).
```

Charge one NOT on that wire. Children $2i,2i+1$ get $`A_i\land\neg b_t`$ and $`A_i\land b_t`$, respectively. When prefix $i$ alone is active the current interval starts at $`2i\delta`$ and has width $`2\delta`$. The comparison selects exactly the half containing the weight. Thus the last indicators select $`j=\lfloor |x|/D\rfloor`$ uniquely. OR the $B$ conjunctions of interval indicators and their positive root outputs. Finally conjoin the $N-M$ fresh inputs.

Starting ORs at zero, each round uses $`4\cdot2^t+1`$ gates. The total cost including constants is

```math
2+BC+2M^2+4(B-1)+2p+2B+(N-M).
\qquad (3)
```

Only the $2p$ common answer wires are complemented. The count before the last $N-M$ gates is at most

```math
2^{16}(M+1)^4 B^2 (M+1)^D .
\qquad (4)
```

Indeed each node costs at most $`128(M+1)^3`$, the node count per tree is at most $`(M+1)^D`$ by binomial expansion, and $`2p\le B`$. From $`p\ge10`$ we have $`32(p+1)\le 2^p\le L`$. Also $`M+1\le BD\le2^{3(p+1)}`$ and $`8(p+1)D\le L`$. The log of (4) is bounded by

```math
16+12(p+1)+4p+3(p+1)D\le L .
```

Thus the whole source uses at most $`2N\le N^2`$ gates. The exponent two is fixed from the outset.

### The uniform transducer

Use the precise record order of [source.py](source.py). Inputs have addresses $`0,\ldots,N-1`$. Emit the shared zero and one, then the $B$ trees in order, the common weight table, the comparison rounds, the root multiplexer and the padding ANDs. Address the trees by their common size $C$. In a tree emit depths $`D,D-1,\ldots,0`$, each in increasing order of the path code. At depth $j$ a path is exactly $j$ digits in base $M$, including leading zeros. The input wire for coordinate $i$ is zero if a scan finds $i$ in these digits. Otherwise it keeps its original address. At a node of code $v$, child $i$ has code $Mv+i$ at the preceding emitted level. If that level starts at address $g$ with stride $c'$, its output is at $g+(Mv+i+1)c'-1$. Thus children are never stored on a recursion stack. Only the possibly cleared input and this child address are needed when the signed reachability circuit requests both signs of edge $i$.

The rectangular arrays for thresholds, reachability and parity have fixed strides. Re-enumerate edges to find an initial matrix entry. No circuit or adjacency array is stored. Keep the starting addresses of the current and preceding levels and a constant number of counters. Even the longest path code uses at most $`D\log_2(M+1)=O(\log N)`$ bits. The arithmetic in (2)–(4), including powers by repeated multiplication, has this same bit bound. The number of emitted records is linear and each replay of the core graph and each address calculation takes polynomial time. This gives a deterministic logspace generator from unary length, including the NOT gate list. The implementation can also take a numerical length directly.

## Lower bound against redesign

Let $s,h$ be the fixed pair in [the host proof](host.md#why-a-hard-block-is-present-at-every-large-length). Inside each of the $T$ copies keep only that pair's block, letting its $a$ edge inputs vary independently and fixing all other edges of the $N$-bit graph to one. Put $`v=z^2=\Theta(e)`$ for its torus area and write $g$ for EVEN on this block. Every fixed component accepts. The resulting function is the AND of $T$ disjoint copies of $g$ on $Ta$ bits, $g$ accepts all ones and

```math
2^{2v}\lt a+k+2
```

for every exact positive test of size $k$ for $g$. The same restriction works for all draws. This is a projection of the language, with no assumption on how any receiver computes it.

Suppose a receiver has at most $u$ gates and $p$ NOTs per outcome. Use the deliberately enlarged size bound $U=u+N$ and write $`J=\lceil\log_2(U+2)\rceil`$. By the [pinned finite AND theorem](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/AndTransfer.lean#L116-L142), a pointwise successful law forces an exact monotone test of size at most

```math
R=b(U+2+p+1)+40(b+1)^3+6,\qquad b=1024(Ta+1)2^p .
```

Otherwise there could be at most $`6(2^p-1)`$ factors, one short. This price includes two shared constants for restricting the receiver. Since $`2^p\le T\le Ta\le N`$ and $`N\le12U+6`$, the [finite vote price](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/Stock.lean#L37-L104) gives $`a+R+2\le 2^{128J}`$. Thus $`v\lt64J`$. In particular $`\log_2(u+N+2)=\Omega(e)`$. As $`e/L\to\infty`$, the additive $N+2$ can be discarded for large $N$, giving $`\log_2 u=\Omega(e)`$.

For the reverse bound a positive DNF for one whole $e$-bit seed costs $`O((e+1)2^e)`$ gates by enumerating its accepting edge sets and using monotonicity. Conjoin $T$ such circuits and the $N-M$ remaining bits. The log size is $`O(e+\log N)=O(e)`$, even with zero NOTs. Dividing by $`\log_2 N`$ proves (1). In fact every target cap from zero through $p$ has this same order of log size.

## Verification boundary

* [Universal.lean](Universal.lean) and [the host checks](host.md#checks) establish the role of the earlier external sparse theorem and the explicit graph data.
* [Clip.lean](Clip.lean) proves `selected` for the complete repeated-erasure recursion under the signed evaluation and monotonicity hypotheses. It also proves `address` for the shared binary comparisons, including empty terminal intervals.
* [Budget.lean](Budget.lean) proves `source_price` from the integer schedule and (4), including $N-M$ fresh gates, and `target_price` from a hard projected AND and the pointwise circuit specification. The signed circuit, port coverage, source serialization, cost (3) and its majorization by (4), uniformity and asymptotics are hand arguments. There is no claimed formal correspondence between Lean and the Python stream.
* [check_source.py](check_source.py) verified 429,987 actual gate records and 504 truth-table rows, including every clip root, the address bits, wire order and final output. These are miniature parameters with both the real initial blocks and injected small test graphs for nontrivial component structure. It also checked nine initial lengths and used exact integer counts at 80 actual schedule lengths near changes of the logarithms, without trying to emit those enormous streams. These tests give no independent evidence for separation at the unknown onset.

From this directory run

```sh
python3 -B check_palette.py
python3 -B check_source.py
printf '111111\n' | python3 -B source.py - --emit gates
python3 -B source.py "$(python3 -c 'print(2**1024)')"
```

The last command reports the plan and exact price. Use `--emit graph` or `--emit gates` to stream indexed records, with `-` for unary length on standard input. In the initial case $N=1$ the sole input is the output without a gate. Larger circuits use the last gate.

For Lean use the [same scratch setup](host.md#checks). Starting in this ticket directory with the environment variables set, run

```sh
src="$PWD"
work=$(mktemp -d)
base=bf6b132256758aaf731d17ec3d3ff73bc102461d
stock=9534a85d2038bda605f03e82ecfe7a342c7d805b
for mod in Slots AndTransfer; do
  git show "$base:./../neg-host/$mod.lean" > "$work/$mod.lean" || exit 1
done
git show "$stock:./../neg-host-induced/Stock.lean" > "$work/Stock.lean" || exit 1
cd "$scratch/frontier"
lake env lean "$src/Clip.lean" || exit 1
for mod in Slots AndTransfer Stock; do
  LEAN_PATH="$work" lake env lean -R "$work" -o "$work/$mod.olean" "$work/$mod.lean" || exit 1
done
LEAN_PATH="$work" lake env lean "$src/Budget.lean"
```

These checks passed with Lean 4.38.0-rc2. The printed axioms for each new theorem were `propext`, `Classical.choice` and `Quot.sound`.
