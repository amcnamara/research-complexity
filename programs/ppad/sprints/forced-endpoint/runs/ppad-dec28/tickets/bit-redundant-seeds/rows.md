# Adaptive jumps between rows

[Local reconstruction](local.md) · [Controls and charges](exchange.md) · [Checks](check_rows.py)

The [linear bound for fixed probe sets](local.md) extends to a class that allows adaptive jumps to almost any source position. Use fixed target locality $K'$, arbitrary adaptive setup and decoding, an input-independent seed and the original success hypothesis. The restriction here concerns repeated observations **within one row** of addresses. A row contains the eight fields for the two pointers at one source vertex. Every address position, wherever copied into the print, belongs to its original row.

**Result.** Fix the seed, a setup history, any target label and all address positions outside any one source row. Suppose that evaluating both proposals at that label then has the following form on the remaining row. It can probe at most $c$ fresh positions adaptively, followed by a batch of further probes chosen from the preceding information. Count every probe in that batch. The latter set is fixed before seeing any of its new values. The complete evaluation includes all observations of both proposals. Assume this for fixed $c$, with the same capped trees usable on the controls. Then

```math
p+4q+e=\Omega_{K',c}(N).\qquad (1)
```

For example, an evaluation may visit successive rows chosen from earlier replies, reading a batch at each row and never returning. It can also use a fixed number of bits from a row in choosing its eventual batch. The order of visits can vary with every label and run. We count the actual probes in (1). Taking the union of all possible positions before learning **anything** about the other rows can cost far more.

