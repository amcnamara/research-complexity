# How many NOT gates can lie on one path?

**Supervisor calculation, 27 December 2026.** Use [the two closures](../../../CONTROL.md) with $v$ vertices, $`P=\sum_w 2^{d_w}`$ ports and $s$ physical gates. The number of NOT gates **in series** matters even with unrestricted AND and OR depth, reuse and arbitrarily large input cones. For fixed positive integer $d$, the candidate polynomial-size tradeoff on any bounded-degree expander family is

```math
\Omega_{d,\alpha,\Delta,a}\left((P/\log_2^2 P)^{1/d}\right)
\ \le\ k_{\mathrm{needed}}\ \le\ O_d(P^{1/d}).
```

For the displayed two-sided bound take $a$ large enough to include the polynomial construction below and minimize the number of NOTs at that size cap. A path may meet at most $d$ unary NOTs, including input negations. The lower bound applies to every deterministic exact separator of size at most $`P^a`$ for any fixed $a\gt0$. It assumes the external degree, lifting and minor statements in [the packing proof](packing.md). The upper bound allows some fixed polynomial size and uses no hardness assumption. Thus the power of $P$ agrees, with a remaining logarithmic gap. No statement on priority or independent verification.

## Count changes of the NOT outputs

Forget gates outside the output cone. Make a directed graph on the remaining NOT gates. Draw one arc $`j\to i`$ when a wire path from the output of $j$ to the input of $i$ meets no intervening NOT, even if there are multiple such paths. Let $Q$ be one plus the number of nonempty directed paths in this graph, including single vertices. For NOT layers of sizes $`h_1,\ldots,h_d`$ with all arcs forward, put

```math
R=\prod_{i=1}^d(1+h_i),\qquad
Q\le R\le (1+k/d)^d,\qquad k=\sum_i h_i.
```

The first inequality records one chosen gate or none per layer. The second is arithmetic-geometric mean. Layering by the longest NOT path ending at a gate suffices. These are bounds on changes of values. The cost of the circuit continues to count a shared gate once.

On any increasing chain of port words let $`f_i`$ count falls of NOT output $i$. Between successive falls the bit must rise. For a rise its producer must fall, requiring a fall on some direct NOT predecessor since all other inputs increase. The intervening intervals are disjoint. Thus

```math
f_i\le 1+\sum_{j\to i} f_j.
```

The same recursion with equality counts directed paths ending at $i$. At any step that changes the NOT word, the first changed bit in topological order falls. Hence there are at most $`Q-1`$ such steps. Equivalently, fix earlier layers on each constant interval. Then the next layer can only fall bit by bit and splits that interval into at most one more piece than its width.

## Why a chain suffices on this partial promise

