# How many directions of change are needed?

Use [the fixed perfect matching benchmark](faces.md). There are two different questions about signs. The first concerns how many widths can contract at all. The second asks whether the **same** width must alternate between expansion and contraction as its optimizing suffix changes.

## Distinct physical comparisons across prices

In any polynomial-size exact homogeneous graph with $G$ comparisons on $N$ labels select one compatible resolution on every full-dimensional open cell. Let $J$ contain the indices with $`\lambda_i\lt0`$ at some selected resolution. Then

```math
|J|=\Omega(N). \qquad (21)
```

Each index counted below has a negative coefficient at a selected matching witness with an opposing, strictly nonzero row factor. It is possible to make all the counted comparisons strict on one final price, though their signs of influence there may differ.

Use the [small odd-set rows](penalty.md#why-the-shift-is-hard) with constant cap $k$ chosen so the shifted rank on any even $n\ge N/2$ exceeds $2G+1$ for large $N$. This follows from (11) by fixing the exponent after the graph budget. The unshifted rank must exceed $2G$ since the shift adds at most one term. At a price fixing some matching edges with all other labels free, choose for each completion an incident open cell and its selected mask. Every tested price is the old price plus a common small positive multiple of an internal-edge row on the free labels. All earlier strict signs persist.

If no negative coefficient has a positive row factor, [clipping (3)](faces.md#resolutions-and-a-signed-identity) gives a nonnegative factorization of the entire free slack matrix at cost $2G$. So some negative leg meets a strictly opposing row factor. It was tied at the old price since a strict sign would have killed that contribution. The offending row makes that comparison strict. As in [the chain](simultaneous.md#a-chain-that-records-distinct-comparisons), expose this row and then fix its internal matching and one crossing edge. This consumes at most $k+1$ free labels, preserves every strict sign so far and leaves all remaining labels free. Repeat for $`\lfloor N/(2(k+1))\rfloor`$ steps. The charged indices belong to $J$ and can never be charged again. This proves (21). The actual masks showing negativity may be chosen on different prices. The [simultaneous bound](simultaneous.md) has a separate argument.

## Near-cubic incidence, with overlap

At polynomial $G$, for $`\Omega(N/\log^4 N)`$ distinct indices in $J$ one can additionally require

```math
\dim V_i \ge D-O(D/\log N),\qquad D=\binom N2, \qquad (22)
```

where $`V_i`$ is the individual preactivation gradient span. Indeed, take $b$ even of order $`\log N`$, large enough that the ordinary extension complexity of perfect matching on $b$ labels exceeds $2G$ by [Rothvoß, Theorem 1](https://arxiv.org/pdf/1311.2369v4#page=3). Take $`q=\lfloor N/\log^4 N\rfloor`$ disjoint complete graphs of order $b$ and replace their $`p=q\binom b2`$ edges by odd paths on private interiors. [The switch proof (18)–(19)](individual.md#a-random-matching-face-avoids-many-given-spaces) applies literally with this total $p$, using $qb$ branches in the vertex budget. In fact $`qb+4lp\le N/16`$ for large $N$, $`d_0=O(D/\log N)`$, and the rank argument only used the number of other paths and the number of used labels. Their incidence at branches was unrestricted. Thus obtain one product face and one generic exposing price stabilizing every index of rank at most $`D-d_0`$.

Process the $q$ blocks in order. At the current price use all facet prices of the next block, holding other blocks neutral on the section. Transfer each to the first edges of its paths. Complete each column with arbitrary fixed matchings on the remaining blocks. Each resulting vertex has an incident cell giving a selected mask. Unless some negative coefficient has a positive row factor, the clipping argument for [(6)](ancestors.md#local-slack-on-a-face) gives an ordinary lift of that block at cost $2G$. The required negative index is tied at the current price, becomes strict on the chosen test, and cannot be among the initially stabilized indices. Take that perturbation, then resolve the tested block to one of its winning matchings, preserving every strict sign. This leaves the later blocks intact. All the finitely many perturbations can be kept in the initial stability neighborhood. We obtain one distinct index per block, proving (22).

As a result, summing the number of ancestors at each gate capable of contraction costs $`\Omega(N^3/\log^4 N)`$ even after selecting just one resolution per cell in the most favorable way. The sum uses **distinct ordered pairs** of a contracting comparison and its ancestor. It is not a lower bound on $G$. A common ancestor occurs in one pair per charged descendant. For the version requiring all the negative coefficients on the same price, use [(17)](individual.md).

## A fixed sign is enough at each gate

Here is a counterexample to requiring sign reversals, including reversals on formal suffixes. Start with any supplied exact homogeneous matching graph with $G$ hinges. Use $`v_i,A_{ij},c_i,v_0`$ as in [the calculation](faces.md). Write $`a^+=\max(0,a)`$ and $`a^-=\max(0,-a)`$. For each original comparison place two different physical hinges $`r_i^+,r_i^-`$ with the following respective preactivations.

```math
\begin{aligned}
z_i^+&=v_i\cdot w+\sum_{j\lt i}(A_{ij}^+r_j^+-A_{ij}^-r_j^-),\\[0pt]
z_i^-&=v_i\cdot w+\sum_{j\lt i}(-A_{ij}^-r_j^++A_{ij}^+r_j^-).
\end{aligned}
```

Both preactivations equal the original $`z_i`$ on all prices by induction. Here the superscripts on preactivations are copy labels. Return

```math
v_0\cdot w+\sum_i\big((1+c_i^+)r_i^+-(1+c_i^-)r_i^-\big).
```

This gives the original support. The two units cancel in value and make the backward signs strict. In the doubled ordering let $\Delta$ have diagonal entries $+1,-1$ on each pair. Conjugating the collected matrix by $\Delta$ makes it entrywise nonnegative. Similarly multiplying the output coefficients by their diagonal signs makes them strictly positive. For **any** fractions in $[0,1]$ on all gates, even incompatible choices on equal copies, backward induction in (2) now gives

```math
\lambda_i^+\ge1,\qquad\lambda_i^-\le-1. \qquad (23)
```

Each contribution to the signed coefficient has the same weak sign. Equivalently every nonzero path between two fixed labels has sign equal to the product of their two diagonal signs.

Subtract a chosen point of $P$ in the free linear output, append the last hinge and use the strict padding of [the pinned construction](../uniform-cost/cubes.md#from-a-signed-graph). The last diagonal sign is positive. All earlier coefficients in (23) are multiplied by its fraction. Hence at every formal suffix the contracting set is the entire negative copy list or the empty set. No width changes from contraction to expansion. There are $`2G+1`$ physical comparisons in the presentation, $`2(2G+1)`$ inequalities in each lift and a common projection. The unshifted scalar computation uses $2G$. This preserves integer data for integer input coefficients and an integer shift. With explicit rational data, sign splitting and adding one use polynomial bit length, as does the pinned padding. The construction needs no assumption on the number of price ties. Equality of supports recovers every exposed matching face by [the containment rule](faces.md#all-prices-and-the-two-fans), including ties at the last hinge.

Strictly nonnegative original links with a nonnegative readout would allow clipping globally and contradict the ordinary matching lower bound at polynomial budget. Nonnegative links **after sign conjugation** allow (23). Changing signs of hinge coordinates would change the activation rule at the negative ones. Thus the sign conjugation does not produce an ordinary positive lift. This counterexample pays a factor of two and permits equal hinge functions. It does not prove that a minimum graph has fixed signs.

The matrix idea has a direct linear analogue in [Hendrickx, section II, Proposition 1](https://perso.uclouvain.be/julien.hendrickx/availablepublications/CDC14_1669_FI.pdf#page=2) ([CDC 2014](https://doi.org/10.1109/CDC.2014.7039711)), doubling signed interactions in a consensus system. The calculation here tracks tied comparisons, endpoint changes and physical counts in a supplied matching control. It makes no priority claim for splitting signed coefficients.

[The sign test](directions.py) starts with the five-hinge matching example from [the face test](faces.md#a-matching-failure-test), giving eleven hinges after duplication and the last comparison. It checks the value on all 125 prices and the fixed signs on all 177,147 formal masks with entries zero, one half or one. Run `python3 -B directions.py` here. The universal backward-sign argument and both distinct-gate bounds are hand proofs.
