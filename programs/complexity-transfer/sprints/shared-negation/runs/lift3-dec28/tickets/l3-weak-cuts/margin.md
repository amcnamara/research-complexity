# A relative margin costs information on the hits

**Candidate theorem for compare.** Use the [two laws](host.md) on the fixed residual $X,Y$. Fix a balance fraction $\lambda\gt2/7$ up to $1/2$. All constants below are uniform over the circuits, their designs and their independently chosen balanced cuts. For an increasing pair $B\le A$ on the whole cube put

```math
 E=\{A=1,\ B=0\},\qquad u=\mu(E),\quad v=\nu(E).
```

Thus $u-2v$ is exactly the [relative payoff](../../reports/2026-12-29-014629-two-laws.md#experiment). The event proof also works with arbitrary signed implementations, for intersecting two specified answers, or with just one circuit and one answer. For one cut alone we can use any fixed $\lambda\gt1/7$ with the corresponding host constants.

## What is measured

Partition each physical DAG including one vertex per raw input, with the balance measured on the fixed seven ports per terminal. Include the value of every distinct crossing source in the record of its receiver, **including raw bypasses, reused gates and actual returns**. Use fixed positions, counting a repeated value from the same source only once per receiver. One may omit the final replies specified in [the law construction](host.md#a-single-choice-of-two-laws). Operations can be shared between tests and placed differently in their two partitions. No separate price for hypothetical copies is implied.

Index receivers by $j$ (two per cut). Write $R_j$ for the incoming record and $W_j$ for the entire raw input on that receiver's side. Choose arbitrary predictive probabilities $p_j(r\mid w)$ of its record, summing to at most one at each $w$. Define the total description length in bits, possibly infinite, by

```math
 S=\sum_j -\log_2 p_j(R_j\mid W_j).
```

This includes variable lengths obeying the prefix inequality separately for each local input. Predictions may use the laws and the event of interest. There is no need to exhibit an efficient decoder. With the true conditional law under positive hits, the conditional mean is $I=\sum_j H_\mu(R_j\mid W_j,E=1)$, writing $E=1$ for occurrence. With the unconditional positive law the overall mean is $I_0=\sum_j H_\mu(R_j\mid W_j)$. Define $uI=0$ at $u=0$. Conditioning gives $I_0\ge uI$. Entropies are in bits.

**Tail inequality.** For $0\lt\theta\lt1$, any $T\ge0$ and fixed $\beta\gt0$ from the host, there is an exception bound $e_0=2^{-\Omega(P)}$ such that

```math
 u-\frac{v}{1-\theta}
 \ \le\ e_0+\mu(E,\ S\gt T)+\frac4\theta\,2^{(T-\beta P)/2}.        \qquad (1)
```

In particular at $\theta=1/2$ only the mass of expensive **positive hits** matters, up to an exponentially small term for $T\le(\beta-\delta)P$ at fixed $\delta\gt0$. This also works with actual adaptive raw probes as described below.

## Proof

Fix good controls, layout and auxiliary bits as in [the host proof](host.md). The distribution of these exterior choices agrees between signs. Ignore at most $e_0$ positive mass from failures of the common products or constant replies. For every remaining layout choose $d\ge\beta P$ common products. Expose the other labels **under the fair law before conditioning on sign**. For this exposure let $x,y$ range over the two remaining $d$-bit strings and let $\sigma(x,y)=\pm(-1)^{x\cdot y}$ be positive for even full parity. If there are $D$ paths, the two sign probabilities before exposure are $c_\pm=(1\pm 2^{-D})/2$. For each exposure use the fair measure of that exposure in both integrals, then weight the corresponding sign by $1/c_\pm$. Conditioning the exposed strings separately under each sign without the density correction could change the comparison.

**Rectangles of actual hits.** At a fixed joint record $r$ of incoming values let $Q_r$ be all label pairs giving that record and event $E$, including both signs. This is a rectangle $U_r\times V_r$. For two such inputs take the $x$ of one and $y$ of the other. This is a cross in both partitions, even if they use opposite orientations. Along each DAG a gate on either side sees the input and crossing values of its own original execution, by induction in topological order. Omitted replies stay fixed on the whole square. Thus both answers and all recorded values persist. The two crosses prove the assertion. The reasoning allows arbitrary shared producers and repeated exchanges.

The sign matrix has orthogonal rows of squared norm $2^d$, since for any two distinct rows flipping a differing coordinate of the column reverses the product. Cauchy applied to the two indicator vectors gives

```math
 \left|\sum_{Q_r}\sigma\right|\le\sqrt{2^d |Q_r|}.
```

Write $u_r,v_r$ for the counts of positive and negative pairs in this rectangle divided by $2^{2d}c_+$ and $2^{2d}c_-$ respectively. Call the record skew if $v_r\lt(1-\theta)u_r$. Since $c_-\le c_+$, the negative count is less than $1-\theta$ times the positive count. Hence the sign sum exceeds $`\theta |Q_r|/2`$, and

```math
             |Q_r|\le 4\cdot 2^d/\theta^2.                         \qquad (2)
```

All non-skew records together contribute at most zero to the left of (1). We need bound only positive hits in skew rectangles.

**Predicting after seeing local raw values.** For $x\in U_r$ let $a_x(r)$ be the product of the probabilities assigned to the actual incoming records by the two sides owning $x$, one per test. Define $b_y(r)$ similarly on $V_r$. For fixed $x$, the raw inputs to those sides are known from $x$ and the exposure. Their incoming records determine their outgoing records by evaluating the local gates with the fixed replies. Thus distinct possible $r$ have distinct tuples of those incoming records. Summing the product probabilities gives $\sum_{r:x\in U_r} a_x(r)\le1$. The same holds for $y$. Only these two normalization bounds are needed, so the argument even permits joint predictions across the two receivers owning a string if made given that string and the fixed exposure.

For fixed $r$ let $a(r)=\sum_{x\in U_r}a_x(r)$ and $b(r)=\sum_{y\in V_r}b_y(r)$. On pairs with $S\le T$ we have $1\le2^{T/2}\sqrt{a_x(r)b_y(r)}$. Count these pairs, allowing either sign. Applying Cauchy first inside the rectangles and then across them, we get

```math
\begin{aligned}
 \#\{(x,y)\text{ in skew rectangles with } S\le T\}
 &\le 2^{T/2}\sum_{r\ {\rm skew}}\sqrt{|Q_r|\,a(r)b(r)}\\[0pt]
 &\le (2/\theta)2^{(T+d)/2}\sqrt{\sum_r a(r)\sum_r b(r)}\\[0pt]
 &\le (2/\theta)2^{(T+3d)/2}.
\end{aligned}
```

Divide by $2^{2d}c_+\ge 2^{2d-1}$ and average to obtain (1). There is no assumption that a fixed local prediction succeeds on both crosses.

**Adaptive access.** A side may additionally probe the other side's raw input. Record its set of positions and returned values with its incoming record. A repeated read of the same port needs only one entry. Identical such records on two executions guarantee identical replies to each receiving side on the cross. Induction preserves local histories and outgoing records. This covers deterministic private adaptive raw reads with no extra signaling. Any visible requests, timing or other messages that communicate must also be recorded, in a form allowing reconstruction. At most $q=o(P)$ raw reads per receiver add log range at most $\log_2\sum_{i\le q}\binom Pi2^i=o(P)$. All physical gates used still count.

## Consequences by information measure

* **On positive hits.** If $u-2v\gt0$ and $I\le(\beta/2-\delta)P$ at fixed $0\lt\delta\lt\beta/2$, then $u\le2^{-\Omega(P)}$. Indeed $u-v/(1-\theta)\ge u(1-1/(2(1-\theta)))$. Take small fixed $\theta\gt0$ and $T=(\beta-\delta')P$ for small fixed $\delta'\gt0$ such that $I/T$ is strictly below this coefficient by a constant. Apply Markov on the hits in (1). In particular sublinear conditional entropy suffices even at two **different** cuts, and one member of any pair with larger positive margin must be expensive at every balanced cut.
* **Unconditioned.** With $\theta=1/2$ and $T=\beta P/2$, (1) gives $u-2v\le 2I_0/(\beta P)+2^{-\Omega(P)}$. A bounded sum gives $O(1/P)$. A sum $o(\sqrt\ell)$ gives $o(\sqrt\ell/P)$. This uses no bound on negative communication. The same statement holds for the mean of any nonnegative valid length. With $T=\beta P-O(\log P)$ of suitable logarithmic deficit, the coefficient can even be $(1+o(1))/(\beta P)$ at any prescribed inverse-polynomial additive error.
* **Range.** If on positive hits except mass $\xi$ at most $M$ joint records occur, summing (2) directly gives $u-v/(1-\theta)\le e_0+\xi+8M2^{-\beta P}/\theta^2$. At $\log_2 M\le(\beta-\delta)P$ the relative payoff is exponentially small plus $\xi$. For $v=0$ the bound with $\xi=0$ also holds on any subset of hit records. This range bound does not require separate codes.
* **One cut per function, weaker balance.** For $\lambda\gt1/7$ apply the one-cut version independently to $A=1$ and $B=0$ with the *same* laws (choose the host constants for single cuts). The sum of their additive advantages is $u-v$ since $B\le A$. In (1) replacing $v/(1-\theta)$ by $v$ costs at most $\theta/(1-\theta)$ per event. Take $\theta=2^{-\beta P/16}$ and $T=\beta P/2$. This gives exponential additive error plus the two expensive positive masses, hence the unconditional and range consequences with this weaker balance when controlling those events. For the stronger conditional result it matters that the two answers are required **together**.

For example, if $v=0$ and $u\ge2^{-k}$ with $k=O(\ell)$, then $I\ge\beta P-O(\ell)$. Take $\theta=1/2$ and $T=\beta P-2k-6\ell$ in (1) and use $uI\ge T\mu(E,S\gt T)$. This counts forward values and actual feedback together after giving each receiver its own raw data. It does not require any particular auxiliary outputs.

## Which conversions this excludes

These are necessary conditions for the [relative experiment and its signed trials](../../reports/2026-12-29-014629-two-laws.md#from-a-relative-margin-to-the-literal-cap) at `286ea4a5045cc5bb4b229b3f4002f02ecc89fc5b`. For any collection of pairs, even chosen in response to our two laws, (1) averages directly. In particular the conditional-entropy exclusion holds when $I$ **averaged with weights proportional to positive hit mass** is at most $(\beta/2-\delta)P$. The unconditional version averages $I_0$ with the original weights. Pointwise worst-case success guarantees also have to hold in this experiment. No uniform guarantee about the value of a game with all unrestricted pairs follows from a bound restricted to these pairs.

An exact one-bit signed decision of size $s$ with $k$ NOTs, even if all other outputs are discarded, gives positive tests of size at most $s$ each. For actual NOT-input word $p$ in topological order and answer $G$, use

```math
 A_i=[2p+G\ge2i+1],\quad B_i=[2p+G\ge2i+2],
 \qquad A_i-B_i=[p=i]G.
```

Fix guessed complements and fold the producers backward by OR at guessed zero, AND at guessed one, starting from answer or zero. Each NOT is replaced by one binary gate at most. The first differing digit decides the comparison. Both functions may now be redesigned independently. The hits partition positives and miss all negatives. Thus for $k=O(\ell)$ even the **average** $I$ over the index of a positive hit is at least $\beta P-O(\ell)$. Sum (1) over the $2^k$ indices using $T=\beta P-2k-6\ell$ and $\theta=1/2$. For a signed trial distribution with $W=\mathbb E 2^k$ and pointwise relative advantage at least $\Delta\gt0$, weight by $2^k$ then choose a uniform index. Its averaged relative payoff is at least $\Delta/W$, so the averaged exclusions apply as well. This extraction makes no promise about a common placement, shared auxiliaries or a single order across trials.

At the literal $P^8$ cap the following restrictions have distinct consequences, for all sufficiently large orders and on every subsequence.

* If each derived pair admits cuts with $I_0\le h(P)$, some index gives $2^{-k}\le O(h(P)/P)+2^{-\Omega(P)}$. For $1\le h(P)\le P$ this forces $k\ge\ell-\log_2 h(P)-O(1)$. At $h=O(\sqrt\ell)$ this is the lower midpoint. At $h=o(\sqrt\ell)$ it rules out reaching the upper midpoint with bounded slack, and bounded $h$ forces the lower endpoint $\ell-O(1)$. For example $h=O(L)$ gives the intermediate restriction $\ell-\log_2 L-O(1)$. Restricting on-hit information as above even excludes all logarithmic covers in this class.
* For the upper experiment use $s=P^6$. A guarantee $1/M$ against **every** law pair with $M=O(P)$ would permit $N=256PM$ trials, at most $\lceil\log_2(m_0+8M)\rceil$ NOTs with $m_0=\Theta(P/\ell)$ regional indices, and at most
  $`2Ns+2N(N+1)+O(P^{7/2}+(m_0+M)^2)`$ physical gates for the full decision by the cited conversion. At $M=o(P)$ this is $o(P^8)$, hence fits literally. The restrictions above block that guarantee at $M=O(P/\sqrt\ell)$ or $O(P/\ell)$ when $h=o(\sqrt\ell)$, and at **every** $M=o(P)$ when $h=O(1)$. The on-hit bound also blocks all those scales. The same applies to the described signed trials with $W/\Delta$ in place of $M$.
* The obstruction is independent of the fixed polynomial degree, including eight. For tests at another fixed degree $a$ the quoted upper conversion would use $O(P^{a+2}+P^4)$ gates, absorbed at any strictly larger fixed exponent than $\max(a+2,4)$. No degree grows with the desired saving. These are class exclusions only. In particular we obtain **no unbounded gain** for unrestricted $K_8$, at other fixed degrees or on a subsequence.

The first missing implication for an unrestricted lower conclusion is the existence of such inexpensive descriptions for the derived tests of **every** relevant cheap decision, or another obstruction for those that communicate linearly. Arbitrary raw bypasses can have linear information at zero inversion cost. The [reviewed width-seven decision](../l3-review-windows/review.md) already forces this alternative at the known fixed saving. A general extraction forcing sublinear on-hit information for logarithmic NOT count would contradict it.