We prove a more general condition below. Full adaptive access remains open. All hypotheses and the proof refer to the [printed fields and source convention](exchange.md#printed-model-and-witness). Reading an explicit description in full satisfies this lower bound.

## A statistic that moves exactly

Set $`\tau=w/4`$ and $`r=2^{K'+1}-1`$. For a filled table $x$ and a row set $S$, run setup and then both whole proposals on a common uniform target label $z$. Let $D_z(x,S)$ count the distinct observed addresses **in bits** in $S$, including setup. Define

```math
W(x,S)=\mathbb E_z\min(1,D_z(x,S)/\tau).
```

If a setup is malformed, complete it deterministically, for example using a fixed width, with the same cap. The expectation is taken after fixing the setup. There is no selection of a successful name in this statistic.

1. For fixed $x$, $W$ is subadditive under unions and $`\sum_j W(x,\{j\})\le(p+2q)/\tau`$.
2. The mean of $W(x,S)$ under uniform fillings is **identical for all prescriptions differing only in $S$**. This includes prescriptions with no corresponding legal input. In fact stop at the $`\tau`$-th distinct observation in $S$, when the value under the expectation is already one. Conditional on an identical setup transcript up to this stop, any subsequently needed uniform label can be chosen identically. Adaptive replay under [the marginal property](coupling.md#exact-replay-for-one-preselected-test) then gives the same stopped law. If the stop falls inside setup, no later information matters.

For an ordered choice use $`S_f=\{r_0,u,v_1,v_2,v_3\}`$ and $`S_g=\{t,u\}`$ from [the exchange](exchange.md#counting-the-three-applications), writing $r_0$ for the other cut row there. Put $`S=S_f\cup S_g`$. Write $X=I_f$, $Y=I_g$, $J$ for the red deletion, $L$ for the blue completion, with a bar for means over their respective uniform fillings. Every table $Z$ in the path below agrees with $J$ outside $S$, so

```math
\overline W_Z(S)=\overline W_J(S)
\le\overline W_J(S_f)+\overline W_J(S_g)
=\overline W_X(S_f)+\overline W_Y(S_g).\qquad (2)
```

In particular we avoided charging the first control for the usual attention to its own cut row $t$.

## Compare one row at a time

Take the following path of tables.

```math
Y \longleftrightarrow J \longleftrightarrow X \longleftrightarrow V \longleftrightarrow L.
```

Here $V$ is $X$ with only $`t\to v_1`$ added. Each step changes two rows, as it adds or removes one edge. Split it into two legs changing one row apiece, by mixing the two endpoint prescriptions for the two rows. This gives eight legs. Each leg has one of the displayed tables as a reference and a possibly inconsistent mixed table at the other end. At every table, including a mixed table, use independent uniform fillings of each prescribed field.

The promised tables $J,L$ have local targets. On $X,Y,V$ we need the affine identity [equation (2) of the reconstruction](local.md#what-locality-supplies) for every specified list of labels it uses. The same spare argument there applies to lists of at most $2r+1$ labels. On $V$ add one edge between blue spares, since the other sink is now blue. Take the indexed blue spares in the half of the blue labels starting with $01$, which has $n$ members. For each of the at least $k/4$ nonzero columns, at least $n-2$ starts yield distinct spares avoiding $v_1$ at both ends. Thus $`(n-2)k/4`$ disjoint pairs of bit positions suffice. We may assume $`p+2q(2r+1)\lt(n-2)k/4`$, since otherwise (1) follows immediately. A list on a reference control can therefore be replayed on a promised table. We impose no target condition on a mixed table.

Define a single function of the label even on the mixed tables. At every $z$ use the majority, component by component, of the XORs in the affine identity over all direction choices, with a fixed tie rule. Use actual, capped proposal replies in those XORs. This definition reproduces the original function on all five reference tables. On a mixed table the definition is independent of which leg is being considered.

## The one-row probe condition

For a leg changing row $j$, fix all other addresses identically and fix a setup leaf with fewer than $`\tau`$ distinct reads in $j$. For each target label $z$ let $U_z$ contain all fresh positions in $j$ that the two proposals together might read as the remaining bits of that row vary. Include every assignment of the remaining bits, including off the fibre. Let $P_z(x)$ be the fresh positions actually read there. We use the following hypothesis, conditional on this exterior and leaf, for the reference law,

```math
\mathbb E_z\min(1,|U_z|/\tau)
\le C\,\mathbb E_{x,z}\min(1,|P_z(x)|/\tau).\qquad (3)
```

Here $C$ is a fixed constant. It suffices that one can choose capped extensions of the proposal algorithms with this property. They must be single algorithms, used consistently on every leg.

The restriction at the start implies (3) with $C=2^c$ at sufficiently large $k$. For a fixed $z$, after the other rows have been fixed, every possible initial branch before the batch fixes at most $c$ fresh positions in the remaining row. Thus it has probability at least $2^{-c}$ by conditional uniformity, since $`\tau+c\lt w`$. The union of its path and batch across all branches covers $U_z$. By subadditivity of the capped cost their unweighted sum of costs is at least the left integrand. Their probability-weighted sum is therefore at least $2^{-c}$ times that integrand. One can use the stated branch model with the entire declared batch actually read, counting those reads even if a computation could finish early.

Declare the leaf unsuitable if the left side of (3) is greater than $1/(16r^2)$. Also stop as unsuitable if setup reaches $`\tau`$ observations in the changed row. On the reference law the total probability of unsuitability is bounded by

```math
(1+16r^2 C)\overline W_{\rm ref}(\{j\}).
```

This follows by the setup part of the capped cost and Markov's inequality after (3). The same setup histories, up to the setup stop, have equal masses on both sides. Suitability depends only on the fixed exterior and leaf.

## A common function and a common name

On a suitable leaf, call a label light if $`|U_z|\le w/(8r)`$. The other fraction is at most $`2r/(16r^2)=1/(8r)`$. Call a fresh position frequent if its probability of occurring in a **light** label's set, measured over all labels, is greater than $1/(4r)$. There are at most $`4r\tau/(16r^2)=w/(16r)`$ frequent positions.

Now the [mixed-assignment argument](local.md#which-positions-can-affect-the-whole-target) applies with only this row variable. Indeed any $2r$ light labels and the setup together use fewer than $w$ bits in the row. They extend to a filling of the reference table with those bits, where the affine identity holds. In particular all reconstructions by light labels give the same value, and at least $7/8$ of direction choices have only light labels. Hence that value is exactly the majority function defined above. For an infrequent bit there is a reconstruction avoiding it, since $`r(1/(8r)+1/(4r))\lt1`$. Equality along the one-bit chain proves that the majority function is determined by the exterior, setup and frequent bits. The definition by majority is needed to make the same function available on the next leg, where the set of light labels can be different.

Choose a canonical nonzero endpoint of that function by a fixed order. For missing endpoints or a failed source use a fixed auxiliary convention. At this name run the original capped test and decoder, retaining their entire transcript, including the report. On a mixed table the raw test may disagree with the majority function. It is only a deterministic experiment there. On every successful promised word it is the correct test at the unique endpoint.

Couple the exterior, setup, and frequent bits identically. Except on an unsuitable history this gives the same canonical name and majority function. Replay the subsequent test until it ends or would reach $`\tau`$ distinct fresh probes in the changing row after setup. The total number of bits needed in this row is below $`2\tau+w/(16r)\lt w`$. Thus on a suitable leg either the full transcripts agree or both tests reach this last threshold. The statement only uses the finite stopped-tree coupling. In particular either endpoint can be the starting point of the leg.

## Join the eight comparisons

Glue the couplings by their common uniform marginals on each successive table. This is possible by conditional sampling given their shared filling. A union bound and (2) bound the probability of any unsuitable leg by

```math
8(1+16r^2 C)
\left(\overline W_X(S_f)+\overline W_Y(S_g)\right).
```

On the two filled controls mark the rows with at least $`\tau`$ fresh post-setup probes of their canonical test. Let the probabilities of marks on $S_f$ at $X$ or $S_g$ at $Y$ be $H_f,H_g$ respectively. If both miss and every leg is suitable, proceed from each control towards $J$. The changed rows are contained in the corresponding monitored set. Thus the tests replay to $J$, with identical transcripts along each route. The two routes have the same transcript at $J$ by the canonical choice there. In particular the transcript at $X$ also avoids a mark on $t$ because the transcript from $Y$ does. Now the route from $X$ to $L$ changes only $t$ and the three blue spares. The same transcript replays all the way to $L$.

Both successful reports cannot coincide. Average the resulting necessary loss over coins and ordered choices. Each side of the two promised tests has failure probability at most $1/3$. The four charges per item from [the exchange count](exchange.md#counting-the-three-applications) apply also to nonnegative row weights, by subadditivity of $W$. Therefore

```math
\frac13\le
\frac{4(4q+e)}{\tau(n-2)}
+8(1+16r^2 C)\frac{4(p+2q)}{\tau(n-2)} .
```

This proves (1) under (3). The whole argument leaves the size of the failure sets of names unrestricted.

## Preliminary reads within the comparison

One can relax (3) without requiring the transformation to reorganize its setup. For the fixed exterior and leaf, choose any common decision tree exposing fresh positions of this one row. It may depend on the exterior and the two tables of this leg. It does not see the label. Write $J_0$ for its number of distinct fresh reads. Stop as unsuitable if this reaches $\tau$. On each remaining leaf of this tree take $U_z$ only over the assignments compatible with the new information, excluding positions already read. A sufficient replacement for the left side of (3) is

```math
\mathbb E_x\left[\min(1,J_0/\tau)+
 1_{\{J_0\lt\tau\}}\mathbb E_z\min(1,|U_z|/\tau)\right].
```

This expression must still be bounded by the **original** right side in (3). The preliminary tree is extra information for the coupling proof, paid for by this inequality. There is no free access to these bits in a proposal evaluation. For example, when all labels read a common index of arbitrary length and then each selects a batch using it, reveal that index first. The modified condition holds with $C=2$ since both terms are bounded in expectation by the clipped actual read count.

Indeed we can couple the preliminary tree exactly through its stop. Markov's inequality with the same $1/(16r^2)$ threshold now covers both this stop and excessive remaining sets. The common extension of up to $2r$ light queries fixes fewer than $2\tau+w/4$ bits per row. Replaying the name after coupling the frequent positions requires fewer than $3\tau+w/(16r)$ positions in that row. Both are below $w$. Hence all preceding bounds hold unchanged. There is no need to choose the same preliminary trees on two different legs. The majority definition on their common table is unchanged.

## First gap

For a fully adaptive proposal, even after fixing every other row, a sequence of bits in one row may index many alternative disjoint sets of later reads there. In that case (3) can fail for these trees. Counting those alternatives as if all were read in one evaluation would change the resource in the question. The open issue is whether one can transfer the relevant replies at the actual path cost in this case.

## Checks

[check_rows.py](check_rows.py) compares 6,536 conditional means of capped observations on three small parity rows with adaptive jumps. It checks 800 branch charges for an adaptive choice of the final batch. It also constructs 8,616 paths through control and promised tables with four through six active red vertices and tests all 16 orders for switching the two rows on each of the four steps. For the order test it keeps all possible continuations of a threshold pattern, enforcing equal traces below threshold and simultaneous hits at threshold. With no charge to either control, only the all-light pattern can continue all the way.

[The reconstruction lemmas](Completion.lean) apply separately to each suitable leg. The clipping identity, law of each branch, common majority definition, joining of the conditional couplings and application to the graph family are hand arguments. The finite checks test individual claims at small sizes. They provide no verification of arbitrary code producing proposals.

```sh
python3 -B programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-redundant-seeds/check_rows.py
```
