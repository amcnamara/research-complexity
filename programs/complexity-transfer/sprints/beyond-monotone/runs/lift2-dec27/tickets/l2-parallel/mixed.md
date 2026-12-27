# Weighted comparisons with arbitrary exceptions

**SUPPORT · circuit · stronger hand deduction.** In the [model of the comparison bound](thresholds.md#model-and-estimate) we may leave $r$ of the parallel NOTs completely unrestricted. At size at most $`P^a`$, for every fixed $`a\gt0`$ there are constants $`c,C\gt0`$ depending only on $a$, the fixed expansion and the source theorem, such that on **every** sufficiently large four-regular host in question

```math
r\le c\,v^{1/10}/\log_2 v
\quad\Longrightarrow\quad
k\ge C P/\log_2 P. \qquad (2)
```

Here $k$ counts the other NOTs, each negating its own nonnegative linear threshold of the original ports. For comparison an unrestricted NOT per port and the ordinary span circuit suffice at some polynomial cap. Neither claim decides whether $`o(P)`$ parallel NOTs suffice.

## A statement about joint dependence

In fact, allow any circuit of physical size $s$ with $b$ binary gates and $h$ NOT gates, $s=b+h$, using the same gates and correctness requirements. Suppose that on the full cube, equality of the following tests on two words guarantees equality of **all** $h$ NOT outputs.

* $k$ nonnegative weighted port thresholds.
* $r$ arbitrary increasing Boolean tests.

Here increasing always means nondecreasing. No circuit cost or monotonicity for a decoder from the tests is required. The tests can be abstract functions. Every gate actually used in the circuit counts. In particular this includes the one-layer claim by taking the producers themselves. In this stronger form the NOTs can even be in series under the specified joint dependence hypothesis.

Use $`q,m,t,c_2`$ and the source lower bound from [one block](thresholds.md#source-used-for-one-block). For any integer $`L\ge1`$ with $`Lt\le c_3 v^{1/10}`$ and sufficiently large multiple of six $t$, there is a constant $`c_4\gt0`$ such that

```math
J=\left\lfloor c_4 v/(Lm)\right\rfloor,\qquad
s\lt 2^{c_2t}\quad\Longrightarrow\quad
24k+rJ\ge LJ. \qquad (3)
```

The constants $`c_3,c_4`$ are uniform in $L,t,v$. Take $`L=2r+1`$ and $t$ as in (1) of the comparison proof. Choose $c$ sufficiently small in (2) to meet the condition on $Lt$. Then $`24k\ge LJ/2=\Omega(v/m)`$, proving (2). For instance, a polynomial separator with a sublinear total of order $`o(P/\log P)`$ in one layer must have **more** than $`c\,v^{1/10}/\log_2 v`$ producers outside the threshold class, even allowing common tests in a joint description.

## Many alternatives, each testing a conjunction

Use $L$ copies of the same subdivided source graph $F$ per alternative, called leaves. Put

```math
R=L(1+q|E(F)|).
```

Choose $`c_3`$ so $`R\le v^{1/10}`$. Take the connected regions and nonadjacent centers exactly as in [the comparison construction](thresholds.md#reusing-the-same-connected-regions), distinguishing a fixed set of $L$ regions. In each alternative independently permute the $L$ special leaf labels onto the distinguished regions, and independently biject all the ordinary labels $`(i,e,h)`$ onto the other $`R-L`$ regions. Here $i$ indicates the leaf. Allocate the triple for each port as before, using the corresponding special label only at the subdividing vertex.

Every triple is requested at most once per alternative. Expected loads for triples containing respectively zero or one distinguished label are

```math
\frac{JLtq^3}{\binom{R-L}3},
\qquad
\frac{JLq^2}{L\binom{R-L}2}.
```

Higher counts of distinguished labels have zero load. These two expressions are $`O(c_4 v/R^3)`$ since $`R-L=\Theta(R)`$ and $`Rq^2=O(Lm)`$. Variance is at most the mean, so again for small enough $`c_4`$ the probability of exceeding any capacity is $`O(R^6/v)=o(1)`$. Allocate distinct centers for all $`JLm`$ ports.

In each distinguished region select one vertex. On the region trees and arms use the common tuple word as in the one-block proof with a prescribed address sum of one at **all** these selected vertices and zero elsewhere. At every center the mandatory tuple is $0000$, the optional tuple is $0001$, and the variable port is $1110$. Choose an alternative $j$. Only its $Lm$ variable ports may be nonzero. Keep one fixed choice of optional ports for both sides. The substitution carries the following two products to promised host words.

* **All leaves positive.** Choose a raw positive below each leaf word. As before each ordinary region receives zero or two selected arms and each distinguished region receives one. Tree completion works simultaneously. All unused addresses are zero. The resulting raw host word is contained in the image. This check involves only addresses.
* **Some leaf negative.** Fix a negative witness for one such leaf $i$. Put the table slopes of its ordinary regions equal to its data bits and that of its distinguished region equal to one. Put **every other slope equal to zero**. Initially use the tables $`(0,u)`$ of the slope $u$ on all chosen edges and zero tables elsewhere. Every permitted tuple outside the allocated centers meets the charge that is one only at the selected vertex of leaf $i$'s distinguished region. This holds also in each other distinguished region, since its slope is zero even at vertices demanding odd address sums. Mandatory and optional tuples always give zero at the centers. Any enabled variable tuple of leaf $i$ gives zero by the negative witness. All other leaves' variable tuples give zero regardless of their inputs. Finally mask both table entries on a set of edges whose boundary is the difference between this **single** charge and the required host charge. This is possible by even parity, independently for each negative witness. The image is contained in the resulting raw host negative.

The number $L$ has no parity condition. The common address sums used for the positive and the temporary charge used for a negative have different roles. No witness is a circuit input. Common edge address flips preserve both checks as before.

## Two counts of changes

Use the [weighted counting argument](thresholds.md#counting-weighted-comparisons-even-with-concentrated-weights) with one flip and one padding choice per **entire alternative**. Its proof only needs the paired port sets, so the expected total number of hits across all alternatives and weighted tests remains at most $24k$. Fix choices with at most this many. Write $B$ for the common word, and $`U_j`$ for the same word with all variable ports of alternative $j$ set to one. In the interval from $B$ to $`U_j`$, only weighted tests hitting $j$ can vary.

Work separately inside each such interval. Start at $`U_j`$. At step $i$, earlier leaves keep their saved positive words, later leaves are all ones, and the current leaf ranges over the raw generator pair. All the positive images are legal by conjunction, all negative images are legal by the single-leaf check, and **both** types are below the current upper word. The assignment of every other port is identical on both sides.

Suppose that every positive at a step gives the same NOT outputs as the upper word. Cut all NOT outputs to those constants. At one layer this suffices. The cut output agrees on positives and can only decrease on a negative since every NOT output there is at least its upper-word value. For serial NOTs also conjoin the cut producer of every NOT whose saved value is zero, as in [the earlier layer argument](https://github.com/amcnamara/research-complexity/blob/1c24fffd0d411e7ca08f80817fd18daacab3ecef/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/layers.md#why-a-chain-suffices-on-this-partial-promise). The positives pass. On a negative passing the additional tests, induct in topological order. With predecessor NOTs fixed, a saved one cannot fall below the upper word and a saved zero is ensured by its test. Thus all saved values agree with the true computation on that negative. This gives a monotone separator of the single leaf with at most $`b+h=s`$ binary gates. All cut producers reuse the original gates. This is impossible at the assumed size.

Consequently at every step there is a positive changing the NOT word. Save that leaf word, making its image the new upper word. The tests jointly determining the NOT outputs must change at least once at each step. On the resulting descending chain each individual increasing test can change at most once. Thus each alternative requires at least $L$ changes, of which at most $r$ can come from the arbitrary tests. Summing over alternatives proves (3).

This argument can also use any uniform bound on the number of **steps** on a descending chain where the auxiliary observations change, in place of $r$. A genuinely arbitrary parallel layer need not have a sublinear bound of the needed order.

## A finite version of the averaging step

For the same constant 24 we can replace integration in the comparison proof by two independent fair coins per alternative and a random order. One coin is the address flip. The other decides whether to insert that alternative's optional set when visited. Visit the alternatives in uniform random order. Use the base after a uniformly chosen number of visits in $`\{0,\ldots,J-1\}`$, independent of all coins and of the order.

For a fixed weighted test, in decreasing order of the paired maxima mark one coin combination per alternative as good. Take the flip putting the heavier set in the optional position, breaking ties in advance, together with the decision never to insert it. The good events are independent with probability $1/4$. Every good index is unselected at every step. Thus the same prefix estimate bounds hits by eight times the number of unselected pivotal sets plus the maximum overshoot. [Prefix.lean](Prefix.lean) proves the pointwise prefix estimate and the bound eight on its mean in this four-symbol model.

To see why the expected number of unselected pivotal sets is at most two, fix the flips and condition after $h$ visits only on the set $S$ inserted so far. All indices outside $S$ are exchangeable for the next visit since the insertion coins and the permutation were independent of the flips. Each has probability $`1/(J-|S|)`$ of being next and then a fresh probability one half of insertion. If $N$ unselected indices are pivotal, the conditional expected increase of the test is $`N/(2(J-|S|))\ge N/(2J)`$. Over all $J$ visits the expected increases sum to at most one. Averaging over $h$ proves the claim. In particular, no hypothesis on numerical weight gaps and no approximation in the circuit model is needed.
