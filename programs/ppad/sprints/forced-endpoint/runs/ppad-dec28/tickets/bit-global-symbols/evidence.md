# Global endpoint symbols on the cycle family

**Candidate for [alternative](../../../../../../OBLIGATIONS.md).** The first unrestricted-support test has a sharp answer. On $r=n+1$ blocks a single global $n$-symbol reply costs exactly $`C_n(n)`$ candidates including rejected tests. For three symbols the cost on four blocks is five. There is **no improvement** anywhere in the ranges below. The general equality at every finite length for every alphabet remains open in this work. There is no claimed lower bound for unrestricted separators.

## What is hidden

Use the unchanged [cycle graphs](https://github.com/amcnamara/research-complexity/blob/8690a75663fcca6ba4c5e52926dfcb83aae8dd85/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-joint-answers/cycles.md#the-family) at locality two, $n\ge3$, with $r$ blocks and $nr+2$ bits per vertex. A hidden index $`z\in D^r`$, $`D=\{0,\ldots,n-1\}`$, fixes one comparison per block. A label gives a word $w$ of first failed comparisons. Validity implies that $z$ avoids $w$ in every position. A canonical label works on exactly the box $`B_w`$ of such indices. Write $`C_n(k)`$ for the minimum number of these boxes covering $`D^k`$, with $`C_n(0)=1`$.

The decoder is deterministic. It must succeed for every index and every legal deterministic reply rule on that index. At most $p$ adaptive functions of the full vertex label, each with $n$ possible outputs, are allowed. Each answer must occur at an eligible endpoint on that input. Different questions may use unrelated endpoints. The same question has the same answer each time. The cost $`A_n(r,p)`$ is the least worst-case combined budget $`L=v+\ell`$ of membership checks and a final list with $`\ell\ge1`$. A hit ends the search. The decoder has no other access to the index, printed description or auxiliary bits. Computation and tree size are free. There is no approximation or distributional qualification.

Set $`k=\max(0,r-p)`$. Reading one failure per queried block and covering the remaining blocks gives $`A_n(r,p)\le C_n(k)`$. The [previous proof](https://github.com/amcnamara/research-complexity/blob/8690a75663fcca6ba4c5e52926dfcb83aae8dd85/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-joint-answers/slices.md) gave equality for at most $n$ completely visible blocks per call. Its example on $n+1$ blocks has no reply preserving a whole slice.

## Findings and proof paths

| Scope | Comparison with the ordinary cover | Proof |
|---|---|---|
| $r=n+1$, all $p$ | Exact equality, including the repeated-digit question | [One call](lines.md), [adaptive reduction](adaptive.md) |
| Any $r,p$ with $k\le n$ | Exact equality for every $n\ge3$ | [Whole boxes](capacity.md), [surplus assignments](surplus.md) |
| $n\ge10^6$ | Exact through $`k=n+\lfloor\sqrt n/50\rfloor`$. For $`Q=\lfloor\sqrt n\log n/3\rfloor`$ and $`n\le k\le2n-Q`$ the cost is at least $`\min(C_n(k),k+Q+1)`$. | [Extra counting rounds](padding.md), improving the [first growing range](offset.md) |
| Three symbols, all $k$ | Exact equality using the three numerical premises below. Through nine and at all sufficiently large lengths, the comparison itself needs none of those premises. | [Small lengths](fibres.md), [induction](ternary.md), [finite certificate](base.md), [eventual proof](eventual.md) |
| Four symbols | Exact through six. At seven the lower bound is $`\min(C_4(7),21)`$, rising to $`\min(C_4(7),22)`$ with support at most five complete blocks per call. | [Finite count](four.md), [first possible support](support.md) |
| Every fixed $n$ | Exact simultaneously for all $p$ outside a set of residual lengths of logarithmic density zero. With bounded ordinary covering density, exact for all sufficiently large $k$. | [Influence and density](density.md), [bounded case](eventual.md) |

More precisely let $`\rho=n/(n-1)`$, $`c_k=C_n(k)/\rho^k`$. The [normalized cost](limit.md) $`A_n(k+p,p)/\rho^k`$ has the same limit as $`c_k`$, uniformly in $p$, allowing infinity. If the limit is infinite this alone gives no ratio estimate. For fixed $n$ the positive lengths permitting any strict saving through $K$ have total weight $`\sum 1/k=O_n(1+\log\log K)`$. The proof uses a necessary local increase of $`\log c_k`$ near any sufficiently large exception. The unconditional assertion concerns logarithmic density.

## Why this tests legal transcripts

* [The exact finite game](adaptive.md#the-finite-game-at-any-length) removes repeated original questions, collects the tested candidates on negative continuations, and propagates losses on **one and the same** hidden index. For one global question, one row from each child's holes must exhibit all digits in a column. Lines of holes in every direction give the contradiction at $r=n+1$.
* For a stronger necessary test, answer every question using one fixed canonical word $w$. This single rule works for every index in its box. Some list $P$ of length at most $L$ must handle at least $`n^k`$ whole boxes, where $`X(P)=\{w:B_w\subseteq\bigcup_{c\in P}B_c\}`$. Seven rows on five ternary positions [cover 174 indices](names.md#checks) but only seven full boxes. The index count alone would misread this example.
* [Capacity and persistence](persistence.md) reduce the largest possible count $`M_n(m)`$ for $m$ rows to at most $`(m-1)^2`$ positions. A saving with $`m\lt C_n(k)`$ requires **strict** excess $`M_n(m)\gt n^k`$. At equality with $n\ge4$, changing witnesses force a partition whose first question reads just one coordinate up to relabelling. For three symbols the separate proof rules out the threshold. Strict excess would suffice somewhere for one persistent adverse name. It has no established converse here for witnesses changing by call.
* [The support classification](support.md) shows that at the first possible support size, a minimum-depth improvement would start with a repeated symbol or with one data digit chosen by an address. The required capacity then rises to $`n(1-2(1-1/n)^n)n^k`$. This is a necessary condition on a hypothetical improvement. A [larger-support example](support.md#why-the-multiplier-cannot-be-uniform-over-larger-supports) has full missing lines in every direction while the analogous multiplier tends to one.

## Uniqueness and supplied information

A unique required colour leaves $`2^{(n-1)r+1}-1`$ eligible vertices per input here. Hiding their names loses the ability to require multiple answers to describe a single designated endpoint. Pairwise overlap permits a common deterministic completion whenever disagreement is free. Its answers need not encode any vertex. Unanimity alone identifies at most a component of the overlap graph.

On the same four ternary blocks with one ternary question, the [five different costs](names.md) are eight for free off-promise completion, five for a witnessed answer, five for a persistent adverse name, three for a helpful designation chosen with the decoder and one for a supplied valid name. The helpful policy already selects an endpoint. For genuinely singleton eligible sets, the sharp condition is $`n^p L`$ at least the number of distinct names. In the original family a name proposed by the decoder still needs checking or inclusion on its list. Supplying certified names, inspecting input wiring, and freely choosing mixed reports are different operations.

With full printed access the distinguished source $s$ gives a valid endpoint $`S(S(s))`$. The forced bit is constant. Any transfer to the proof register would have to account for the information in names and the description, and justify a unique witness or useful designation under the actual allowed reports. No such transfer is claimed.

## Exposure, comparisons and scope of attribution

I wrote [bit-selection](https://github.com/amcnamara/research-complexity/blob/239b40ae67e14d37b9503d9173393baed1771451/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-selection/selection.md) and [bit-joint-answers](https://github.com/amcnamara/research-complexity/blob/8690a75663fcca6ba4c5e52926dfcb83aae8dd85/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-joint-answers/evidence.md). I had considered projected holes. Before comparisons I predicted equality on the first global question, five candidates in the ternary example, and conjectured the full equality. My first adverse test was to mix all $n+1$ blocks without assuming an intact slice. The prediction, subsequent changes of approach and adverse tests were recorded during this work. This is an extension by the same researcher. No independent verification or priority is claimed.

* Adriaensen, Ihringer, Martin and Villagrán, [v1, Section 1 and Lemma 2](https://arxiv.org/pdf/2602.01080v1#page=2), define the ordinary problem in reversed argument order. Their [table](https://arxiv.org/pdf/2602.01080v1#page=4) and [Proposition 8](https://arxiv.org/pdf/2602.01080v1#page=5) give examples and the subalphabet construction. The comparison here charges adaptive functions and rejected tests in addition to ordinary centres.
* The **external numerical lower bounds** used by [the ternary certificate](base.md#numerical-inputs) are $`C_3(7)\ge29`$ and $`C_3(8)\ge44`$ from Brink, [2011, Theorem 4](https://cs.uwaterloo.ca/journals/JIS/VOL14/Brink/brink3.pdf#page=3), and $`C_3(9)\ge68`$ from Kolev and Baicheva, [2013, Theorem 1](https://www.moi.math.bas.bg/oc2013/a21.pdf#page=6) and [conclusion](https://www.moi.math.bas.bg/oc2013/a21.pdf#page=8). I checked the statements and directly verified the matching upper examples. I did not reproduce their exclusions.
* Kuang and Wang, [v1, Lemmas 2.1 and 2.2](https://arxiv.org/pdf/2608.13252v1#page=3), supply the graph construction proved again in [the limit argument](limit.md#ternary-specialization-and-proof-status). Barnes and Jaffe, [v1, Theorem 1.1](https://arxiv.org/pdf/2608.16883v1#page=1), cover side two. Here the required side is $n-1$, so that result does not justify bounded density at $n\gt3$. See also the [earlier internal comparison](https://github.com/amcnamara/research-complexity/blob/4c1e3715f0b0af11c36c39cb23121fe4d72cf689/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-extra-bits/prior.md) for separate supplier and decoder budgets.
* The product influence input is a specialization of Grimmett, Janson and Norris, [v2, Theorem 2.3](https://arxiv.org/pdf/1207.1780v2#page=4), [journal record](https://doi.org/10.1017/apr.2016.46). A fourth-moment proof is included. The [earlier thinning argument](https://github.com/amcnamara/research-complexity/blob/4c1e3715f0b0af11c36c39cb23121fe4d72cf689/metrics/information-dec20/i20-synth-thinning.md) uses a related estimate for independent Bernoulli moves. Its observation and conclusion differ from this use on full and singleton lines.

Search on 29 December 2026 UTC covered the program and cumulative collections, semantic matches and the academic graph. Terms included skirting sets, products of complete graphs, ternary cube covers, inverse football pools, product influences and hypercontractivity. The cumulative local index reported stale coverage. The academic snapshots were S2AG CS v2 of 10 November 2026 with citing years since 2020, arXiv 316 through 25 December and Crossref links through July 2026. Local title coverage missed inverse football pools. Forward and backward checks on the two recent skirting and graph preprints and their preprint identifiers gave no resolved local citation links. The influence preprint lacked a local S2AG record and the journal identifier had one mined Crossref reference. I used the linked primary texts. Other editions, unindexed work and priority remain open.

## Replay and remaining decision

From this directory run

```sh
set -e
python3 -B check.py --lean
python3 -B fibres.py
python3 -B four.py
python3 -B surplus.py
python3 -B ternary.py
python3 -B names.py
python3 -B support.py
```

For the other three Lean files run from the repository root

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-global-symbols
(cd lean && for f in Surplus Names Repair; do
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1
done)
```

[Lines.lean](Lines.lean) checks the line argument and classification steps. [Boxes.lean](Boxes.lean) checks the tree extraction and section inclusion. [Surplus.lean](Surplus.lean) checks both double counts and their iterations. [Names.lean](Names.lean) and [Repair.lean](Repair.lean) check the two coding arguments, overlap and the criterion for repairing a witness. Lean 4.19.0 reports only subsets of `propext`, `Classical.choice` and `Quot.sound` on the 18 printed declarations. The accompanying notes state each set of premises. The finite bounds use integer or rational checks, including the [C++ table](ternary.cpp) through 4,600 rows. The reductions, hand inequalities, asymptotic arguments and use of published inputs are outside the Lean coverage.

The next finite decision is whether, for four symbols and seven residual positions, either of the two [restricted one-call domains](support.md#realizing-both-possibilities) admits a cover shorter than $`C_4(7)`$. An improvement there would be a legal tree with the smallest possible support. More generally the first missing inequality is to rule out $`M_n(m)\gt n^k`$ below the ordinary optimum, or to realize a strict excess with a rule that tolerates changing witnesses. A collection of separate witness choices without a common input cannot settle this question.
