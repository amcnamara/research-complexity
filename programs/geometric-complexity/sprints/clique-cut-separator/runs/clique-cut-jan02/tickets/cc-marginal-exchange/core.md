# Confining uncertainty to a small set of labels

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · candidate refinement of [the hidden-cell theorem](span.md) at `260b81ad7121a7f5704391e394ab8da58f92db9c`. Use its notation and promise (1), with $p=q+h$. In the first proof, guessing $p$ arbitrary labels could cost $`k^{O(p)}`$. Here the input supplies a short list of possible descriptions. One of them has a **common set** outside which all cell assignments and all residual masks are accounted for.

## Precise output

A description consists of a core $C$ of labels, a nominal assignment of every label to one of $q$ cells, and a list of binary templates of length $k$. For some description the **same pair readings** have a decomposition as in (1) with these guarantees.

* Actual and nominal cells agree outside $C$. They differ at most at $4p$ sites in total.
* Each positive residual mask agrees with some listed template outside $C$, differing at most at $4p$ sites in total. The template itself need not have weight $r$.
* With $`l=2p+q`$ one can take $`|C|\le 3p+qp+qp(l+1)^2`$ and at most $`2^l`$ templates per description. The list of descriptions, including all guesses, has deterministic bit cost polynomial in

```math
                       k,\ W,\ (k+1)^q,\ 2^{qp}.                   \qquad (1)
```

There is no requirement that the decomposition so obtained be unique or that we can point out which description succeeds. The conclusion still needs a priced test handling the errors inside $C$.

## Exposing the ordinary rows

