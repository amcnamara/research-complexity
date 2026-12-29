# Which height estimate would charge every residual producer?

Apply the [same physical comparison](laws.md) to the [reviewed pair](../l3-review-projections/review.md) and [reviewed merger](../l3-review-residual/review.md), both as of `742a003ff80d4894f57b6ccc0c96526086a40e6a`. The underlying review pins are `812d6c58bf954295bbc902deddfc45780f44b82a` and `be92ba0c94c3661a3eb96aabe6df069bacb40972` respectively. The pair has outputs $F_-$ and $F_+$, zero on negatives and one on positives respectively. Write

```math
 \ell=\log_2 P,\qquad L=\log_2\ell,\qquad w=\lfloor c\ell\rfloor,\qquad
 R=\lfloor |x|/w\rfloor,\qquad m=1+\lfloor P/w\rfloor,\qquad
 k_0=\lceil\log_2 m\rceil=\ell-L+O(1).
```

Here $c$ is the fixed small constant in the pair. The raw circuit $G$ has $k$ NOTs and $u$ binary gates with $`s=u+k\le P^8`$. Require it correct just on promised inputs in $`Z=\{(F_-,F_+)=(0,1)\}`$. It can be arbitrary elsewhere. The full answer can be

```math
 F_-\lor(F_+\land G).
```

On a positive, $F_+$ holds and either $F_-$ holds or $G$ must accept. On a negative, $F_-$ fails and either $F_+$ fails or $G$ must reject. Every full separator at the cap is a possible $G$. One does not get a lower bound by insisting that a full separator actually emit either reviewed bit.

## Two records without replaying the merger

Let $p$ be the integer of the actual NOT **inputs** of $G$ in any topological order and $f$ its output bit. For a signed decision use all the positive unary thresholds of $`2p+f`$. A threshold at $`2a+1`$ is obtained by cutting every use of a NOT output to the complement of its guessed digit in $a$, evaluating all cut producers once, and sweeping them backwards with the cut answer as tail. Attach the producer by OR at a zero guess and AND at a one guess. At $`2a`$ use constant one as the tail. Until the first disagreement the actual producer inputs are used. The disagreement decides the comparison and equality gives the correct tail. This prices each cut at **at most $s$ gates**, including the sweep. The same first-disagreement argument gives lexicographic monotonicity of the actual word followed by the answer. This is the [earlier conversion](../l3-interfaces/order.md#what-the-test-leaves-open) at `8d4425deedf43343a0c29b6b954e6a9be75ac714`.

Apply this separately to $G$ and the two reviewed bits with their common search for $R$. For the pair, share the cut computation at a given guess and use the two odd tails separately. The following looser size charge suffices. For every raw chain, including chains meeting the gap,

```math
\begin{aligned}
 \text{joint monotone size}
 &\le (2^{k+1}-1)s+O(P^{7/2}2^{k_0}),\\[0pt]
 \text{vector changes}
 &\le (2^{k+1}-1)+2(2^{k_0+1}-1).
\end{aligned}
```

Each projected subchain counts at most the range of the corresponding monotone integer. No ordering between the two records is needed. The decoder sees only the unary bits, takes the three parities and uses the displayed decision. Each parity can be read by binary search on the even positions and selecting the odd position at the leaf. This need only use $`O(2^k+2^{k_0})`$ gates and $`k+k_0`$ NOTs if the pair searches its common even list once. The latter cost is **not** the desired signed upper bound. The virtue of the observation is that it uses the residual circuit directly, including arbitrary errors off its promise, with no logarithmic replay factor in its price.

On an interval of the switch cube wholly in $Z$, the ordered record of $G$ alone suffices. On a fixed-sign chain there it changes at most $`2^k-1`$ times. The same sharper count holds for a full separator on any fixed-sign chain. This version needs correctness on that restricted cube for the extracted lower bound to apply. A theorem only for globally sufficient observations should instead use the full joint record.

## The two target scales

Take $`A=\sqrt\ell`$ or $`A=1`$. A lower bound of $`\Omega(P/A)`$ changes on at least one tested chain of every sufficient joint observation of size $`P^9`$ forces

```math
 k\ge \ell-\log_2 A-O(1)
```

for **every** residual or full separator at the eighth power. Indeed the pair contributes $`O(P/\ell)=o(P/A)`$ changes. On any hypothetical sequence with $`2^k=o(P/A)`$ the joint monotone cost is $`o(P^9)`$ even with $`s=P^8`$. Equivalently, split at $`2^k=P/4`$. Above that split the desired lower bound holds already. Below, the joint cost fits the ninth power eventually and the height inequality forces the stated bound. The same argument uses degree $`a+1`$ for a starting cap $`P^a`$ when $`a\ge 7/2`$. This is a fixed exponent, including for subsequence tests.

A bound for **joint** size only $`P^8`$ would directly give this conclusion for $`s\le P^7`$, and more generally on sequences with $`s=O(P^7 A)`$ by the little-oh contradiction. It would not give this conversion for all saturated circuits. For a lower bound at the literal eighth power with no lost exponent, another sufficient formulation is to permit the three unary lists with each cut individually costing at most $`P^8`$. For a full decision or a test restricted to $Z$, a single list with that individual guarantee suffices. The cuts must be global monotone functions. The [reference counterexample](../l3-observation-height/cones.md) at `128979c9f3766ebd265e26e2909f9d77a3f79d3b` supplies only two comparisons with a reference available in both signs.

More quantitatively, on a chain where $G$ is correct and the sign fixed, if at most $b$ prefixes of length $j$ of its NOT word occur, its word takes at most $`b2^{k-j}`$ values. A guarantee of $`\Omega(P/\ell)`$ changes there would reach the two targets if $`2^j/b`$ grew respectively as $`\Omega(\sqrt\ell)`$ or $`\Omega(\ell)`$. The prefix count must hold on a chain **also** attaining the changes. No bound on arbitrary producers follows by choosing another chain on which a prefix is cheap.

## Testing the upper direction separately

The [reviewed signed construction](../l3-review-residual/review.md#why-equal-totals-are-safe) supplies the three bits and the joint decision with

```math
 h+3\ \text{NOTs},\qquad
 (2\lceil\log_2(h+1)\rceil+3)u+O(P^{7/2})\ \text{gates},
 \qquad h=\max(k,k_0).
```

Thus a residual with $`k\le\ell-L/2+O(1)`$ and $`s=o(P^8/L)`$ gives the midpoint on every order where supplied. A residual with $`k\le\ell-L+O(1)`$ and the same slack gives the stronger upper. Even $`u\le(1/2-\epsilon)P^8/L`$ for fixed $`0\lt\epsilon\lt1/2`$ suffices eventually, since $`\lceil\log_2(h+1)\rceil=L+O(1)`$ in this range. With $`s=P^8`$ the reviewed charge alone gives size $`O(P^8 L)`$, within $`P^{8+\epsilon}`$ for each fixed positive $\epsilon$. A subsequence of residuals gives only that subsequence. These are implications of an existing merger, with no claim that a residual in either range has been constructed.

The earlier fixed-degree lower bound for a full separator uses induced packing, fixed-alphabet Index lifting and rational Tseitin degree exclusion. Applying it to the merger only recovers a lower bound of $`\ell-L-O(1)`$ on $h$, already covered by the pair. A corresponding lower bound on $k$ needs a hard restriction inside $Z$ or a separate argument. The gate and height conversions above use none of those three lower inputs.
