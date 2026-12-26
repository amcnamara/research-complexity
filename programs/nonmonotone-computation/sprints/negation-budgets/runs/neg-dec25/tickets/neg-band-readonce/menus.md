# Choosing the wiring after inspecting the source

A common simulator can fail just because two types of target call for different wirings. One extra bit describing the type can defeat a comparison of two targets. The following argument allows a whole **menu**. In particular it upgrades [the depth-three classification](rows.md) from one wiring to polynomially many.

## Model

At fixed dimension, guard and source budget, publish $M$ entries independent of the particular positive branches. Choose one entry after inspecting the entire one-NOT source, once for all inputs. Each entry can read the raw input and use at most $Q$ positive adaptive sites, each getting both frozen branches at any word computed positively from the raw inputs and earlier replies. Sharing and all other positive processing are free in the lower bound. The sites can be an arbitrary acyclic network, ordered topologically. An entry can also be a distribution of these circuits with that cap, with pointwise success at least $`1/2+\gamma`$ for fixed $`\gamma\gt0`$ on every source assigned to it. Selection costs $`\lceil\log_2 M\rceil`$ bits.

This permits unrestricted inspection for the selection. Any source dependence of the online wiring, preprocessing constants or tap locations beyond the supplied branch interface must be specified by the selected entry. Arbitrary generation of a new circuit for the particular source is a different question.

## A general bound

Let $W$ be an increasing guard on independent data bits. Suppose a law on ordered pairs $`X\subseteq Y`$ has $`W(X)=0,W(Y)=1`$ and satisfies these two conditions for every fixed query word $w$ and all conditioning values of positive probability.

```math
\begin{aligned}
W(w)=1 &\Longrightarrow \Pr[w\subseteq Y\mid X]\le 2^{-\lambda},\\[0pt]
W(w)=0 &\Longrightarrow \Pr[X\subseteq w\mid Y]\le 2^{-\lambda}.
\end{aligned} \qquad (14)
```

Use $`K=2^l`$ addresses on $l$ pairs of selector bits. Each address test $`e_i`$ requires its one prescribed bit of each pair to be on. Write $d$ for the OR of all within-pair ANDs. At $`d=0`$ at most one test holds. If it holds and a larger word still has $`d=0`$, the address stays the same.

Draw an independent pair $`X_i,Y_i`$ for each address. Couple all $`2^K`$ role vectors $`r\in\{0,1\}^K`$ by these **same** pairs. A source for $r$ uses only the endpoint specified by each role. At address $i$ take

```math
f_i^1(w)=W(w)\lor[X_i\subseteq w],\qquad
f_i^0(w)=W(w)\land[w\not\subseteq Y_i].
```

Let $`f_r=d\lor\bigvee_i(e_i\land f_i^{r_i})`$. Use the two positive branches

```math
A_r=W\land f_r,\qquad B_r=W\lor f_r. \qquad (15)
```

They arise by freezing the same NOT in $`A_r\lor(B_r\land\neg W)`$. The result is exactly $`f_r`$, a total increasing function. If $W$ has size $g$ on $m$ bits, direct computation with sharing costs $`g+O(1+K(m+l))`$ gates including the sole NOT. Both branches and the guard are charged. These deliberately simple outputs have small positive circuits on inspection. The example isolates the information required by the interface.

For deterministic exact menus, every integer $`1\le t\le K`$ gives

```math
2^K\le M\left(\sum_{j=0}^{t-1}\binom Kj 2^j
     +2^K\binom Kt(KQ\,2^{-\lambda})^t\right). \qquad (16)
```

**Marking the possible first drops.** Fix a single deterministic entry. For every $r$ simulate that entry on $K$ inputs. Input $i$ uses precisely the indicated selector bits and data $`X_i`$ for role one or $`Y_i`$ for role zero. Its correct answer is $`r_i`$. Mark address $j$ for $r$ if **any** of these runs at **any** site has a query selecting $j$ with $`d=0`$ such that

* for $`r_j=1`$ its data word is high and contained in $`Y_j`$, or
* for $`r_j=0`$ its data word is low and contains $`X_j`$.

Condition on all endpoints visible in this particular source. Every run just specified becomes fixed, even its adaptive queries. The other endpoints remain conditionally independent across addresses. Each mark tests just the missing endpoint there. Thus the mark events are conditionally independent and each has probability at most $`KQ\,2^{-\lambda}`$. The probability of at least $t$ marks is at most the binomial term in (16) without the $`2^K`$ factor. This argument conditions separately for each role vector. It does **not** condition on the compiler's choice of entry.

**Encoding the role vectors that work.** Fix all sampled pairs. Give each successful vector its set of marks and its values there. This is injective among vectors for this entry. Otherwise take distinct successful vectors $r,s$ with the same record and, exchanging the two if necessary, choose $i$ with $`r_i=1,s_i=0`$. Their two inputs at $i$ are ordered, but the answers are one and zero. At the first branch reply that drops the two query words are ordered. This holds by positivity, including for queries that change the address.

