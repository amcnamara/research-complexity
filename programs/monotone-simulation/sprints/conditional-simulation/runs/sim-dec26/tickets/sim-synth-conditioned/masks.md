# A single central test with proof choice after masking

**Equivalent existence test.** Fix any $`0\lt\eta\lt1`$. It suffices to test **uniform** distributions on sufficiently large relabelling-invariant subfamilies of the true old graphs on **one central layer**. A separate signed entry may be designed for each subfamily. Replace cheap proofs by the fraction of masks actually accepted. A circuit may use a different expensive proof on every mask. The fraction is measured on [the reference placements using the chosen matching pools](prefix.md#model-and-law).

At fixed polynomial exponents, eventual existence for this test is equivalent to eventual polynomial positive HC size on every interval of $`1+\lceil\sqrt{\log_2 r}\rceil`$ successive native weights. The equivalence allows redesign and polynomial changes of order and price. The general existence question stays open. In contrast, **full rejection fails** even on one such large invariant family, simultaneously for all polynomially priced proposed entries. The results below do not require the ordinary size hypothesis.

## What is tested

At order $v$ let $`r=\binom v2`$, $`k=\lceil v/2\rceil`$, $`a=\lfloor r/2\rfloor`$ and let $`\Omega_v`$ be all true HC graphs at weight $a$. Keep the enlarged parameters and laws of [the joint placement](prefix.md#model-and-law), with fixed admissible exponents, $`V=\lceil r^{8/\epsilon}\rceil`$, $`N=\binom V2`$ and $`g=\lceil\sqrt{\log_2N}\rceil`$. For existence take $`0\lt\beta\lt1/2`$ so a matching is available. One may fix the enlarged low weight to $`w=\lfloor N/2\rfloor`$. For the sufficient direction any allowed central $w$ per test works.

For every sufficiently large $v$ and every vertex-relabelling-invariant family
```math
 U\subseteq\Omega_v,\qquad |U|\ge 2^{-v^{1+\eta}}|\Omega_v|,
 \qquad (17)
```
allow a fixed menu of matching pools as in the joint law and a specified member $j$. Supply a signed entry of size at most $`N^C`$ rejecting every false graph of weight $`w+g`$, with binary positive gates and paid input negations. It need not be complete on any genuine layer. Draw $X$ uniform on $U$ and draw the reference placement at $X$. From the genuine rails suppress the following negatives independently across groups.

* In each old zero group suppress one uniform designated low of $j$.
* Suppress $`a+g`$ distinct uniform reserve negatives in the block of $j$.

Write $`\sigma_j`$ for the fraction of these masks on which the entry accepts, zero on infeasibility. Require
```math
 \mathbb E_{X,\ {\rm placement}}\sigma_j\ge N^{-F}.
 \qquad (18)
```
The exponents $C,F$ are fixed before $v,U$. A polynomial list and random menu drawn before $X$, with the expectation of the maximum over the menu in (18), work too. Average over menus and bound the maximum by the sum to fix one menu and one member, losing at most the menu size. Other members may affect the placement even when their answers are unused.

### Exactly how much is lost by fixing proofs

At a specified feasible placement write $`q_i`$ for the number of designated lows in each old zero group and $`b_j`$ for the reserve block size. Let $`a_i`$ and $z$ be the corresponding numbers of distinct negative requests in one chosen genuine proof. Its survival fraction and the number of masks are respectively

```math
 \prod_{i:X_i=0}(1-a_i/q_i)
 \frac{\binom{b_j-z}{a+g}}{\binom{b_j}{a+g}},
 \qquad
 M=\binom{b_j}{a+g}\prod_{i:X_i=0} q_i .
 \qquad (19)
```

Indeed each factor counts independent choices avoiding the specified requests. The event for $`\sigma_j`$ is the **union** over proofs because only genuine true leaves are turned off. Any winning proof at the original price survives with probability $`1-O(r^{-15})`$ on good placements. Hence the previous pointwise success test on [the actual reference law](https://github.com/amcnamara/research-complexity/blob/2d4a5a7b536b5a3bb3cad27734ca9a41fb0683cc/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-profiles/menu.md#growing-menus-and-sampling) implies (18), with a possible increase of $F$. For a different extension using a product **within erased blocks** of a fixed layout see [TABLE (25)](https://github.com/amcnamara/research-complexity/blob/5fc66226b8f1c9373c945e9f95f6de095aae2471/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/product.md). The conditioning, surviving event and test here are different.

There is a sharp price for moving the choice of proof to before the mask. With rails $`Y_e,Z_e`$ conjoin to **any** supplied entry the guard
```math
 \left[\sum_{e\in E_j}(Y_e\lor Z_e)\ge m_j-(r+g)\right].
 \qquad (20)
```
It costs $`O(m_j^2)`$ gates by a positive threshold recurrence with input NOTs charged. On every genuine graph the guard holds. On every test mask exactly $`(r-a)+(a+g)=r+g`$ of these pairs are incomplete, so (18) is unchanged pointwise. But each proof must read at least $`m_j-(r+g)`$ distinct completed pairs just for the guard. Otherwise set both rails to zero on every unread pair and contradict the threshold. In particular it reads at least $`b_j-(r+g)\gt t_j`$ negatives just among the all-low reserve positions on every genuine placement.

If such a proof survives a mask, the unread pairs at the guard **equal** that mask. Consequently the optimal survival of a list of at most $P$ genuine proofs chosen after the placement but before the uniform mask is exactly

```math
 \min\{\sigma_j,P/M\}.
 \qquad (21)
```

For the lower bound take a proof for each of up to $P$ distinct accepting masks. The same proof holds at the genuine input by monotonicity. On good placements $`\log_2 M=\Theta(r\log N)`$ since $`r-a=\Theta(r)`$ and $`b_j/3\le q_i\le b_j=N^{O(1)}`$ with $`b_j\ge N^\epsilon`$. Even a subexponential list in that exponent can lose essentially all useful mass. This comparison is nonvacuous already at one fixed feasible placement. A conjunction requiring the edges of a particular enlarged clique present there is fully sound and has $`\sigma_j=1`$ there. No claim of frequent success by this particular conjunction is needed. Removing the guard is free under redesign.

### From the test to one positive circuit

By [the two-sided likelihood (7)](spill.md#one-fixed-wiring-compared-with-several-final-histograms), the actual wiring for $j$ accepts at least $`N^{-F}/2`$ in expectation over $U$ and the wiring. On good placements the conditional law of the lost true leaves is exactly the one used in (18). High marks never turn off a true leaf. The omitted exceptional probability is smaller than every inverse polynomial. Fix a wiring attaining this fraction. This positive circuit of size at most $`N^C+1`$ rejects **all** false old words through weight $`a+g`$ by reserve completion. In particular the fixed wiring need not know the proof or the mask.

## Spreading an arbitrary smaller layer inside the central one

Let $t$ be an arbitrary sufficiently large native order. Take
```math
 v=\left\lceil(16t)^{1/\eta}\right\rceil,\quad
 l=\lceil t/2\rceil,\quad n_0=\binom t2.
 \qquad (22)
```
Fix any law on true $t$-vertex graphs of any one weight $u$. Use $t$ panel vertices for this graph, joined to a clique of $`k-l`$ padding vertices. Write $`K'=k-l+t`$ for their combined size. Only panel edges are inputs. The induced graph on these $`K'`$ vertices has a $k$-clique exactly for a true panel. Fill edges with at least one exterior endpoint as follows. Put

```math
 D=r-\binom{k}{2},\quad L=a-\binom{k}{2},\quad
 b'=\binom{K'}2-\binom k2,\quad
 q=a-\left(\binom{K'}2-n_0+u\right).
 \qquad (23)
```

Choose $q$ uniform edges out of the $`D-b'`$ exterior positions, conditional on every exterior degree being strictly below $`k-1`$. Finally relabel uniformly. The draw of the constants and permutation depends on the layer, never the input on that layer. For **every** panel word $z$, including all other weights, every such map $\pi$ is a positive substitution satisfying
```math
 {\rm HC}_v(\pi(z))={\rm HC}_t(z),\qquad
 |\pi(z)|=a-u+|z|.
 \qquad (24)
```
Indeed exterior vertices cannot belong to a $k$-clique at any setting of the ports.

### Count and extract a uniform population

The induced graph for a true panel contains a $k$-clique, so $`L-b'\le q\le L`$. We have $`b'\le vt=o(r)`$ and $`L/D\to1/3`$. The exterior density is $`1/3+o(1)`$. Each exterior vertex has a hypergeometric degree on its $`v-1`$ possible edges. Its upper tail at $`k-1`$ is $`\exp(-\Omega(v))`$ by the sampling-without-replacement bound. Equivalently sample independent bits at density $`q/(D-b')`$ and condition on a binomial mode, at cost at most $`D+1`$. A union over the vertices still leaves at least half the fills.

The total number of words in $`\Omega_v`$ is at most $`2^v\binom DL`$ by choosing the witnessing clique and the remaining edges. For a fixed panel and permutation **before** random exterior filling there are at least

```math
 \frac12\binom{D-b'}q\ge 2^{-1-2b'}\binom DL
 \qquad (25)
```

distinct equiprobable completions. The binomial ratio is the probability of prescribing one particular pattern with $`L-q`$ ones on $`b'`$ positions in a uniform $L$-set of $D$ positions. Each successive prescribed value has conditional probability at least $`1/4`$ eventually. This proves (25) without estimating how often a graph has several witnesses.

Thus the law $\mu$ after all choices is invariant, and even after mixing over arbitrary initial panel probabilities its largest point mass is at most $`2^{1+2b'+v}/|\Omega_v|`$. Partition its support by dyadic probabilities $`(2^{-i-1},2^{-i}]`$, $`0\le i\le r`$, ignoring total mass at most $`2^r2^{-r-1}=1/2`$. Some invariant level $U$ has

```math
 \mu(U)\ge \frac{1}{2(r+1)},\qquad
 \frac{|U|}{|\Omega_v|}\ge
 \frac{2^{-1-2b'-v}}{2(r+1)}\ge 2^{-v^{1+\eta}}.
 \qquad (26)
```

The last inequality uses $`t\le v^\eta/16`$. Every event of uniform probability $p$ on this $U$ has unconditional $\mu$-probability at least $`p/(4(r+1))`$. This also holds for any acceptance rate valued in $`[0,1]`$, by summing pointwise.

### Pay for all words and all weights

Apply (26) to the uniform law on any nonempty subfamily of true panel words at $u$. Its extracted $U$ qualifies in (17). By (18) and the fixed wiring, the resulting positive circuit covers at least $`N^{-F}/(8(r+1))`$ under the spread law. Fix the permutation and exterior fill by averaging, and pull back by (24). This gives a positive circuit of size at most $`N^C+1`$ covering at least that fraction of the original subfamily. By (24) it rejects every false panel through weight $`u+g`$.

Repeat on the remaining uncovered words of this layer. At most
```math
 R=\left\lceil 8(r+1)(n_0+1)N^F\right\rceil
 \qquad (27)
```
copies suffice, since $`2^{n_0}\exp(-(n_0+1))\lt1`$. OR them at total price $`T\le R(N^C+2)`$. Use zero on empty layers. Different steps may use unrelated layouts or entries. This construction is nonuniform. All choices are fixed before the input and no proof search is part of the circuit. Here $`N=\Theta(t^{32/(\epsilon\eta)})`$, so one exponent pays for all orders and starts.

Taking ORs over the layers of any interval of span at most $g$ gives exact positive answers there. Conversely, assume every sufficiently large native order has polynomial positive circuits on all intervals of $`1+\lceil\sqrt{\log_2 n}\rceil`$ weights at native edge length $n$, with one degree. Use this directly at **enlarged** length $N$ on $`[w,w+g]`$ and any admissible single matching. No negative rails occur, so every feasible true placement has $`\sigma_j=1`$ and a zero-price proof. Feasibility fails only with negligible probability. This proves the equivalence, including with the stronger original pointwise reference requirement under redesign. It does not recover cheap proofs inside a supplied entry.

## A common large family defeating full rejection

In (22)–(26) start with the [hard law (5)–(6)](spill.md#a-pair-fixed-before-the-list) at order $t$, and take $`u=\lfloor n_0/2\rfloor`$. The extracted $U$ is fixed **before** the entry, matching pools, menu and prices. For a fully rejecting entry each fixed actual wiring rejects every false old word, by domination by genuine rails without raising any weight. Compose it with any fixed map (24) and the hard flag substitution at order $t$. The resulting positive flag circuit rejects every false flag word. Thus (5) bounds its true probability by $`2^{-\Lambda/8}`$ provided its price is at most $`2^{\Lambda/8}`$, which eventually includes any fixed polynomial. Average the maps. By (26) acceptance on uniform $U$ is at most $`4(r+1)2^{-\Lambda/8}`$ for each wiring. Average the wirings and invert (7). On this same $U$,
```math
 \mathbb E\sigma_j\le
 (1+O(r^{-2}))\,4(r+1)2^{-\Lambda/8}+\exp(-\Omega(r^8)).
 \qquad (28)
```
The same bound up to the survival factor holds for the original cheap-proof probability. This includes the unmodified ordinary list and all its proofs. The exponents are $`\Lambda=\Omega(v^\eta)`$ with the sparse host input, or $`\Omega(v^{\eta/4}\log v)`$ from the published clique input alone. A polynomial union still loses superpolynomially. These lower estimates hold at the orders in (22). For **every** sufficiently large $v$ the same construction works with $`t=\lfloor v^\eta/16\rfloor`$.

The density in (17) concerns the old true graphs. The placement in (18) remains conditioned on the pools. Uniform completions of an enlarged degree vector form a different distribution. In particular (28) neither rules out success on uniform $`\Omega_v`$ itself nor addresses a redesign that rejects only on the required layer.

## Verification

[Masks.lean](Masks.lean) checks identification of the omitted pairs in (20) and both mass inequalities for a heavy level in (26). With [the pinned setup](prefix.md#verification) and `Masks.lean` at trust zero the only axioms were `propext`, `Classical.choice` and `Quot.sound`. [Run the finite checks](masks.py) with `python3 -B masks.py`. They cover 6,104 mask rows, 488 sampling and counting margins, 5,576 level cases and 2,336 small panel graphs. The distributional and asymptotic arguments, use of the external lower input and circuit constructions are outside the formal checks.
