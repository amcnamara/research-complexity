# Fixed rounds cost extra answers

**Cost candidate.** Put $`N=2^n`$, $`s=n^2`$ and $`B=2^m=\Theta(n^4\log n)`$. Partition the rows by address prefix into $`L=N/B`$ blocks. Let $Y$ be the truth tables with an inner circuit of at most $s$ binary AND, binary OR, unary NOT and constant gates. Address inputs, wires, fan-out and output choice are free. Let $`P_i`$ be the projection of $Y$ to block $i$. Logs are binary. Write

```math
t=\lfloor s/32\rfloor,\qquad T=Lt,\qquad
H=T\log(B/t)=\Theta(Ls\log n).
```

In each block directly reveal $`o(B)`$ fixed positions. Pair all other positions in the block and partition the pairs in advance into $R$ rounds of arbitrary sizes. Allow $Q$ arbitrary Boolean answers on all the data. In each round read one endpoint of every scheduled pair. All choices use only the answers, direct positions and earlier rounds, even across blocks. No other raw access is allowed. Control and subsequent processing are free. Require fixed block-local output lists of total width $`o(N)`$, identifying each local word in $`P_i`$ by index, with absence for other words. Also require exact decision of membership in $Y$. The lower bound only needs recovery on the product $`\prod_i P_i`$, including inputs with no common inner witness.

**For every such schedule**

```math
Q=\Omega\!\left(\frac{H}{\log(2R)}+T\log\log n\right).
\qquad (1)
```

In particular $`R=\lceil\log n\rceil`$ cannot attain $`O(T\log\log n)`$. That price requires $`\log(2R)=\Omega(\log n/\log\log n)`$. The claims allow arbitrary computation, arity and nesting behind the $Q$ answers.

The supervisor suggested selecting one large round per block, a suffix permutation, and a walk with extra steps conditioned to stay inside that round. We implement this with a bound on the **mean reciprocal size of the set of inputs giving one transcript**. The choice of round may differ in every block. The selector at that round can depend on all earlier observations. There is no union bound over those histories.

## The test in one block

Assume first $`1\le R\le n`$. In a block let $U$ be the endpoints of the pairs in a largest round. Its density $`d=|U|/B`$ is at least $`1/(2R)`$ eventually. Restrict every position outside $U$ to zero. We will sample a set $S$ inside $U$, independently of all answers. Every filling of $S$ with bits, zero elsewhere, belongs to $`P_i`$. For **any** fixed set $`F\subseteq U`$ of at least half the endpoints, we obtain

```math
\mathbb E_S\, 2^{-|S\cap F|}\le
 2^{-\Omega(s\log n/\log(2R))}.
\qquad (2)
```

The implied constant is uniform. We do not assert the existence of one support meeting every half-set. The half-set will be chosen before exposing this block's support.

### Equal layer sizes and densities

Choose $r$ as the largest power of two at most $`\max(1,\log n/\log(2R))`$. Partition the block into $J$ bins of $r$ layers each, with

```math
c s/4\lt J\le c s,\quad J\ \text{a power of two},\qquad
M=B/(Jr)=b^2
```

for a small fixed $c$ chosen below. Choose the parity of $`\log J`$ to make $M$ an even power of two. Thus $`M=\Omega(n^2)`$, $`dM=\Omega(n)`$ and $`Jr=\Theta(s\log n/\log(2R))`$.

Permute the $m$ suffix bits by a uniform invertible affine map over the binary field on vectors of length $m$. In each layer the count $D$ of positions of $U$ has mean $dM$ and variance at most $dM$ since distinct labels have uniformly distributed distinct images. Declare a bin bad if any layer has count outside $`[0.99dM,1.01dM]`$. Its probability is at most $`10^4 r/(dM)=o(1)`$. Fix a permutation with at most $`0.01J`$ bad bins for large $n$. Keep all good bins. Within each of their layers choose exactly $`\lfloor0.99dM\rfloor`$ positions from $U$, giving a set $`A_j`$ of density $`a\ge0.98d`$ in that layer. The retained union contains at least $`0.97|U|`$ positions. In particular the average over retained layers of