Use the [off-diagonal pivots](span.md#supplying-the-space-without-the-diagonal). Let $P$ consist of both pivot lists, of combined length $2t$. Let $U$ now denote the **residual matrix** $L(R)$ as in [the completion](span.md#what-an-observed-space-buys). Use $F$ on the nonpivot sites, with row $`F_i=M_{i,P}`$ read directly from the input. After the pivots the diagonal remainder on these sites has entries $`\gamma_i`$, supported on an unknown set $X$ of at most $p-t$ sites. Call the other nonpivot sites ordinary. For any vector $v$ supported on nonpivot sites with $`F^\top v=0`$,

```math
                   Mv=\sum_{i\in X}\gamma_i v_i u_i,               \qquad (2)
```

where $`u_i`$ is a label unit vector. Indeed the pivot coordinates vanish and on the rest the interpolated product in the first proof vanishes because its right pivot rows are among the observed features. In particular $Mv=0$ for such vectors supported on ordinary sites.

Choose an ordinary row basis $I$ of $`[F,E]`$ as follows. Process nonpivot sites in order. When an $F$ row augments the current span, branch on taking it or skipping it, with at most $p-t$ skips. On the correct branch skip just those augmenting rows in $X$. Dependent rows are ignored. This takes at most $`2^{t+p+1}`$ paths, since each take increases rank. Now guess at most $q$ extra ordinary sites and the cells of the chosen sites, rejecting dependent augmented rows. One guess gives an ordinary basis, since the $E$ columns add at most $q$ dimensions. Protect its sites from all subsequent changes. Its size is at most $l$. Cells without ordinary representatives cause no problem.

For a nonpivot site $i$, test each proposed tag $b$ by interpolating $`(F_i,e_b^\top)`$ on the basis. Write $\lambda$ for the coefficients extended by zero elsewhere. As in [the witness argument](span.md#a-small-set-of-witnesses), guess at most $q-1$ binary strings on $I$. Require the interpolated values on those strings to be **integers**. Call the surviving set of tags $`G_i`$. For an ordinary site on the correct guesses, the true tag is retained and every retained interpolation of every residual atom is binary. Indeed the proof of (4) there needs only $Mv=0$ on the ordinary kernel, supplied by (2), and a representative of each compared cell among the ordinary sites. An interpolable tag must occur on the basis. The chosen witnesses already force every change to be integral, so (4) proves binarity.

All nonempty $`G_i`$ are identical or disjoint, including at exceptional sites. If two sites share a tag, the difference of their two interpolations adds the same integer change on the witnesses when moving between them for **any** other tag. Consequently there are at most $q$ groups with nonempty tag sets. Sites with empty lists all lie in $X$ on the correct guesses.

## Sparse defects

Put the pivots, sites with empty lists, and the first $p$ nonbasis sites of each nonempty group (or all if fewer) into $C$. Call the last sites reserves. For each tag $b$ separately consider all sites retaining it. For every binary string $z$ on $I$ evaluate on those sites

```math
             f_i(z)=(\lambda_{ib}^\top z)^2-\lambda_{ib}^\top z .
```

Use only the coordinates of $\lambda$ on $I$ in this expression. Whenever the support has size at most $p$, put that support into $C$. For a fixed tag all these vectors belong to a space of dimension at most $`(l+1)^2`$, by expansion in the monomials of degree at most two in $z$. A basis chosen among the sparse vectors covers their entire union of supports. Thus this step adds at most $`qp(l+1)^2`$ sites. Reject descriptions exceeding any stated bound, including more than $p$ empty lists.

For the basis values of **each** true residual mask, every tag gives a defect vector supported in $X$, hence included. Outside $C$ the interpolation on every retained tag of every residual mask is therefore binary, even at unknown exceptional sites. No detection threshold is involved. The search over strings has size $`2^l`$.

## Trading a bad diagonal for a reserve

For each $`i\in X\setminus C`$ choose a distinct ordinary reserve $j$ in its group. These choices are only for the proof. Such a group has $p$ reserves since it has an unprotected site outside $C$ in $X$. Even counting exceptional sites among the reserves, enough ordinary positions remain since $`|X|\le p`$. Use interpolation $\lambda$ at $i$ for the actual tag of $j$. Write $`v=u_i-\lambda`$. By (2), $`Mv=\gamma_i u_i`$. On a positive residual atom $a$ set $`b_a=\lambda^\top a\in \{0,1\}`$. Then

```math
      \sum_a w_a(b_a-a_j)(b_a-a_i)
        =-(\lambda-u_j)^\top Uv=0 .                               \qquad (3)
```

Indeed $`E^\top(\lambda-u_j)=0`$, so $U$ can be replaced by $M$, and the vector on the left of $M$ vanishes at $i$. Each summand is nonnegative since all three readings are binary. Therefore the changes

```math
                  a'_i=b_a,\qquad a'_j=a_j+a_i-b_a
```

give two bits and preserve their sum. At once on every column this is multiplication by $`T=I_k+(u_j-u_i)v^\top`$. It swaps the two cell tags in $E$. Also

```math
                 TMT^\top=M+\gamma_i(u_j u_j^\top-u_i u_i^\top).
```

Thus all distinct pair readings are unchanged. Simultaneous moves have zero cross terms since all pairs are disjoint and the basis is protected. Transport the background to the swapped cells, with the same counts, and apply the moves to the residual. Its rank has not increased. Relative to the same off-diagonal interpolation, the new exceptional set $X'$ is contained in $C$ and still has at most $p-t$ members. Every new ordinary site has a retained tag and its mask bits equal the interpolation for that tag. The basis bits have not changed.

## Fixing the nominal assignments

Keep the chosen basis tags. Treat pivots and empty lists as arbitrary nominal tags, with bit zero in every template. On all other sites outside the basis split each nonempty group into its part in $C$ and its part outside. In each part guess counts of its retained tags and assign them in increasing order according to these counts. This uses at most $`(k+1)^{2q}`$ guesses since the different groups have disjoint tag sets. For each binary string on the basis make one template using its interpolation at the nominal tags. Replace any nonbit by zero.

Here is a correct choice of counts. Count the actual tags of the new ordinary sites, filling each remaining place in its group with an arbitrary retained tag. Outside $C$ all these sites are ordinary, and we may give them their nominal tags. Inside each part in $C$, discard the nominal tags at the exceptional sites. The resulting counts on ordinary sites differ from the desired ordinary counts by moving at most as many tags as the number discarded. Restore the ordinary counts by at most that many individual changes to the nominal assignment on ordinary sites. Every tag used for an ordinary site is retained.

To justify this last rearrangement, on each ordinary site take its interpolation row for the newly assigned tag, keeping all other rows of the identity. Call this matrix $S$ and the new completion after the swaps $M'$. Equation (2) with exceptions $X'$ implies $`SM'S^\top=M'`$, since every changed row minus its original unit row is supported on new ordinary sites and annihilates $F$. Each transformed mask is binary by the sparse defect test outside $C$, and on sites that stayed ordinary inside $C$ by the original witness argument for all retained tags. The newly ordinary sites from the swaps are outside $C$. For every residual mask the sum over ordinary sites is preserved. Before and after this rearrangement its readings are given by the same linear rule on the rows of $`[F,E]`$ with the respective tags, since the basis values never changed. The feature sums and tag counts agree. The background can again be transported by equal sizes. This proves the simultaneous claim, including all true mask sizes.

The discrepancies are confined to the $2t$ pivots, at most $p-t$ new exceptional sites (including empty lists), and at most $p-t$ additional changes to nominal tags. In fact this totals at most $2p$, so the stated $4p$ bound has room. No guesses of the real weights or of which particular exceptional sites need the move have been used.

There are at most $`2^{2p+1}(k+1)^q q^l 2^{(q-1)l}(k+1)^{2q}`$ guesses by the preceding counts. The first factor uses at most $2t$ takes and $p-t$ skips by construction. Rational rank, interpolation, bit tests and generation have the [same minor bounds](span.md#one-sound-system) as before. The support count and all list work are polynomial in the stated parameters. Every description is a function of the input and a fixed guess index.

## Checks

[Core.lean](Core.lean) proves the weighted implication in (3), the entrywise update and the support-union estimate for a supplied subfamily. Lean 4.19 at trust zero reports `propext`, `Classical.choice` and `Quot.sound`. [core.py](core.py) checks 1,024 integral and 1,024 half-integral shifts where a true cell difference is invisible in $M$. In a separate family, take five fixed labels plus a uniform pair on twelve labels. Hide all pairs of a chosen four-set as the residual. Among 50 relabelings the check moves 200 diagonal discrepancies, comparing the exact mask sizes, sum of pair matrices and new exceptional positions. A separate sparse example sees all 45 pairs on ten coordinates as distinct singleton supports. These are checks of the identities and of correct guesses, without an independent proof of the selection argument. The earlier scalar pivot test required specified background arrays. Here both the completion and the exceptional labels can be ambiguous.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-exchange
python3 -B "$D/core.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Core.lean")
```