Use $Q$ disjoint connected blocks in [the saved-row construction](packing.md#a-sequence-of-legal-restrictions). Initialize the comparison word to the NOT outputs on the all-one input. At each step **both** images lie beneath the previously saved positive, starting at the all-one word. Indeed the older blocks have the same saved tuple indicators, while the as-yet unused blocks were previously saturated. All new NOT words are therefore lexicographically at least the saved word. If some new positive changes the word, save it. This is a descending chain of legal positives. Its reversal is an increasing chain, so at most $`Q-1`$ saves are possible.

At a successful step every positive agrees with the saved NOT word. Cut all NOTs to those constants. Conjoin the resulting output with the cut producer of each NOT whose saved output is zero **and which feeds some later NOT**. Every positive passes. For a negative input below the saved positive, if these tests pass, all nonterminal NOTs have their saved values by topological induction. A saved one cannot fall with predecessors fixed. A saved zero was tested. Terminal NOTs may rise, so replacing them by the saved bits can only decrease the true output. This proves rejection. With $B$ original binary gates this costs at most $`B+\#\{\text{nonterminal NOTs}\}\le s`$. Repeated use of the same tested signal adds no gate. In particular a single parallel layer needs no extra binary gates.

For comparison, the original packing proof counted all possible words. The chain here is only on legal positive inputs. The one-sided conjunction overlaps a test independently proposed by CHECK. SUPPORT and SYNTH are also studying how often the NOT values can change. The path count and the matching construction below concern a prescribed layer budget. They do not require all words to occur.

Apply the minor calculation with $Q$ guests instead of $`2^k`$. For fixed degree bound $`\Delta`$ and expansion $`\alpha\gt0`$, every odd charge and $`v/(Q\log_2 v)`$ sufficiently large,

```math
\log_2(2s+1)=\Omega_{\alpha,\Delta}\left(\frac{v}{Q\log_2 v}\right).
```

At polynomial size we must have $`Q=\Omega_{\alpha,\Delta,a}(P/\log_2^2 P)`$, also when the ratio is below threshold. This proves the lower bound. As a check, for two layers of width $m$, even complete dependence gives $`Q\le(m+1)^2`$ despite $`2^{2m}`$ possible formal words. A collection of $m$ separate arcs instead gives $`Q=3m+1`$.

## An exact control for the layer budget

Computing the complements of all $P$ independent inputs needs $`R\ge P+1`$. On a chain adding one bit at a time an output falls at every step, which requires a NOT output change. Conversely this condition suffices with polynomially many binary gates. Empty layers may be omitted. Use only the first sufficient prefix of bases $`1+h_i`$ and reduce its last base to the least sufficient integer. Denote the resulting bases by $`b_i`$ and their product by $M$. Then $`P+1\le M\le 2P`$. The preceding product is at most $P$, and rounding the last base adds less than that preceding product to $P+1$.

Write the input weight $W$ in these mixed radices, with most significant digit first, place values $`p_i=\prod_{j\gt i}b_j`$ and digits $`u_i`$. At stage $i$ suppose earlier stages supplied all bits $`[u_j\lt t]`$ for $`1\le t\lt b_j`$. Their sum for digit $j$ is $`b_j-1-u_j`$. Compute each comparison $`[u_i\ge t]`$ positively by the test

```math
W+\sum_{j\lt i}p_j\sum_{\ell=1}^{b_j-1}[u_j\lt\ell]
\ \ge\ \sum_{j\lt i}p_j(b_j-1)+t p_i.
```

The earlier digits cancel and the suffix after $i$ is smaller than $`p_i`$. Negate these comparisons in parallel using $`b_i-1\le h_i`$ NOTs. At the end the weighted sum of all complementary digits is $`M-1-W`$. For port $x$ the sum of all **other** inputs plus this quantity is $`M-1-x`$, so a final positive threshold at $M-1$ gives its complement. Repetition of a wire implements integer weights. Each threshold has at most $`P+M-1`$ terms, and the usual prefix count recurrence computes it with $`O(P^2)`$ binary gates. There are at most $`M-1+P`$ tests, giving $`O(P^3)`$ gates.

Take $`h_i=\lceil(P+1)^{1/d}\rceil-1`$ in each layer. With both polarities available, maintain both outputs of every binary gate by De Morgan's laws and exchange wires at NOTs. This positive simulation after the inverter costs at most twice the original gate count. Apply it to the [polynomial-size total span extension](../../../../shared-computation/runs/lift-dec27/tickets/lift-game/tseitin.md#a-specified-total-extension), which is correct on both closures. The inverter threshold is exact for the vector of complements. An arbitrary separator may need less.

## Evidence and comparison

[Finite replay](layers.py) checks 336 nonzero profiles of up to four layers of widths zero through three. It covers all port counts below each full product, including truncations. The 826,820 cases index the distinguished bit and the total weight. Other bits matter only through their sum. The full-length chain changes at every step.

The chain method is classical [Markov inversion complexity, as presented by Jukna](https://web.vu.lt/mif/s.jukna/boolean/bool-V7.pdf#page=290). Compare the [negation-limited inverter literature](https://epubs.siam.org/doi/10.1137/S0097539794275136) and [Kardeş on inverting thresholds](https://arxiv.org/pdf/2612.00464v1#page=9). Ordinary chain decreases of the target alone would give no obstruction here because the promise has a monotone extension. The extra step uses hard restrictions to force changes **inside** the circuit. The elementary inverter above budgets NOTs per layer without bounding binary depth. A targeted literature search did not establish priority for this version.
