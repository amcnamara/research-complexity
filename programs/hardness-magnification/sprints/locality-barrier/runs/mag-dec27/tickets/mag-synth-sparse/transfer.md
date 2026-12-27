# Exact sparse membership from a parity detector and block checks

**Locality comparison.** The scale in [the supervisor's decision calculation (1)](https://github.com/amcnamara/research-complexity/blob/7aa97e4a4d0f6ac1a92eb561f8015489e88172f1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-083944-decision.md) follows by composing earlier ingredients, with no assumption on the complexity of the sparse sets. The relevant source for the first step is a small-distance **detector**, before its conversion to a binary circuit. For the last step one needs the test against a **common** positive, even when the input is negative. Neither a general linear-size binary preprocessing bound nor a promise of negligible error alone yields these prices.

## Model and return

Let $`N=2^n`$, $`B=\Theta(n^4\log n)`$, $`L=N/B`$, and $`1\le H=O(n^2\log n)`$ an integer. For every sequence of sets $`Y_n\subseteq\{0,1\}^N`$ with $`|Y_n|\le 2^H`$ there exist **one language** and a nonuniform circuit family deciding membership on every input. Write $`Y=Y_n`$. All calls return a single bit. Counting every call as a gate, we can take

```math
\begin{aligned}
Q&\le (4+o(1))L,\qquad A\le B,\\[0pt]
W&\le (4+o(1))N,\qquad
J\le (2+o(1))\frac{n}{\log B}.
\end{aligned}
\qquad (1)
```

Here $Q$ counts queries, $A$ bounds fan-in including headers, $W$ counts pin occurrences, and $J$ bounds the number of oracle gates on any path. Besides these queries only two shared ordinary constants are needed. Logs are binary except $`\ln`$. Round a real arity cap down. One may pad the bound on $H$ upwards, for instance when $Y$ is empty. This is a gate and wire calculation. No optimality of the displayed leading constants is asserted.

For exact MCSP use the inner size bound $`s=n^2`$ with paid binary AND and OR, NOT and constants, free fan-out, inputs and output choice. Ordered descriptions of at most $s$ gates number $`2^{O(s\log(n+s))}`$, so the same construction applies. It never receives or has to deliver a vector of the block projections on arbitrary inputs.

## The two sources and a direct derivation

1. [Fan, Li and Yang, TR21-125, Section 5.3, Lemma 5.6](https://eccc.weizmann.ac.il/report/2021/125/download/#page=22) use a bipartite graph with input degree three giving a depth-one layer of XORs. For some constant $`0\lt\epsilon\lt1`$ it detects every nonzero difference of weight at most $`\Theta(N^\epsilon)`$ with $`\Theta(N^{1-\epsilon/2})`$ outputs. Their [Lemma 5.5 proof](https://eccc.weizmann.ac.il/report/2021/125/download/#page=21) adds sampled raw positions to distinguish distant pairs. We fix a successful graph and use the actual miss probability to cover a given set of pairs. The proof below gives separate parameters and balanced right degrees directly.
2. [Chen, Jin and Williams, FOCS 2019, Theorem III.4 and Algorithms 1–2](https://conferences.computer.org/focs/2019/pdfs/FOCS2019-7pBwCpNH4Mz2L4MJWVl6Xp/5ScL7GgiEnHPjewpfISl0N/B38JapkkBgqolhJJCWLrC.pdf#page=8) use a map injective on the positives and check one raw chunk against each reported identifier. We use their consistency argument with a larger chunk and a cheaper first map in the model of (1). Here is the full count, including how to obtain a short common identifier.

### Nearby pairs

Take $`F=2^{\lfloor n/10\rfloor}`$, $`m=N/F`$ and $`R=\lfloor N^{1/5}\rfloor`$. Partition the positions three times into $m$ groups of size $F$ by independent uniform permutations. Take the parity of every group. For a fixed nonempty difference support of size $`j\le R`$, a miss requires even occupancy of every group, hence even $j$. In one permutation its positions can then be paired within groups. There are at most $`j^{j/2}`$ possible pairings. For each prescribed pairing, expose its pairs successively. Given the past and the first position of a pair, its partner has probability at most $`F/(N-j+1)\le 2F/N`$ of being in the same group. Thus the probability of missing **any** such support in all three partitions is at most

```math
\sum_{2\le j\le R}\binom Nj (2jF/N)^{3j/2}
\ \le\ \sum_{2\le j\le R}\left(2^{3/2}e\sqrt{RF^3/N}\right)^j=o(1).
\qquad (2)
```

Fix three partitions with no such miss. They can be chosen independently of $Y$. This is a direct existence proof for the particular detector used here.

### Distant pairs and a common identifier

Sample $`u=\lceil(2H+2)N/R\rceil`$ raw positions independently with replacement. For a positive pair differing in more than $R$ positions, the probability of missing every difference is at most $`\exp(-uR/N)\le2^{-2H-2}`$. A union over fewer than $`2^{2H}`$ pairs fixes a successful sample. The vector $`z(x)`$ of the parities and sampled raw bits has length $`M=3m+u=O(N^{9/10})`$ and is injective on $Y$. Sampling here means choosing fixed wires once.

Take $`h=2H+2`$. For two different vectors, $h$ independent uniform binary linear forms on $M$ bits agree with probability $`2^{-h}`$. Another union over positive pairs fixes a map giving an $h$-bit identifier $`f(x)`$ injective on $Y$. Crucially $`hM=o(N)`$. Even the full matrix of these last linear forms fits the wire budget. Taking dense forms directly on all $N$ bits would lose this saving.

### Exact block checks

For every chunk $i$ of raw bits use the predicate

```math
P(n,i,v,w)=[\,\exists y\in Y:\ f(y)=v\ \land\ y|_i=w\,] .
\qquad (3)
```

Query it at $`v=f(x)`$ and $`w=x|_i`$, then AND all the answers. All checks pass for a positive by taking $`y=x`$. Conversely if all pass, all the witnesses are in $Y$ with the same identifier. They are the same word, which agrees with $x$ on the covering chunks. This proves exactness even when a negative shares the identifier of a positive. Agreement of arbitrary separate projections would be insufficient. The predicate in (3) is an arbitrary truth table in this model.

## Counting bit gates, repeated pins and depth

Fix one language with tags for parity, AND and the check in (3). A header of $`c=O(n)`$ bits gives the operation, unary $n$ with terminator, and a chunk number in $n$ bits, with unused fields fixed. The selected maps, chunk convention and $H$ for that length may be part of the fixed language. For (3) it knows how to parse the first $h$ data bits. Other operations can use the remaining query length as fan-in. Use two constant gates, charging every header pin. The data edges only use raw inputs and earlier answers. No gate has to send a truth table, a matrix, a permutation or a sample list as an additional operand. This is the order of quantifiers $`\forall (Y_n)\,\exists O\,\exists(C_n)\,\forall n\,\forall x`$.

Put $`b=\lfloor B\rfloor-c`$ and $`a=b-h`$, both $`(1-o(1))B`$. Take chunks of length $a$, shortening the last. For $`z\ge2`$ a $z$-input parity or AND can use a tree of arity at most $b$ with $`\lceil(z-1)/(b-1)\rceil`$ calls and depth $`\lceil\log_b z\rceil`$. Expand shallowest leaves into $b$ children, shortening the final expansion to stop at $z$ leaves. Each full expansion gains $`b-1`$ leaves and expansion at depth $d$ starts only after reaching $`b^d`$ leaves. Pass singletons for free and use a shared zero for an empty parity. For each tree the data pins are at most $z$ plus its count of calls, since each internal result feeds at most one subsequent tree vertex.

* The $`3m`$ group parities use $`3N`$ leaf occurrences, at most $`3N/(b-1)+O(m)`$ calls and depth at most $`\lceil\log_b F\rceil`$. Their rounded cost is small because $F$ grows faster than any fixed power of $n$. The sample uses no gates.
* The $h$ linear forms use at most $`hM`$ leaf occurrences in total, at most $`hM/(b-1)+O(h)=o(L)`$ calls and depth at most $`\lceil\log_b M\rceil`$. This price includes every repeated use of a detector answer or sample bit in the matrix.
* The $`p=\lceil N/a\rceil=(1+o(1))L`$ simultaneous checks use $`N+ph`$ data pins, with the entire identifier repeated in each. Their conjunction uses $`o(L)`$ more calls and $`O(L)`$ pins.
* The header pins cost $`cQ=o(N)`$. The sum of the first two path bounds is at most $`\log_b(FM)+2=\log_b N+O(1)`$. Add one for the checks and $`\lceil\log_b p\rceil`$ for their conjunction.

This proves (1). All width and depth estimates apply for sufficiently large lengths, with any finite exceptions handled separately. These are also the orders for the [one-language locality model of Chen et al., Definition 11](https://arxiv.org/pdf/1911.08297v1#page=13) in the general circuit class. A single *language* does not restrict the number of *layers*. Nonadaptive block checks still follow a shared computation of their argument.

For a nonempty $Y$, ignoring $k$ input bits gives at least $`2^k`$ positives from any one positive. Thus at least $`N-H`$ inputs matter. In the all-query model with only shared constants this forces $`W\ge N-H`$, $`AQ\ge N-H`$ and $`A^J\ge N-H`$. The order in (1) is consequently tight under the arity cap. The last inequality concerns the stated model with no unbounded ordinary computation between queries. The calculation supplies no comparable improvement for ordinary decision circuits.
