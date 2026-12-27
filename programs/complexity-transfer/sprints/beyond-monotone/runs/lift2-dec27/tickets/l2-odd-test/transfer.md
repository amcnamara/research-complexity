# Which price would change the host bound?

**SUPPORT · circuit · scope and handback.** The new tests meet the desired price on specific laws. No argument here supplies the hypothesis for **all** positive laws of **all** admissible matrices. The sparse comparison, the price per use of a randomized weak test, and the cost of the final exact circuit are distinct.

## One family before budgets

Use exactly [the fixed comparison in the parent](https://github.com/amcnamara/research-complexity/blob/fbb8ebc3faa931178eea409e656ea0255df6c483/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-basis-gap/price.md#fixed-comparison). In [the simultaneous construction](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md) keep one choice of the admissible constants, alphabet $`2^{32784}`$, cycle completion $`J_0=1000\Delta`$, entire link interiors owned by the earlier end, consecutive prescribed labels and ordered requests. Fix the first valid labelled construction with those conventions lexicographically, charging the first core vertex alone, for each sufficiently large order $v$. Keep it across all budgets. The upper implications work for any of these choices. Take $`\lg=\log_2`$, $`P=16v`$.

Alice chooses one address per edge, giving one port at each vertex. Bob chooses a table of two bits per edge, giving all ports at which the sum of addressed bits equals the charge at the vertex. Use the full product of private inputs. Require acceptance of all supersets of any Alice word and rejection of all subsets of any Bob word. Other answers are arbitrary. The final error is zero. Charge all physical binary AND, binary OR and unary NOT gates once each, including producers, input complements and all gates used across branches. Wires, constants, input variables, fan-out and depth are free. Write $`C_k`$ for the least size using at most $k$ NOTs and $`K_a`$ for the least NOT count at cap $`P^a`$, infinity if infeasible.

The [checked lower comparison](https://github.com/amcnamara/research-complexity/blob/a5152c21b5bcc4cd3d59f9aecc257d41ff818359/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md#inputs-to-the-implication) retains all three premises.

1. The [simultaneous induced packing](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/packing.md) across the required integer scales.
2. McGuire's [fixed-alphabet Index lifting to rational polynomial calculus](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L10-L19).
3. The [rational degree bound for connected Tseitin instances](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L83).

Then $`\lg(2C_k+1)\ge c(\lg v+v/2^k)`$ gives $`K_a(P)\ge\lg P-\lg\lg P-O_a(1)`$. [CHECK's cap review](https://github.com/amcnamara/research-complexity/blob/bc46dd502386253e31b5fd769f95f5da3387b2df/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-cap/review.md) gives the available upper bound $`K_8(P)\le\lceil\lg P\rceil-11`$ under the ordered convention, with six saved for arbitrary matching at those constants. The [sixteen saved on the separate split-tree choice](https://github.com/amcnamara/research-complexity/blob/76ade5f30716fcf83726aa5f753b6155c06051d0/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-174842-hour-three.md#sixteen-on-the-fixed-split-tree-family) were [independently checked on that family](https://github.com/amcnamara/research-complexity/blob/598f7b1fdf216aa9998e4e83838e3c3e425174c7/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-184842-hour-four.md). No new numerical host saving follows here.

## Weak test through to zero final error

Use the [single-law transfer with its finite price](https://github.com/amcnamara/research-complexity/blob/fbb8ebc3faa931178eea409e656ea0255df6c483/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-basis-gap/duality.md#direct-price-at-the-host-cap) and [first-failure accounting](https://github.com/amcnamara/research-complexity/blob/fbb8ebc3faa931178eea409e656ea0255df6c483/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-basis-gap/price.md#finite-budget). At $`n=P`$, $`g=\lceil\lg\lg P\rceil`$, $`d=g+1`$, $`H=3P+2d+1`$, assume a test of size at most $s$ and advantage at least $`\gamma\gt0`$ for **each** law in [the experiment](exposure.md#experiment). Fix the matrix before minimax. A mixture then has difference at least $`\gamma`$ on every pair. Mixing equally with the dual test makes the two endpoint probabilities lie on opposite sides of one half by at least $`\gamma/2`$. Dualization swaps AND and OR and the constants without paid input negations. Put

```math
 \begin{aligned}
 m&=2\lceil16(d+8)/\gamma^2\rceil+1,& j&=\lceil\lg m\rceil,\\[0pt]
 W&=ms+2^j j(j+1)/2,& B_{\mathrm{use}}&=32\cdot2^d(W+1),\\[0pt]
 w&=\lceil P/(g+1)\rceil,& k&=\lceil\lg w\rceil,\\[0pt]
 R&=16P(8\cdot2^d+2),& S&=4(P+1),\\[0pt]
 D&=2^{16}\lceil\lg(16R)\rceil .
 \end{aligned}
```

The $W$ budget includes the binary comparator network for a majority and the union of all the individual tests. At a fixed endpoint each majority has error at most $`e^{-2(d+8)}`$. Over the tags and shifts the bound per use is $`(3/4)^{32}+32\cdot2^d e^{-2(d+8)}\lt1/1024`$. The per-use budget is internal to a randomized construction. In particular it does **not** bound an exact sparse separator. As in the cited transfer, the first-failure prefix probabilities including this error straddle $`17/64`$ by more than $`1/128`$. The $D$ repetitions support the simultaneous prefix bound on a fixed word, and the trial error is below $`1/8`$. With $S$ fresh trials, error on that word is at most $`2^{-S/2}`$. Take a union bound over $`2^P`$ words and fix all randomness.

The total, including the $k$ NOTs used by the selection, is at most

```math
 P(P+1)+4(2^k-1)+4P+S(S+1)+1
 +S\left[R\big(DB_{\mathrm{use}}+D(D+1)+4\big)+2(P+1)w\right]. \qquad (1)
```

This construction uses the usual column per vertex tuple having the charge at the target coordinate and one at each incident edge's selected address. A coherent assignment sums to the target by double counting. The functional taking value one on the target and the table entries on the edge-address coordinates annihilates every Bob-enabled column. This proves both full closures, including all extra and deleted ports respectively.

If $`s=O(P^\sigma)`$, $`\gamma=\Omega(P^{-\eta})`$ with nonnegative exponents, (1) is $`O(P^3+P^{2+\sigma+2\eta}(\lg P)^6)`$. At every fixed $`a\gt\max(3,2+\sigma+2\eta)`$ the conditional conclusion is

```math
 K_a(P)\le \lceil\lg P\rceil-\lfloor\lg(g+1)\rfloor .
```

The implication holds at the supplied orders, hence gives an all-large-order result only with all-large-order hypotheses. The following are prices of **individual** tests on the stated law classes. The final column is the exponent to compare with six, suppressing constants and logarithmic factors.

| Source | Size | Advantage | $`\sigma+2\eta`$ up to logarithms |
|---|---|---|---|
| [Layer margin](readout.md#a-computable-sufficient-condition) at least $`cP^{-\lambda}`$ | $`O(P^3)`$ | $`\Omega(P^{-1-\lambda})`$ | $`5+2\lambda`$ |
| [Address family](exposure.md#linear-monotone-size-on-this-same-adverse-law), $`32K`$ samples | $`O(P)`$ | $`\ge1/(2P)`$ | $3$ |
| [Block family](readout.md#a-joint-circuit-using-just-pieces) | $`O(P)`$ | $1$ | $1$ |
| [One mask list](masks.md#one-list-of-checks), fixed coset and rank condition | $`O(P^{11/2}\sqrt{\lg P})`$ | $`\ge1/2`$ | $`11/2`$ |
| [Several lists](masks.md#several-lists-for-variable-negative-totals), rank conditions and (3) at least $`cP^{-\eta}`$ | $`O(P^{11})`$ | $`\Omega(P^{-\eta})`$ | $`11+2\eta`$ |
| [Bilinear law](passes.md#joint-computation-on-the-same-law) | $`O(P^2)`$ | $1$ | $2$ |

The law may choose the best test available. Neither a single test nor a common design is required. But mixtures of laws matter too. These classes do not exhaust the quantifier.

## The sparse price and the supervisor's histogram test

Use [the fixed index and endpoints](https://github.com/amcnamara/research-complexity/blob/b4a855b667c831804812cc37fd76022e6a57308a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-windows/bases.md#exact-claims) with $`m=2n`$, $`M=2m(2m-1)`$, $`N=2M=32n^2-8n`$. The sparse matrix is $`A_*=[I_M\mid I_M+D_*]`$ with adjacency rows indexed by tails of the specified directed trees and links. Accept all bases. Reject all size $`M+g`$ sets of rank $`M-1`$ missing the first outgoing root identity, for $`1\le g\lt n`$. Call this exact cost $`B(n,g)`$. The number of ones is $`N+5m^2-4m`$, from $`2m(2m-2)`$ tree edges and $`m^2`$ links. Thus

```math
 N+\#\{\text{ones of }A_*\}=84n^2-24n .
```

For the [supervisor profile implication at the requested revision](https://github.com/amcnamara/research-complexity/blob/5269bf6978608dfbb7eab23e3fbbaf69ca6fa073/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-171842-profiles.md#from-a-histogram-to-an-interval), additionally take the [Chuzhoy–Nimavat minor premise, v2 Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3). On the promised words require the full vector of actual NOT inputs to depend only on the histogram of ordered words of bounded connected groups with bounded colors, allowing earlier NOTs to influence later ones. This includes global weight. It need not hold for arbitrary producers. The exact scalar comparison follows by freezing the actual NOTs on the interval $`[M,M+g]`$,

```math
 N+\#\{\text{ones}\}\le c v/\lg v,\qquad
 (2^k-1)g\lt\eta_0 v
 \quad\Longrightarrow\quad B(n,g)\le s_{\mathrm{host}}-k .
```

Use $`v=\Theta(N\lg N)`$ with a sufficiently large constant. For $`z=\lceil\lg P\rceil-k`$, $`g\le\min(n-1,\lfloor\eta_0 2^z/64\rfloor)`$ suffices when positive, since $`2^k\le32v/2^z`$. A diverging saving gives some diverging gap, with the particular log-log gap requiring a rate. The resulting upper bound at host cap $`P^a`$ is $`O(N^a(\lg N)^a)=O(n^{2a}(\lg n)^a)`$. At cap eight this gives exponent sixteen in the index, up to logs.

In the converse construction an **exact** sparse bound $`B(P,g)=O(P^\beta)`$ can replace $`B_{\mathrm{use}}`$ directly in (1), with no inner majority, giving $`O(P^3+P^{2+\beta}(\lg P)^2)`$. Thus $`\beta\lt6`$ suffices. In terms of the column count an upper exponent strictly below three suffices. This is a sufficient condition, distinct from the extraction exponent.

Alternatively [the padded rank construction, formula (2)](https://github.com/amcnamara/research-complexity/blob/5269bf6978608dfbb7eab23e3fbbaf69ca6fa073/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-171842-profiles.md#from-an-interval-back-to-rank-alone) on singleton groups has $`R'=4v`$ incidences and $`C=16`$. The ordinary columns and the two zero banks fit $`n'=P+2CR'=9P`$ wires. For $`G=\lceil\lg\lg n'\rceil`$, $`L=1+\lfloor G/16\rfloor`$, it selects one interval of width $`16(L-1)+1\le G+1`$, with $`O(P^2)`$ overhead and $`\lceil\lg\lceil(R'+1)/L\rceil\rceil`$ NOTs. In (1) for the internal fixed interval use the corresponding $`n',G`$, one window and no selector. This removes the cubic selection term there, leaving the same strict exponent test. The following elementary lower bound explains why that removed term was already absorbed for exact sparse suppliers.

### Every column is essential

For every allowed $n,g$,

```math
 B(n,g)\ge N-1. \qquad (2)
```

Join two row indices if some column of $`I_M+D_*`$ contains both. This row graph contains the undirected tree and link edges. Fix **any** column $a$ of either half and one row from its support. Allow all incoming trees, the first outgoing tree and the outgoing tree of that row if there is one. The induced graph connects the first root to that row, since any two outgoing trees can be joined through one incoming tree. Take a shortest path from the first root to **any** row of the support inside this graph. The projection of $a$ to the path is exactly its final unit. For each path edge take a column realizing it. Its restriction to the path is exactly that pair, since a third path row would give a chord. These are distinct columns and none equals the chosen occurrence.

Take every off-path identity and all these edge columns. They are independent of total size $`M-1`$, since on the path the edge columns form a basis for the even-parity subspace. The sum of path-row coordinates annihilates them and is one at the target. Adjoining $a$ gives a basis. Alternatively adjoin $`g+1`$ columns of $`I_M+D_*`$ at distinct **off-path outgoing roots**. These are duplicates of already present identities because such roots have no predecessor. At least $`2n-2\ge g+1`$ are available. They differ from all used occurrences and from $a$ by the path restrictions. This gives a required negative containing the basis minus $a$. Monotonicity forces dependence on that input. The argument includes the zero-length path case and both occurrences of a repeated vector. Connecting $N$ essential inputs to one output of a binary circuit takes at least $`N-1`$ gates, by counting edges in its connected ancestor graph. This proves (2).

### A direct restriction on this sparse matrix

The [bilinear example](passes.md#two-restrictions-at-the-same-weight) can also be used before orthogonal augmentation. At index $n$ take $`m'=\lfloor (n-4)/4\rfloor`$ bilinear variables on each side and use the construction there at pre-augmentation dimension $`h'=2m'+2`$ modulo $F$. The target becomes $`\theta`$ in the quotient, and the dummy columns become zero. The word $W$ at even parity is a basis and $Y$ at odd parity has rank $`h'-1`$, size $`h'+g`$, and misses the target. Since $`2h'\le n`$, there is room for $`h'`$ rows and $`2h'+g\le 2n`$ columns for every $`1\le g\lt n`$ at large orders. Use a row basis sending the target to the first unit and [the incoming-root programming](https://github.com/amcnamara/research-complexity/blob/fbb8ebc3faa931178eea409e656ea0255df6c483/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-basis-gap/dense.md#a-common-block-on-the-sparse-matrix) with outgoing source identities disabled. The constant positions add the same rank and size. At odd parity the image of $W$ is below the image of $Y$. The **first** expectation difference in the proof of [the scan bound](passes.md#why-the-bound-holds) now bounds the even-basis versus odd-negative advantage. Thus that restricted class already fails on the sparse comparison itself, independently of the host comparison and the total test price.