The drop requires the lower $`f_r`$ to be one and the upper $`f_s`$ zero. The upper word has no double selector, so both words select the same valid address $j$. Equal roles there are impossible since the pair is shared and the corresponding functions agree. The reverse roles are impossible since $`f_j^0\le W\le f_j^1`$. Hence $`r_j=1,s_j=0`$, possibly with $`j\ne i`$.

* A drop on $A$ requires the lower data query high, hence the upper high too. Its rejection forces containment in $`Y_j`$. This marks $j$ on the lower run.
* A drop on $B$ requires the upper data query low, hence the lower low too. Its acceptance forces containment of $`X_j`$. This marks $j$ on the upper run.

Either contradicts the matching records. With fewer than $t$ marks the possible records give the first term in parentheses in (16). For the other vectors take the expectation of the tail count just proved. Sum this expected bound over the menu, which must cover every vector for every choice of pairs. This proves (16).

**Consequences.** Write $N$ for the final input count. If $K,Q$ are polynomial in $N$, $K$ grows, and $`\lambda/\log N`$ tends to infinity, taking $`t=\lceil K/\sqrt\lambda\rceil`$ gives

```math
\log_2 M\ge(1-o(1))K.
```

Indeed the first term is $`2^{o(K)}`$ by the binomial bound and the second is at most $`2^{2K-t(\lambda-\log_2(KQ))}`$. More quantitatively if $`\lambda\ge\log_2(KQ)+64`$, take $`t=\lceil K/16\rceil`$. The first term is bounded by $`2^{K(H_2(1/16)+1/16)}`$ with exponent coefficient below $`0.41`$ by binary entropy. The second is at most $`2^{-2K}`$. Thus $`\log_2 M\ge K/2`$ for large $K$.

Conversely the $K$ role bits suffice with one site and polynomial positive processing. Evaluate (15) at the input. Return

```math
d\lor A_r\lor\left(B_r\land\bigvee_{i:r_i=1}e_i\right).
```

With no valid address and no double this is zero. At a valid address $`B_r`$ is already the desired answer for role one and $`A_r`$ for role zero.

For randomized entries, assign one successful entry to each source first. For each entry separately take an odd number $`O_\gamma(N(K+1))`$ of independent draws and a positive majority. There are at most $`2^{(2N+1)K+N}`$ source and input combinations in this test family when the endpoints have at most $N$ bits. By the binomial tail and a union bound a fixed choice is simultaneously correct for all assigned sources. Thus (16) applies with the same $M$ and $`Q'=O_\gamma(N(K+1)Q)`$ in place of $Q$. This only enlarges the polynomial call exponent. The role bits upper bound is deterministic.

## Exact polynomial criterion on the original rows

For the [unequal disjoint rows](rows.md), polynomially many menu entries with polynomially many calls exist for all polynomial sources **if and only if** $`\tau=O(\log(n+2))`$. The upper direction already uses one entry and charges all gates. For the converse take any subsequence along which $`\tau/\log n`$ tends to infinity. The law proving (6) satisfies (14) with $`\lambda=\tau/2`$. Indeed if the high query uses an inactive row it cannot lie in $Y$, and the low estimate needs only the active rows.

One can keep the original guard on exactly its given bits, with no extra selector ports. Take $K$ the largest power of two at most $n$. Remove one row with $`W_i\gt d`$ at an optimum in (5). This decreases $`\tau`$ by at most $`\log_2 n`$ by evaluating at the old $d$. Its remaining ports after reserving one clause number at least $`W_i-\log_2 n`$, since log width is bounded by width. Thus there is room for the address bits. Use the reduced guard as $W$ and its new law in (14). Let $q$ be the OR of the reserved clause and take the target $`q\lor f_r`$ with (15) now formed using this target and the **full** guard. Test inputs have $`q=0`$. A first drop forces $`q=0`$ at both queries, so the removed row is false throughout that comparison. Every step of (16) still applies. Unused positions may be fixed at zero on the tests. The source cost is $`O(n^2)`$, and $`(1-o(1))K`$ bits of selection are necessary even at fixed pointwise advantage. The same role decoder works by adjoining $q$.

Duality exchanges the roles of the two branch replies by complementing inputs and dualizing the gates. It preserves menu cardinality, site count and pointwise error. Thus the conclusion also holds in the requested AND of ORs of conjunctions orientation.

This differs from [the earlier address argument for middle layers](https://github.com/amcnamara/research-complexity/blob/5888e8c6d51177bf7457a840a38a8c72f14f206c/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-advice/product.md). Here the source has a single shared NOT with a total output on the full cube. Conditioning on the visible endpoints leaves independent mark events. The encoding of successful vectors addresses adaptive probes at other addresses without assuming that the first drop occurs at the tested address.
