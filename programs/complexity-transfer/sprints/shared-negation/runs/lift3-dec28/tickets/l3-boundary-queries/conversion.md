# Consequences for a one-bit conversion

Use the [fixed budgets and square](residual.md) on the original two closures. The extraction is unrestricted. The NOT consequences below are for specified conversion classes. In all of them the final decision can use wholly different gates from the reviewed pair.

## Try the cheapest decisions first

For a fixed installation and a **known failed** permission setting the test is easy. Let $a_i^b,c_i^b$ be the two active ports on each side at comparison $i$, indexed by the bit $b$ put on the corresponding path. The monotone test

```math
 \bigwedge_{i=1}^d \left((a_i^0\land c_i^0)\lor(a_i^1\land c_i^1)\right)
```

costs $4d-1$ gates and no NOT. It works on this square. It even extends to a positive-sound filter at linear cost. Take the union of the port sets throughout the square. Add an OR of every port outside that union to the answer. On a positive inside the union the first piece still fails by monotonicity. Thus the tree bit is one, and every comparison has a common enabled active bit. Outside, the filter passes automatically. The input word of NOTs on this test can be empty. An argument counting a fall for every exposed disagreement fails on this decision.

The [common failure argument](residual.md#defeating-positive-sound-filtering-before-fixing-the-exterior) prevents preselecting even a polynomial bank of such monotone filters to handle every failure. Its order of quantifiers is essential. We choose the partition, then the installation, then allow the filters, and **then** choose the failed setting. The communication conclusion itself holds after a new implementation chooses another cut.

For the entire installation with all permissions variable, obtain the hard bit by fixing one mismatched pair in the [width-seven full decision](../l3-review-windows/review.md) and varying only the permission wires. OR this answer with the displayed monotone test. This costs $O(P^6)+4d$ gates, with $k\le\lceil\ell\rceil-17$ for the [supplied selector](../l3-scalar-decoder/selector.md). The full decision itself can always replace any proposed conversion at that fixed saving. Both fit $P^8$ eventually. This check explains why a charge on prescribed replies, or on a circuit computing both local tests and then returning a residual flag intact, would be insufficient. We charge any circuit for the final sign. These controls do not achieve an unbounded saving.

## Physical width even with all NOTs removed

Use the ordinary undirected wiring graph with one vertex for each port and physical gate. Keep unused ports as isolated vertices. Constants may be duplicated locally. Remove the $k$ NOT vertices with their incident edges for the width calculation only. Write $w$ for the treewidth of what remains. Then

```math
                          w+1+k=\Omega(P).                       \qquad (1)
```

Here and below an implicit constant depends on the fixed host. To prove (1), suppose the width plus $k$ were an arbitrarily small fraction of $P$. Give the $3m$ designated port vertices in [the test](residual.md#statement-on-the-physical-dag) unit weights. A tree decomposition of width $w$ yields a bag whose deletion leaves components of weight at most half the total. Assign each weight to one bag containing its vertex and move toward a heavier-than-half component until none exists. The connected subtree property puts any remaining graph component within a single remaining tree component.

Repeat this deletion in components heavier than $m/12$ until all are lighter or equal. Only a constant number of bags is needed. Each round halves the maximum for components still requiring a split and there are at most 36 such components per round. Together with the NOTs the deleted set has size $O(w+1+k)$. Combine whole remaining components until first reaching $4m/3$ weight. There is enough weight and the overshoot is at most $m/12$. Put every deleted vertex on the other side. The cut is balanced as required. Each deleted operation contributes at most its two input sources and one output source to the crossings. All other crossings are absent, giving at most $O(w+1+k)$ sources against the linear lower bound. This proves (1).

The argument continues to work if signals **known constant on the entire square** are supplied instead of their computations. Remove their circuits only up to the first retained use shared with another computation. For instance one may cut off the regional and selected weight answers at their output wires. A positive-sound monotone bank can be removed the same way using the hard choice of exterior. For this version choose the cut on the retained DAG with the specified replies removed before fixing the square. Its underlying graph still has a vertex for each raw input. Cutting a wire fixed only on the matches could change the answer on the crosses.

Thus even the binary part of a successful redesign at logarithmic NOT cost must have linear treewidth in this convention. Treating each occurrence of a free raw source as a new independent terminal would invalidate the proof. This is a communication extraction for arbitrary circuits. A high-width monotone network can itself be inexpensive.

## Forward information and actual replies together

Fix one balanced partition. Write $K=2^k$. The following class permits unrestricted internal computation on each side and arbitrary sharing. It suffices that on each of the test squares the actual joint crossing values have a description consisting of

* $r$ bits of unrestricted data, including any bypasses outside the next description,
* $R$ nonnegative integers of sum at most $M$.

Just existence of the description is required. Decoding and encoding need not be efficient. It can describe the entire computation across the cut in both directions in time order, using earlier values for later ones. Signed data can be represented by positive and negative parts at the corresponding price. The description must determine the **joint** record. One may describe returns conditional on forwards already recorded, or vice versa. Describing each conditional on an unrecorded other does not suffice. In particular any forward implementation using $f$ raw bits followed by a bank describing the actual returns satisfies the hypothesis with $r=f$ plus its other unencoded bits. The same physical source or common count need be included just once.

Allow also a relaxation. Each side can probe the other side's varying raw input directly at adaptively selected positions, in addition to the described transmissions. Charge at most $q$ distinct label coordinates queried in total on each match, allowing repetition. A probe gives its raw bit to the requester. If the address or timing is itself a message to the other party it must be included in the transmissions. Standard physical crossings already account for all bypasses without this probe option. On the matches,

```math
 2^d \ \le\ 2^r\binom{M+R}{R}
             \sum_{j=0}^{\min(q,d)}\binom dj 2^j .                  \qquad (2)
```

Indeed $R$ counts of total at most $M$ can be completed by one slack count to sum $M$. To their description append the union of probed varying coordinates and their matched values. A varying raw port is a known literal of one such coordinate. Equal descriptions on two matches make the crossed execution on each side identical to that side's original execution. Induct through the gates or protocol actions. At each probe the same coordinate is selected and its original answer is available from the other input because the two matches agree there. Fixed data always agree. This contradicts rejection, proving (2). The argument needs no read restriction inside either side. With no probes (1) of [the square proof](residual.md#statement-on-the-physical-dag) also lower bounds the min-entropy of the actual feedback left after any forward width bound.

This class includes a scheme where counters for at most a constant number of quantities per possible transcript are shared across all regional tests, updates, retained labels and later corrections. For example each port could contribute bounded total multiplicity among the counters in both directions, even if its destinations vary with data and earlier messages. Threshold flags or encodings derived from the resulting totals can have arbitrarily large fan-out. If partial totals escape before the final sums are determined, the description must cover those too. The number of gates implementing a count does not bound the information released by its partial sums.

## Scaling at one exponent

Let $r+q=o(P)$, $R=O(K)$, all constants fixed independently of the saving. The probe term has logarithm $o(P)$ by the binomial estimate, since $d=\Theta(P)$. For $R\ge1$ use

```math
 d-o(P)\le R\log_2\!\left(e(1+M/R)\right).                        \qquad (3)
```

The right side is increasing in $R$. The case $R=0$ is impossible.

1. For $M=O(P)$, any $K=o(P)$ makes (3) impossible, since $z\log(1+1/z)$ tends to zero as $z$ tends to zero. Thus $k\ge\ell-O(1)$ **in this class**, including any subsequence. The same NOT bound holds with a balanced separator of size $O(K)+o(P)$ in the retained graph of (1).
2. Even $M\le P\ell^c$ for any fixed $c\ge0$ forces $K=\Omega(P/L)$, hence $k\ge\ell-\log_2 L-O_c(1)$. Indeed for $R\le\delta P/L$ the right side of (3) is at most $\delta P(c+o(1))$ for any fixed $\delta\gt0$. Choose $\delta$ small. In particular $k\le\ell-L/2+O(1)$ and the stronger upper target $\ell-L+O(1)$ both fail. At the half saving the available log range is $O(PL/\sqrt\ell)=o(P)$. At the full saving it is $O(PL/\ell)=o(P)$.
3. More generally $k\le\ell-L/2+O(1)$ forces $`M\ge P\,2^{\Omega(\sqrt\ell)}`$ with these other allowances. Substitute $R=C P/\sqrt\ell$ on the right in (3) and solve for $M$. At $\ell-L+O(1)$ this gives $M\ge P^{1+\Omega(1)}$. These are necessary total count ranges. They give no comparable lower bound on binary gates.

Both lower exclusions hold already at $P^8$ and at every fixed degree, on all sufficiently large orders under their respective restrictions. They are unbounded improvements over $\ell-L-O(1)$ **only with the stated hypotheses**. They allow arbitrary extra gates within the two sides. With arbitrary signed reports it is the joint description test that matters. There is no lower implication from the small number of external answers.

## The missing step and an escape at the half saving

The first missing premise for a general NOT lower bound is the existence of one balanced cut with such a description. A bound on $K$ alone places no limit on raw crossings. Even imposing $O(K)$ integer registers without controlling their range would be insufficient. On one fixed square group the forward $d$ bits into blocks of $h=\lceil\sqrt\ell\rceil$ and send their binary values. This uses $\lceil d/h\rceil$ integers of total at most $\lceil d/h\rceil(2^h-1)$. At $h=\lceil\ell\rceil$ the same experiment has the other target's number of registers. The binary representations are the raw bits themselves. Send their opposite rails as well if the receiver is positive, doubling the allowances. Equality then has the linear gate price above, with no NOT. Even unary representations of these registers fit a fixed polynomial on these inputs by enumerating the $2^h$ patterns with the two rails and ORing the corresponding terms for each cut. The naive bound $`O(d\,4^h)`$ fits $P^8$ at both choices. This is a restricted experiment. It does not decide the remaining promise globally.

Consequently the unrestricted extraction forces simultaneous communication on actual executions even after auxiliary outputs are discarded. It excludes compression by bounded total mass at the target scale. It supplies **no** general way to turn every shared positive network into such a compression. Neither an unconditional saving nor an unconditional sharpening of the Lift2 NOT lower comparison follows.

## Verification

[Residual.lean](Residual.lean) checks the terminal count, the Boolean junction identity, the common-failure inference given a separation, injectivity by induction for arbitrary topologically numbered wires, and the description cardinality bound. [residual.py](residual.py) uses a one-bit arm in place of the hard piece. It checks 168 configurations, 70 full table covers, 168,600 small regions, 2,054 balanced assignments of side counts to triples, 48 counter ranges, 44 probe ranges and 10,920 comparisons for the easy filter. The host embedding, application of the lower premises, communication interpretation, tree decomposition argument and asymptotic consequences are hand proofs.
