# Recovering a whole group from the ordered pairs

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · candidate.** In the [positive matching examples](../cc-moment-selective/hidden.md) at `54a57813c113017393be6f9b8a14b7be938906f2`, the loss of an entire group can be read from the pairs, including after arbitrary relabeling. More precisely a polynomial circuit gives a list of valid word inequalities including one for each group, with the right weight and **all** the correct centers together. Its proof on the substituted words works for arbitrary choices of the zero padding in that construction. For the padding rule of the [concrete arrays](../cc-moment-selective/hidden.py) at the same revision, there is also a polynomial linear lift serving every word. The two guarantees use different information.

## Two thresholds and a signed sum

Write $`q=Gm`$, $`r=2qm`$, $`k=3r`$, $`m\ge3`$, $`Z=2r-q`$ for the number of constant zeros and $`K\ge2`$ for the power of two used for the unit trades. Work on decoded entries of $`Y^\sigma`$ for any $`\sigma\in\{-1,0,1\}`$. Try each possible exponent in the [field width](../../../../MODEL.md#the-registered-test). Below, thresholds are in units of $K$. No rounding or identification of the correct exponent is necessary. We prove inclusion in the list for the right exponent.

**Find the variable labels.** Take every connected component of size $r$ in the graph with edge test $`Y^\sigma_{uv}\le8K`$. One component consists of exactly the variable labels $V$.

* A variable and an anchor occur together in at least $`mG(Z+1)`$ units from the copy constraints. A variable and a constant zero occur together there in at least $`mGq`$ units, one variant per anchor for each opposite copy. The positive completion of all pairs gives at least another two units on each variable to zero edge, from the variable and its twin. A move can subtract at most two on any such edge. Thus these pairs all exceed eight, since $`mGq\ge9`$. The unit trade has no variable endpoint.
* In the block of copies of one underlying bit, any two different labels of the same polarity have weight at most four. The initial masks and copy constraints do not contribute this pair. The extra orbits from moves use opposite polarities if they use two labels of this bit. In the positive completion, only the four choices of the two positions' polarities can contribute, at most once each.
* For different bits the positive completion contributes at most eight to a specified edge. There are four initial choices of polarities and at most two switches producing the specified edge for each. The signed description after moving all center interactions adds just the leaf matching between these bits. The compensating orbits can add cross edges only at a center position of at least one endpoint. Thus between leaf positions on two different bits, except for a matched pair of positions, all entries are at most eight. There are $`m-1\ge2`$ leaf positions on each side. This connects all the same-polarity sets above, including both polarities via a different bit.

**Find and orient each bit.** On $V$ keep the edges of weight at least $`32`$. These form disjoint complete bipartite graphs with $m$ copies on each side. In fact each opposite pair on a bit has weight at least $`G(1+q(Z+1))`$ from the copy constraints. A cross edge between bits has at most eight units from positive completion, two from the matching and at most sixteen from the two moves between these bits. For each move only the orbit subtracting a cross edge can contribute, with at most four masks of weight two. The same-polarity bound handles the other pairs. Thus $`m,q,G`$ can all be read off.

In each bipartite block compare the two sums of incident entries into **all other blocks**. The larger side consists of the direct copies. All switch-invariant arrays cancel in this difference. The only contribution is $`2K(m-1)`$ from the moved interactions. For a direct label $v$ in block $i$ form, for every other block $j$,

```math
 d(v,j)=\sum_{w\in j^+}Y^\sigma_{vw}-\sum_{w\in j^-}Y^\sigma_{vw}.
```

By invariance under switching $j$, this is $`2K`$ on the matched leaf's partner block and zero otherwise. There is exactly one direct label $`c_i`$ with all these differences zero. Link $i$ to all $j$ for which some difference is nonzero. The components are exactly the original groups. These tests use no names from the original labeling or original order. Connectivity here and below can be computed by $k$ rounds of Boolean reachability with a separate bit for each ordered pair.

**Use the result.** For each recovered group $H$ generate

```math
              2K g\Big(\sum_{i\in H} x_{c_i}\Big)\ge0,
              \qquad g(j)=(j-1)(j-2)/2.                              \qquad (1)
```

This is valid on **every** Boolean word by integrality, even if generated from a mistaken partition. On the substitution its left side is the entire group contribution. Their sum is exactly the unnormalized loss minus $`\sigma`$ there. In particular the negative readings in [the exact history test](../cc-moment-selective/history.md) at `a0cf4324ddd0f9e74149bddf253087e84081bb5b` fail these tests collectively. Every actual violation on the minus array still passes, with equality in each. This is an example of the separately justified joint test that the earlier induction leaves open. It also avoids guessing the signed reading or selecting a different test for each possible hidden law.

## Paying for every word on the prefix construction

We now use the particular choices of `hidden.py`, transported through any permutation of labels. The original pool of $r$ zeros has prefix $E$ of size $`r-3`$ and prefix $P$ of size $`r-m`$. The full ordered zero list starts with the $`q(m-1)`$ private and spare zeros followed by the pool. Let $D$ be its first $`r-4`$ labels and $R$ its first $`r+1`$. Thus $`D\cap E=D\cap P`$ and $`R\setminus D\subseteq P`$, since $`q(m-1)\ge m+1`$. The generator has none of these lists.

1. For each block $i$ compare the sums from its two sides into each label outside $V$. The labels with strictly larger sum from the opposite side are exactly $`B_i=\{a_i\}\cup D'_i`$, the anchor and the private zeros of the balancing mask. Their surplus is $`2K`$. The signed transfers to the spare zero cancel in the sum over direct labels. The other changes came from invariant orbits, common padding touching both centers equally or the unit trade on constants.
2. Take any direct leaf $v$. For $z$ outside $V$ the quantity
   $`M_z=(\sum_{u\ne v}Y^\sigma_{vu})/(r-1)-Y^\sigma_{vz}`$
   is the total mask weight containing $v$ but missing $z$. The unit change does not affect this row. Recover $D$ by $`M_z\le K(mG(q+1)+24)`$ and $`D\cap P`$ by $`M_z=0`$.

   Indeed on $D$ all positive completions touching $v$ contain the whole prefix $D$, as do all the copy variants specifying a zero. Only the bare and one-per-anchor base copy masks can miss it among copy constraints. These cost $`mG(q+1)`$ in units of $K$. The leaf is the new endpoint once and the other endpoint at most once in the moves. Each of these uses at most one compensating orbit containing the leaf, of weight at most eight, and at most two positive completions of weight two. This explains the allowance of 24. All masks containing $v$ contain $`D\cap P`$. On $`D\setminus P`$ the bare copy masks miss the label.

   A zero outside $D$ occurs in at most $`r-3`$ of the $Z$ specified variants per anchor and opposite partner. Thus at least $`mGq(Z-r+3)`$ units miss it. For an anchor at least $`mG(q-1)Z`$ units miss it. Both exceed the threshold. We can now remove the anchors from the remaining order by taking $`(\bigcup_i B_i)\setminus D`$.
3. Sort the zeros outside $D$ by decreasing pair entry with **one** recovered direct center $c$. Augment $`D\cap P`$ by this list to sizes $`r-3`$ and $`r-m`$, respectively. This returns $E$ and $P$.

   To see the order, every zero outside $D$ is a pool or unused zero. In units of $K$ the ordinary common contributions are two from positive completion and $`mGq`$ from the specified variants. Extra contributions from these two sources occur only on $`R\setminus D`$, already inside $P$. The bare copy mask adds $`mG`$ on the first $`r-2`$ pool zeros. The one-per-anchor copies add $`mGq`$ throughout $E$. The move orbits involving $c$ have exactly the common zero core $E$ there, and the signed changes reach only private spares. The main mask adds precisely two on $P$. These nested increments give both strict separations whenever a boundary is present.

Generate the following $r$-sets as columns. Discard wrong sizes.

* $P$ with the centers of any recovered group, and $`P\cup B_i`$ with any one opposite copy of $i$.
* Every $r$-set containing $E$.
* Every $r$-set with at most six positions outside $D$.

The first list covers the main and balancing masks, the second all moves, their orbits and the base copy constraints. The last list covers the specified copy variants, positive completions, reference-zero constraints, two-anchor constraints and the four masks of the unit trade. In particular an $`(r-1)`$-subset of $R$ omits at most two elements of $D$. No law is supplied to generate these lists. The nonnegative weights of the earlier construction witness coverage at the tie and plus input. On the minus input every former tie reads exactly $`-1`$ and precludes the proposed linear identity. Arbitrary choices of padding beyond this prefix construction retain (1). They need not obey the prefix recovery argument.

## One lift and its cost

At every binary input require the decoded array to be a nonnegative combination of the generated mask columns. Include the cube and the decoded entry signs. Incorrect guesses can be skipped or supply any genuine columns, and choosing all weights zero accepts every cancellation encoding of zero. For a mask $A$ the column is the edge incidence of its clique. On every word its unnormalized loss is $g$ of the hit count. Applying the word loss to the proposed equation therefore excludes every forbidden input, with a separate proof for **each** violating word. The test can reject free points. It can also miss genuine points outside its coverage. Other modes, ties and the common winner on represented mixtures are unchanged by the identity.

For $w$ bits per unsigned field there are $w$ trials and at most three components of size $r$ each. Per trial $`O(k^8)`$ potential columns suffice, since at most two members of $D$ and six outside positions need be chosen. Use padded lists, testing cardinalities and invalid guesses by Boolean gates. The powers, sums, differences and comparisons need $`O(w+\log k)`$ bits. Connectivity, bipartition by adjacency to the first label in each high component, orientation, sorting and all column bits can be generated with $`O(w k^{12}(w+\log k)^2)`$ elementary gates and polynomial work in this bound. For example scan all labels per column, form each pair bit and compare all pairs of ranks for sorting, using schoolbook arithmetic. Long searches over relabelings are unnecessary.

For every generated column use a weight $`0\le\lambda\le d\,2^w`$, $`d=\binom k2`$. The cap is harmless since each nonzero column has a unit edge. For each edge bit of the column, impose the four linear bounds from [the observable lift](../cc-moment-selective/selection.md#a-linear-lift-with-observable-choices) at `68824fa2d9ff018ec5c13d29ae8bfbf7fbef89f0` for its product with the weight. Binary input gates are forced by three inequalities for AND and equations for NOT. Including wire bounds and the cube, this costs $`O(N+w k^{12}(w+\log k)^2)`$ inequalities, coefficients with $`O(w+\log k)`$ bits and polynomial generation work. The joint tests (1) cost another $`O(w k^3)`$ entries if written as quadratic word inequalities. They require no moment oracle. The lift uses the padded versions directly as columns. It shares the recovered labels across all columns and uses no branching on word replies.

## Checks and comparison

Run `python3 -B recover.py` here. [The check](recover.py) supplies only the relabeled matrix to the proposal rule, then compares against the generating masks. It exercises three prefix examples and two with varying padding, each on three inputs with different scales and permutations. It checks 480 substituted words and 99,864 occurrences of positive masks on the prefix arrays, including the positive terms on the minus inputs. These finite controls are separate from the proof. The earlier profile bound applies to one inspected term with few named rows. Here every class is oriented against all the others. The [ordered supports](../cc-rational/support.md#an-explicit-joint-lift) at `fad60265b5a497a5d36efbf3e7bdbb9b8c4219bd` also permit circuit-generated proposals and continuous weights. The present argument uses cancellation under switches to recover a joint direction. No priority or independent verdict is claimed.