```math
u_j=\frac{|F\cap A_j|}{|A_j|}
```

is at least $`0.47`$. Even a discarded bin with many positions cannot spoil this count because the retained sizes alone give the lower bound.

### Conditional walks

Use the same grid on the $M$ cells in each layer, with coordinates in $`\mathbb Z_b^2`$. Start uniformly. Use the eight moves adding to either coordinate plus or minus twice the other coordinate, or plus or minus twice the other coordinate plus one with the sign applied to the entire increment. Make the walk lazy with holding probability one half. By [Hoory, Linial and Wigderson, Theorem 8.2](https://www.ias.edu/sites/default/files/math/csdm/05-06/shoory_expander_graphs_and_their_applications.pdf#page=69), the ordinary adjacency second eigenvalue is at most $`5\sqrt2`$. After laziness the mean-zero norm is at most $`\lambda=(1+5\sqrt2/8)/2\lt1`$. Take $`k=\lceil\log(300R)/\log(1/\lambda)\rceil`$ steps between layers. Write $P$ for this powered transition, $\Pi$ for averaging, and $`\epsilon=\lambda^k\le a/100`$. We have $`\|P-\Pi\|\le\epsilon`$ in normalized counting $`L^2`$.

In each retained bin condition the walk on being in $`A_j`$ at every visited layer $j$. The conditioning probability is at least $`(a-2\epsilon)^r`$. In fact the conditional density just after each successful visit has norm at most $`2/\sqrt a`$. At the first visit this holds with $`1/\sqrt a`$. From such a density $f$ we have $`\|Pf-1\|_2\le 2\epsilon/\sqrt a`$, so the next success has probability at least $`a-2\epsilon`$ by Cauchy–Schwarz. Its updated density has norm at most

```math
\frac{\sqrt a+2\epsilon/\sqrt a}{a-2\epsilon}\le\frac2{\sqrt a}.
```

For the numerator use layer weights $`f_j=1_{A_j}2^{-1_F}`$ of mean $`m_j=a(1-u_j/2)`$, and let $D_j$ multiply by $`\sqrt{f_j}`$. For the unconditioned walk $`X_j`$,

```math
\mathbb E\prod_{j=1}^r f_j(X_j)
\le \sqrt{m_1 m_r}\prod_{j=1}^{r-1}\|D_j P D_{j+1}\|
\le \prod_{j=1}^r (m_j+\epsilon).
```

Indeed expand between the two constant vectors using $`D_j^2`$ and use the operator norm. The averaging part of each sandwiched operator has norm $`\sqrt{m_jm_{j+1}}`$, the remainder has norm at most $`\epsilon`$, and their sum is at most $`\sqrt{(m_j+\epsilon)(m_{j+1}+\epsilon)}`$. The estimate includes $r=1$.

Take independent such conditional walks in retained bins. Let $S$ consist of the single visited point in each retained layer. Dividing the numerator by the conditioning probability and multiplying across bins gives an upper bound on the left of (2) of

```math
\prod_j\frac{1-u_j/2+0.01}{0.98}
\le \left(\frac{1-0.47/2+0.01}{0.98}\right)^{\#\text{ retained layers}},
```

using the arithmetic-geometric mean inequality. The base is below $0.8$, proving (2). The power of the transition is chosen to control **relative** error even when $d$ decays.

### Inner cost

Only a realized path must be evaluated. Neither the sets $`A_j`$ nor the conditioning procedure must be computed. Ignore the prefix and store at each bin one enable bit, the starting vertex, $`4k(r-1)`$ walk bits and $r$ free data bits. This is $`O(\log n)`$ bits per bin since $`k=O(\log(2R))`$. The suffix circuit first computes the fixed permutation with $`O(m^2)`$ paid gates. From the bin number it looks up this record, simulates the walk by modular additions on $`O(\log n)`$ bits, and uses the layer number to compare the address with the visited point and select the data bit. Disabled bins give zero. The simulation and selection need only $`(\log n)^{O(1)}`$ gates.

For the lookup, form all bin indicators using a prefix tree with shared literal negations at cost $`2J+O(\log n)`$. For each chunk of at most $`\lfloor\log n\rfloor`$ output bits group the indicators by the whole chunk value and OR within groups at total cost at most $J$. OR the appropriate groups into each output bit for at most $`n\log n+1`$ further gates per chunk, sharing a paid zero. The number of chunks is bounded by an absolute constant for each fixed block scale and sufficiently large $n$, uniformly in $R$. The starting vertex length is at most $m$, independent of $c$. Take $c$ sufficiently small so the total including NOT and constant gates is at most $s$. This is the lookup from [the earlier sampling proof](../mag-charge-hybrid/sampling.md#a-cheap-ensemble-with-many-independent-data-bits) with several transitions per layer.

## Combining blocks without freezing their history

Choose independently in each block a support as above, then independent fair data bits there. For any **fixed hypothetical** answer string $z$ simulate the protocol, extending it arbitrarily on impossible histories. Fixing supports for the moment, let $p$ be the total number of sampled bits and let $w$ be the number of them not read in a simulated transcript. Every nonempty transcript class has **exactly** $`2^w`$ fillings. Its choices are determined inductively by the earlier readings, so keeping the read bits fixed and varying all the others preserves it. The direct sample is zero. Conversely, a different bit at any read site changes the transcript.

Recovery implies that at most one filling of each such class can have true answer string $z$. Consequently the probability of true answers $z$, conditional on the supports, is bounded by the expectation of $`2^{-w}`$ on uniform data. This expectation counts the nonempty classes divided by $`2^p`$. No independence between truth of $z$ and the choices made under $z$ is needed.

Now integrate over the supports too. Process the blocks in order of their chosen active round, breaking ties arbitrarily. Before a block's support and bits are exposed, the set $F$ of endpoints skipped in its active round is determined by $z$ and earlier exposed blocks. Indeed **all** readings in inactive rounds of any block are zero. Choices within the same round cannot feed each other. Exactly half of $U$ is skipped. The factor contributed to $`2^{-w}`$ is $`2^{-|S\cap F|}`$, with conditional mean bounded by (2). Iterating yields

```math
\Pr[\text{true answers}=z]
\le\mathbb E\,2^{-w}
\le 2^{-\Omega(Ls\log n/\log(2R))}.
\qquad (3)
```

Sum over $`2^Q`$ strings. This proves the first term of (1) up to $R=n$. It tolerates different active rounds, arbitrary global advice and previous outcomes. More generally, if block $i$ has largest round density $`d_i`$ among all its positions, one can use a separate walk power and layer count with $`R_i=\lceil1/d_i\rceil`$ whenever $`R_i\le n`$. This gives the sum of the corresponding first terms over those blocks by keeping all remaining blocks zero.

## The sequential floor

The second term follows from [the affine slice proof](../mag-charge-hybrid/pairs.md#making-one-endpoint-fully-variable) and [its application to pair readings](../mag-charge-hybrid/causal.md#a-relaxation), both at `b0ed86a7d3fdcd82a107fbb1d27df9f3ef436c2c`. Here are the specific hypotheses. Orient the pairs in every block. A uniform affine slice of size $`h=\Theta(n^2\log n)`$ with sufficiently small leading constant contains $`\Omega(h)`$ first endpoints whose partners are outside the slice for some choice in each block, by expectation over the uniform images of two distinct suffixes. Every assignment to those first endpoints with any $t$ partners set to one off the slice, zero elsewhere, is projected. Use a chunk lookup for the slice and at most $`5t+O(n)`$ gates for exceptions by forming all indicators on each of at most five chunks of suffix bits.

If $P$ pairs are used, those $P$ readings and all answers determine every other reading by induction. The unused pairs and direct bits are fixed. The $`2^P`$ first-endpoint choices exhaust the reading budget, leaving $`\Omega(Lt\log(h/t))`$ answer bits for the partner sets. This gives $`\Omega(T\log\log n)`$ even with completely sequential choices. It also dominates the first term for $`R\gt n`$. Taking half the sum of the two lower bounds proves (1).
