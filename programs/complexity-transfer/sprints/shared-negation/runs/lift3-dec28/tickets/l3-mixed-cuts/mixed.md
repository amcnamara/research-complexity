# One observation of gates where rows meet

**REDESIGN · candidate.** Some information about the addresses survives at gates where different rows first interact. There is a common positive observation, chosen once for the circuit. On simultaneous matches of $m$ sufficiently separated centers, no value of this observation occurs more than $6^m$ times among $16^m$ choices. A separate result below deals with a narrower meaning of mixed gates. A linear number of bits in the observation is compatible with cheap circuits.

Use the [shared-negation comparison](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Fix the labelled ordered split family including matching, constants and singleton charge on the first core vertex. There are $v$ vertices and $P=16v$ tuple ports. Accept every superset of a coherent assignment of binary addresses to the edges. Reject every subset of the allowed tuples of any common two-entry binary edge tables, testing parity of the addressed values against the charge at every vertex. Other answers are free. Circuits are deterministic, nonuniform and exact. Count all $s$ physical gates, including all $k$ unary NOTs, binary AND and OR gates, complements and their producers once each. Inputs, constants, wires, fan-out and depth are free.

## Which gates and which inputs?

Use the actual DAG, with no decomposition supplied. Call a signal *pure* for a row if its input ancestors come from that row alone, ignoring constants and requiring at least one variable ancestor. A *mixed* signal has ancestors from at least two rows. This is a syntactic test. At a binary mixed gate fed by a pure signal, observe its output and, if the other input is mixed, that input too. These are all mixed gate values. This can include gates deep in the DAG where a still pure wire joins a computation already in progress. It does not mean just the least-depth layer.

Use the [common contexts](../l3-redesign/feedback.md) at `e041592aed158357c386462a4df39c8b26a7cb50`. For any integer $r\ge1$ pin both ends of the edges at at most $`r(2^k-1)`$ vertices. This leaves at least $`v-5r(2^k-1)`$ vertices with no incident pin. The pins are chosen once for the circuit and $r$. Choose any $1\le m\le r$ such clean centers at pairwise graph distance at least three. Each choice $`p\in(\mathbb F_2^4)^m`$ of center symbols fixes all their incident edges at both ends. Everywhere allow exactly the tuples consistent with the pins and these choices. This is the **match** at $p$. Every center has a singleton row, and every other row varies with at most one bit of one symbol. The distance condition matters here.

For clarity, the transcript $T$ is the integer formed by the actual NOT inputs in topological order. At a first difference all earlier NOT outputs agree, so $T$ is monotone. Start at all ones and pin any batch of at most $r$ stars strictly decreasing $T$ until impossible. This proves the count above and gives one transcript $a$ on all matches. Below the final saturated word, cutting all NOT outputs to the complements of $a$ and requiring the output and every guessed-one producer computes $[T=a]\land C$, where $C$ is the original answer. Indeed the first mismatch can only be a guessed one read as zero. The comparison costs at most $s$ and is for the proof only. On all matches every cut value is actual.

With the query rows outside the centers held at the match $p$, replace the centers by full rows except for a hyperplane $H$ at center $i$ missing $p_i$. This must reject. Place the normal of $H$ as the edge table slopes around $i$, zero elsewhere. The slopes give a constant sum at every row and the total is odd by the miss. The remaining even offsets relative to the charge can be realized on a spanning tree by working from the leaves inward. Thus the altered word is negative. In contrast, every nonempty center row by itself can occur between a match and the saturated word, by choosing any one contained symbol and the corresponding exterior. All pure center values on a nonempty row therefore agree with the cut evaluation there, even when that row is used with a different exterior in the cut DAG.

## The shared observation

Precompute the following *wiring* once. For each graph vertex, symbol $x$ and one of the 15 affine hyperplanes $H$ missing $x$, consider each mixed binary gate with a pure input from that vertex. Qualify that input if its original local Boolean function is one on the singleton $x$ and zero on $H$. This test uses only the fixed circuit description. At a clean center the preceding paragraph justifies it for the frozen comparison. Observe three bits for the qualifying gates.

1. Take the OR of the AND outputs.
2. Take the AND of the OR outputs.
3. Take the AND of the **mixed** other inputs to those ORs.

Use the usual empty values. No pure input value is observed. Each mixed binary gate has at most two pure inputs, each assigned to only one graph vertex. For each incidence there are at most $16\cdot15$ tests and two lists per test. Thus the whole family of at most $720v$ bits costs at most $960s$ additional binary gates, no NOTs. A repeated source within one list may be used just once. A signal used in many lists is computed only once. This is a single bank for all center choices, all $r$ and all admissible pinnings. Reading only existing mixed values costs no gates and gives at least as much information. Producing the short summaries physically is an additional cost. At saturation $961P^8$ does not certify the literal cap.

For a fixed selection retain just the $720m$ bits for those centers. Let $S$ be a nonempty class of matches having the same retained values. We prove

```math
|S|\le 6^m. \qquad (1)
```

In particular for a uniform match the min-entropy is at least $`m\log_2(8/3)`$ bits, and at least that many distinct mixed sources are needed for the observations. These are simultaneous values in one circuit. No sum over different center sets is involved.

## Where another symbol can help

Fix $p\in S$, coordinate $i$, $x=p_i$ and $H$ missing $x$. Suppose some $q\in S$ has $q_i\in H$. Compare the match at $p$ to the negative above, in the frozen circuit. A required test decreases. No pure signal outside row $i$ can decrease, since other centers become full and the exterior is unchanged. No required pure test at $i$ can decrease either, by comparison with the match at $q$.

Take the first mixed gate that falls. Its decreasing input must be pure at $i$, and qualifies for $x,H$. At an AND its output on the match is one. This is impossible since the first summary at $q$ is zero. At an OR the other input is zero on the negative and must have been zero on the match, by first decrease or monotonicity of the other pure row. All qualified ORs are one on the match at $p$, so also at every $q$ in the class. Whenever $q_i\in H$, **all** their other inputs are one. The third summary then rules out a mixed other input at the falling OR. Thus one particular pure other row supplies zero at $p$ and one on every such $q$. Constant other inputs cannot help.

Write $D_i$ for the projection of $S$ onto position $i$. For $x\in D_i$ call a nonzero normal $d$ relevant if for **each** bit position $j$ there is a $y\in D_i$ satisfying

```math
d\cdot y\ne d\cdot x,\qquad y_j=x_j.
```

Use the corresponding missing hyperplane. The pure other row cannot be a neighbor of center $i$, since such a row sees just one of the four bits and fixed data. It must therefore depend on a different symbol, at some position $l\ne i$. In particular

```math
q\in S,\ q_l=p_l\quad\Longrightarrow\quad d\cdot q_i=d\cdot p_i. \qquad (2)
```

The helper $l$ may depend on the whole word, the position and the normal. This is why one cannot simply bound each projection by four. Without any such external helpers the [finite test](mixed.py) does give four, but direct ORs between different centers are allowed.

## Two orders suffice

For a nonempty $D\subseteq\mathbb F_2^4$ let $d_x$ denote the binary rank of the relevant normals at $x$. The following exhaustive finite lemma uses the first applicable row.

| Case | Condition | Number of sets |
|---|---|---:|
| Small | At most six symbols | 14,892 |
| Rank | Every $d_x\ge3$ | 47,411 |
| Tagged | At most two symbols have $d_x\lt4$ | 3,232 |

Here is the full test behind the table. For each of 65,535 nonempty masks $D$ and each $x\in D$, translate by $x$. Retain each nonzero normal whose odd half meets the translated mask in the bit-zero half at every position, with possibly different witnesses. Starting with zero, for each retained normal adjoin all sums of it with the current span. Its final size is $2^{d_x}$. [The script](mixed.py) caches these computations at the origin and checks all masks. This finite step is computer-assisted.

Classify each coordinate of $S$ by its original projection. At tagged positions partition the words by whether the symbol is one of the at most two exceptional labels, specifying that label if so. Otherwise keep it free. In each resulting nonempty piece use two trees of prefixes on the words, one in an arbitrary coordinate order and one in reverse. At a given word the branch counts at a position are the numbers of possible next symbols after fixing respectively the earlier or later symbols of that word.

At a rank position choose three independent relevant normals for the actual symbol, and at a free tagged position choose four. For each choose one helper by (2). Each helper comes earlier in exactly one order. Thus if $a$ of $d$ chosen equations are fixed in the first order, the two branch counts are at most $2^{4-a}$ and $2^{4-d+a}$. This holds even for repeated helpers. The product is at most 32 at rank positions and 16 at free tagged positions. At small positions use 36 and at fixed positions one.

Give each word two probabilities by splitting uniformly among the available children in each tree. Each law has mass one. The geometric mean of the probabilities is bounded below by the reciprocal product of the square roots of the preceding bounds, while its sum is at most one by Cauchy–Schwarz. This bounds the piece size by a factor of six per small or rank position, four per free tagged position and one per fixed position. Summing over tags costs at most $4+1+1=6$ per tagged position. This proves (1). The method of ordering coordinates has a classical comparison in [Tamo and Barg, Lemma 2.1](https://arxiv.org/pdf/1402.0916#page=2). Here the recoverable data are parities, the helpers can depend on the word, and both orders use the same word.

## Scope at a growing saving

If $2^k=o(P)$, take for instance $`r=\lfloor v/(20\cdot2^k)\rfloor`$. At least $3v/4$ vertices stay clean. Greedy distance-three selection costs at most 17 vertices per choice. Writing $s_i$ for the mixed gate incidences with pure input at row $i$, we have $`\sum_i s_i\le2s`$. At most $v/4$ rows have $s_i\gt8s/v$. Hence $`m=\lfloor v/(40\cdot2^k)\rfloor`$ separated cheap centers are available. Their selected summaries cost at most $3840ms/v$ added binary gates. For a diverging but $o(v)$ choice of $m$ this is $o(s)$, still requiring slack if physically appended. The entire bank fits the cap alongside either $O(P^6)$ implementation in the assigned test at large order.

The bound is on a joint observation, with no guarantee of recovering each address or observing only the NOT inputs. It supplies no independent lower bound for $K_8$. [Lean](Mixed.lean) checks the first-decrease induction and the three-summary implication given their gate hypotheses. The alphabet classification, DAG interpretation, two-order count and gate budgets are separate from Lean.
