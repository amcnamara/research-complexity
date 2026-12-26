# Two sparse hosts at the retained budget

For each fixed integer $`c\ge1`$ put

```math
L=\lfloor\log_2 N\rfloor,\quad d=\lfloor\log_2 L\rfloor,\quad
p=L-d-c,\quad q=p+d,\quad M=2^q-1 .
```

Here $`d=\lfloor\log_2\log_2 N\rfloor`$. Use one deterministic exact increasing output on $N$ inputs. All gates have cost one, with binary AND and OR, unary NOT, two shared constants counted once, free input wires, arbitrary depth and fan-out. Redesign at the retained budget may replace every gate on the same input bits.

**Claim.** Two explicit EVEN families each have a source of size at most $`N^2`$ using $q$ NOTs for all sufficiently large $N$, with **every** one of the $`2^q`$ input transcripts attained. For both families the amount of progress that the [adaptive rule](progress.md#the-rule-and-its-scope) can force is of order $`N/\log N`$ at sufficiently high fixed polynomial separation prices. This remains true under [the stronger queries](mixed.md). For one family a separate construction gives an actual exact target at $p$ NOTs and polynomial cost. The other has an additional linear number of edge bits in seeds at the largest scale. The rank argument gives no such simulation there.

## Common graph and two choices

Use the [explicit seed on exactly the requested number of edges](https://github.com/amcnamara/research-complexity/blob/0552027316f3ac3e913b41a2ffeab9e3912947dd/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-schedule/host.md). It is simple, bipartite, has maximum degree three and every edge belongs to a perfect matching. Use its entire graph including any isolated pairs. Only the lower progress claim uses the additional premise from that proof, that for some $`\lambda\gt0`$ and every large $e$ the monotone gate complexity of EVEN on the seed with $e$ edges exceeds $`2^{\lambda e}`$. That premise uses [the upstream matching construction](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Explicit.lean#L38-L69), with the size conversion, enlargement, degree reduction and interpretation in the linked seed proof.

Use $`L\ge\max(27,2c+4)`$, so $`p\ge2`$. At smaller positive lengths take just $N$ isolated pairs. The empty graph accepts. For the main range take disjoint copies at each integer index $`i\ge0`$ satisfying $`e_i^3\le N`$, where

```math
e_i=2^i(L+1),\qquad
t_i=\left\lfloor\frac{M}{2^{i+2}e_i}\right\rfloor .
```

Use $`t_i`$ copies of the seed of size $`e_i`$. Their total number of edges is at most $M/2$. Let $A$ be the largest included scale $`e_i`$, whether or not its rounded multiplicity is positive. Then $`A\le N^{1/3}\lt 2A`$.

* The **large allocation** adds $`\lfloor M/(2A)\rfloor`$ copies of the seed of size $A$.
* The **control** makes no such addition.

In each case append isolated pairs to reach exactly $N$ edges. Order the edges with all seed copies before the appended pairs. All seed edges fit in the first $M$ positions. The large allocation uses $`\Theta_c(N)`$ edges in its additional seeds alone. The function is EVEN on the disjoint union, exactly the AND of the seed answers and remaining single inputs. Adding edges preserves evenness of components. For every bit there is a perfect matching of the entire host containing its edge. On that matching the output is one. Removing just that edge leaves isolated vertices and changes the output to zero. The specification uses no advice or hardness constants. Generation and evaluation take polynomial time by the seed enumeration and ordinary component counting.

## Quadratic source on both graphs

Invert just the first $M$ inputs using their exact weight. Let $`T_{i,k}`$ be the threshold at $k$ of the first $i$ bits. Use constants at zero and above $i$. For $`1\le k\le i`$ use

```math
T_{i,k}=T_{i-1,k}\lor(x_i\land T_{i-1,k-1}).
```

The cost is $M(M+1)$. Use binary search on the $M+1$ possible weights with one NOT per depth as in the [rank decoder](progress.md#keeping-exact-ranks). At each internal position pay one AND for its flag and middle cut, one OR into the depth comparison starting from zero and two ANDs for its child flags. This costs $4M+q$. Each weight occurs, so the NOT input word runs over all $q$-bit strings. This is a concrete version of [Fischer's simultaneous inversion](https://doi.org/10.1007/3-540-07407-4_9).

The final flags $`C_{M,k}`$ give **exact** weight. Recover earlier exact counts and the negative literals in descending order of $i$. For $`0\le k\lt i`$ use

```math
\begin{aligned}
y_i&=\bigvee_{j=0}^{i-1}(C_{i,j}\land T_{i-1,j}),\\[0pt]
C_{i-1,k}&=(C_{i,k}\land y_i)\lor(C_{i,k+1}\land x_i).
\end{aligned}
```

An exact count can be reached by the previous prefix precisely when the last bit is zero. At count $i$ the last bit has to be one. Hence $`y_i=\neg x_i`$, and the two cases for the earlier count are exhaustive. This step costs $2i+3i$ gates including an OR from zero. No extra NOTs are used.

For each seed separately evaluate EVEN on the two banks of literals. Compute both signs of reflexive reachability by Floyd–Warshall and both parities of each row. Initialize with constants and the two signs on each edge. An OR of the old entry with an AND through the intermediate vertex and its dual cost four gates. XOR and its complement cost six gates together. AND the even bits of all rows starting at one. For a seed with $e$ edges and $`V\le 2e`$ vertices this uses $`4V^3+6V^2+V\le58 e^3`$ binary gates. This is the [signed evaluation](https://github.com/amcnamara/research-complexity/blob/30468e446ea830cbb480f5ed96fdb7c9e84da2d5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-schedule/schedule.md#signed-evaluation) applied locally. The same positive DAG with arbitrary values on the second bank is increasing in each bank.

The sum of seed costs is at most $`58MA^2`$. Conjoining all seed answers and appended pair bits costs at most $N$. Counting even unused entries of the tables, both constants and every NOT gives the bound

```math
2+\frac72 M(M+1)+4M+q+58MA^2+N\le N^2 .
\qquad (6)
```

Indeed $`2(M+1)\le N`$, $`512A^2\le N`$ and $`q\le N`$. The quadratic part costs at most $`7N^2/8`$, the seed term at most $`29N^2/512`$ and the remaining terms at most $5N$.

## Testing the order of the obstruction

Fix a separation price $`S=N^a`$ with constant integer $`a\ge1`$. Choose a fixed $i$ with $`\lambda 2^i\gt a+2`$. It occurs eventually in **both** families, with $`t_i=\Theta_{a,c}(N/\log N)`$. Each of these seeds defeats every positive test costing $S+2$, so even charging two constants to restrict a separator is harmless.

Start at all ones. Vary one fresh such seed at a time. Use as query sets the accepted and rejected words of this slice. All previous seeds are held at chosen yes words. A returned pair $y,z$ forces $`R(y)+1\le R(z)`$. Because $z$ is below the previous point, moving to $y$ drops the rank by at least one. All other inputs can be kept fixed. This forces $`t_i`$ consecutive units, using at most $`2t_i`$ exposures. This is the exact AND case of [the earlier descent](https://github.com/amcnamara/research-complexity/blob/0c76b2a426fec926ef03a2df8925f0825a223ff8/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-forbidden/finite.md#spending-negative-votes-from-above).

Conversely fix an exposure cap $`T=N^t`$ for an integer $`t\ge1`$. Take $`w=2^{c+3}(L+1)`$. For any fixed $`a\gt t+2+2^{c+3}`$ the price $`N^a`$ eventually exceeds $`16(T+1)(N+1)^2 2^w`$. Hence all adaptive queries together can force at most $`2(\lfloor N/w\rfloor+1)-1\lt 2^p`$ units. Here $`4N\lt 2^p w`$ follows from $`N\lt2^{L+1}`$ and $`2^d\le L`$. For these exponents the lower and upper orders match. The constants in the lower bound depend on the price. This comparison supplies no uniform constant strong enough to overflow the retained rank. As a genuine target lower bound the descent requires $`\log_2 N-\log_2\log_2 N-O_{a,c}(1)`$ NOTs in any exact target of size at most $`N^a`$ by taking the separation price slightly larger, for example $`N^{a+1}`$.

## A genuine retained upper bound for the control

The difference between the two allocations matters. For the control, the following gives a deterministic target using at most $p$ NOTs and $`O(N^7)`$ gates. This is a separate construction. It uses [Kardeş, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) for local intervals and [Fathi, Proposition 11](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=11) for a common rank. The [prior OR calculation](https://github.com/amcnamara/research-complexity/blob/fd383fae03278b138d8bfa1b9598901ef8211558/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-schedule/schedule.md) uses like-sized blocks. Here the interval width must vary with the scale and repeated cleared sets must share gates for this estimate.

For $`i\lt3`$ use the OR of the principal increasing sets of all accepted words. Each seed has at most $4(L+1)$ inputs and therefore at most $`2^{4(L+1)}`$ such terms. Across all seeds this costs $`O(N^6)`$ gates even allowing $N+1$ gates per term. Keep the appended pair bits as positive inputs.

For a copy at $`i\ge3`$ take

```math
D_i=\left\lfloor\frac{L+1}{i+1}\right\rfloor,\qquad
r_i(x)=\lfloor |x|/D_i\rfloor .
```

Here the rank is local to the copy. We have $`1\le D_i\le e_i/2`$ since $`i\le L`$ and $`i\ge3`$. Even score cuts are weight thresholds. For the odd cut at $2h+1$ of twice this rank plus local output $f$, use $`a=hD_i`$ and

```math
B_{a,D}(x)=[|x|\ge a+D]\lor\big([|x|\ge a]\land f(x)\big)
```

with $`D=D_i`$. For $D=0$ just take the threshold at $a$. Otherwise evaluate the positive two-bank seed DAG with second bank $`B_{a,D-1}(x^{j\gets0})`$ for each position $j$ in place of the negative literals, and use its output in place of $f$ in the displayed formula. On a yes point inside the interval, clearing a zero preserves that yes, so the second bank dominates the true negative literals. On a no point there, clearing a one preserves no and leaves weight below $a+D-1$, so the bank is bounded above by the true negative literals. Monotonicity in the bank proves the recurrence. Outside the interval the weight tests decide.

For each $a$ store one copy of a subcall per remaining depth and **set** of cleared positions. A repeated choice just lowers the remaining depth. The number of states per root, including a truncated last interval, is at most

```math
(D_i+1)\sum_{k=0}^{D_i}\binom{e_i}k
\le (D_i+1)^2(\mathrm e e_i/D_i)^{D_i}
\le (D_i+1)^2 2^{3(L+1)} .
```

The first inequality uses increasing binomial coefficients up to half and the elementary factorial bound. For the second, $`D_i\ge(L+1)/(2(i+1))`$, so $`e_i/D_i\le 2^{i+1}(i+1)`$ and $`\log_2(\mathrm e e_i/D_i)\le 2i+3`$ with $`\mathrm e`$ Euler's number. Each state uses at most $`58 e_i^3+2e_i^2+2\le62N`$ gates, including the positive weight table. The child answers replace wires. Summed over copies there are at most $2N$ roots, since a copy needs at most $`e_i+1`$. Even counting $`O(N^5)`$ states per root this costs $`O(N^7)`$ gates.

Let $R$ be the sum of local ranks over all these copies, indexed with multiplicities. Sum first over the included indices, then extend the numerical majorant to infinity. Its maximum $W$ fits the retained budget, since

```math
W=\sum_{i\ge3}t_i\lfloor e_i/D_i\rfloor
\le\frac{M}{L+1}\sum_{i\ge3}\frac{i+1}{2^{i+1}}
=\frac{5M}{8(L+1)}\lt 2^p.
```

Take positive counts of the even cuts for each local rank, omitting the zero cut. These sum to $R$. To get $R+f$ for a particular copy use its odd cuts instead of its even cuts, as the number of true odd cuts is its rank plus $f$. At proposed total rank $h$, AND the thresholds at $h+1$ of all these modified sums. At $R=h$ this is exactly the AND of the corresponding answers. Each count uses at most $W+1$ wires and a threshold table of at most $`2(W+1)^2`$ gates. Use one table per copy and one for $R$, then at most $N$ ANDs per value of $h$. This adds $`O(N^3)`$ gates. Decode $R$ by the prefix construction at cost at most $`4(2^p-1)+p`$, select the corresponding answer in $`2\cdot2^p`$ gates and conjoin the other positive factors in at most $N$ gates. An empty AND is one.

For the large allocation the additional seeds of size $`A=\Theta(N^{1/3})`$ receive bounded $`D_i`$ in this construction. Their number times $`\lfloor A/D_i\rfloor`$ is then $`\Theta_c(N)`$. This particular rank sum does not fit. An alternative redesign at $p$ for that family remains open here. The control already shows why proving only the order of the forced rank growth cannot settle the larger family's target complexity.

## Checks

[Scale.lean](Scale.lean) checks the inversion identities, (6) from the three stated bounds and $`N\ge80`$, the retained rank fit, the tail inequality by induction from its per-scale bound and the readout at the correct rank. The per-scale premise follows by multiplying $`t_i e_i\le M/2^{i+2}`$ by $`1/D_i\le2(i+1)/(L+1)`$. The decoder, graph properties, DAG costs before summing, sharing and asymptotic lower bound are hand proofs. Run from this directory

```sh
file="$PWD/Scale.lean"
python3 -B source_check.py
cd "$(git rev-parse --show-toplevel)/lean"
lean "$file"
```

Lean 4.19.0 passed. Each of the six printed reports lists a subset of `propext`, `Classical.choice` and `Quot.sound`. [The Python test](source_check.py) counts all gates and checks every assignment of the weight inverter at 1, 3, 7 and 15 inputs, with costs 14, 58, 229 and 906. It also tests both dyadic length endpoints for each $`27\le L\le256`$ and $`1\le c\le\lfloor(L-4)/2\rfloor`$, 31,510 pairs of length and margin. It checks the source estimates with the large allocation and the retained rank sum for the control. It also checks the interval recursion on the four-cycle for widths one through five, using a positive signed truth table, and all 6,400 input and width combinations of two such copies under the shared AND readout. It does not build large target circuits or test a numerical threshold for seed hardness.
