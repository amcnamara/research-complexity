# Arbitrary partial matchings without a prescribed split

DENSE · [faces](../../../../../../OBLIGATIONS.md) · author construction and adverse theorem for [the direct triple prices](order.md#1-prices-and-contacts). Let $P$ contain all opposite physical pairs of a labeling, including opposite constants.

**Theorem.** One body on $N$ labels costs $`O(N^2\log N)`$ real inequalities. At any common winning point it admits at most $`258N^2`$ usable patterns under the single hypothesis that $P$ is a matching.

There is no prescribed split, known matching, restriction on the placement of unused labels, or bound on the number of copies of a literal occurring without its opposite. The bound allows arbitrary unrelated tight backgrounds, arbitrary positive masses, ties and all fractional preimages. The order is sharp within this class of labelings. This removes the split from [the capacity result](split.md) at the requested cost and removes the anchor from [the response order](order.md).

**Adverse theorem.** With three copies of each sign and no constants this same body has $`\Theta(N^3)`$ contacts. All patterns can be introduced by four-atom changes with fixed singletons near a single tight law of strictly ordered positive pair frequencies. In fact the obstruction holds for any body whose maximizing face at one positive full matching law has dimension $`o(N^{4/3})`$. Thus the construction addresses the one-copy decision and leaves unrestricted existence open.

## 1. A tree with only quadratically many inequalities

Put the labels at distinct leaves of a complete binary tree with $`D=2^{\lceil\log_2 N\rceil}`$ leaves. Other leaves are empty. For a label $i$ put variables $`x_{iv}\ge0`$ on internal nodes above its leaf with sum at most one. For a physical pair $ij$ let $`w=w(i,j)`$ be its lowest common ancestor. Use the bounds
```math
 \begin{aligned}
           -1\le q_{ij}&\le x_{iw},\qquad q_{ij}\le x_{jw},\\[0pt]
                        q_{ij}&\le 1-x_{iv}-x_{jv}
                              &&(v\text{ strictly above }w).
 \end{aligned}                                                       \qquad (1)
```

All triples have reading at most one. In a triple name the two labels in the same child of its lowest common ancestor $v$ by $i,j$ and the other by $k$. Then the edges to $k$ have total at most $`x_{iv}+x_{jv}`$, exactly what the last inequality removes from the allowance for $`q_{ij}`$. This is a fractional proof. To count that last family sum the squared numbers of descendant leaves over the nodes. The contribution at depth $h$ is at most $`D^2 2^{-h}`$. Thus all of (1) and the node budgets together cost $`O(N^2)`$.

We will use the following particular feasible points. A label may mark one ancestor with a unit, or remain idle. Two labels marking the same node receive edge reading one if they are in different children, minus one if in the same child. All other pairs receive zero. In (1) a positive entry marks the lowest common ancestor at both endpoints and has no higher marks. If an earlier common node has both marks the reading is minus one. In all other cases zero is feasible.

Mark the endpoints of every edge of a partial matching at their lowest common ancestor. Any additional marks on unmatched labels are allowed. Then every matched edge has value one, and the readings from its two endpoints to any third label are opposite. Thus every tight triple has reading **exactly one** throughout these choices. A different matched pair meeting the same node may interact with either sign. We will use the choice between two trees to give one desired interaction a positive average.

## 2. One lift

Use $`L=\lceil10^6\ln(2N)\rceil`$ layers. Each layer is the convex hull of two bodies (1), for two placements of the same physical labels. Take the average of the $L$ layers, retaining readings $q$ satisfying one further budget,

```math
                \sum_{i\lt j}(q_{ij}-\eta)_+\le 2N ,
                      \qquad \eta=1/64 .                             \qquad (2)
```

Use upper variables for the positive parts. For a hull take two copies with nonnegative weights of sum one, scaling every right hand side in each copy by its weight, and add their readings. At weight zero the budgets and (1) force all its variables to zero. At positive weight divide by it. Thus the projected layer is exactly the indicated hull without any integrality premise. The resulting body $R$ is nonempty by the idle choice and has the stated lift cost. Every feasible point still has triangle readings at most one.

## 3. A simultaneous choice of the placements

Use independent uniform injections into the $D$ leaves for all trees. We show that the following can be ensured for **every** partial matching and every choice of two distinct free bits $a,b$ with specified sign product from a pattern. Call a bit paired if both signs occur. A paired bit has one label per sign. For an unpaired bit the available sign fixes the global reversal. In the comparisons between the two bits we mean all physical representatives of the specified product.

* On every such representative pair the average reading is at least $`1/8`$.
* For any two labels on distinct other classes, including one of the two specified classes with a different third class, the average reading has magnitude at most $`\eta`$. This concerns interactions other than $`a,b`$. Here treat the constants as a single extra class.
* All matched entries are one. Entries within an unpaired class are nonpositive. These conclusions refer to a competitor that can be chosen separately for each matching and specified product, before (2) is imposed.

Always use the matched marks of section 1. Leave every unpaired label idle except those explicitly indicated below. Use these rules in each layer.

**Both paired.** In each tree inspect the reading $X$ on one representative pair. The opposite pair of representatives gives the same value. Choose the higher of the two readings, using the first tree in a tie. In one random tree the probabilities of $`X=1`$ and $`X=-1`$ are equal, say $p_0$, by swapping the positions of one pair of mates. The root alone gives
```math
             p_0\ge\frac{2(D/2)_2^2}{(D)_4}\ge1/8 ,
```
where the subscripts mean falling factorials. The two prescribed representatives must be on opposite sides and both their mates across from them. As $`p_0\le1/2`$, the mean of the higher reading is $`2p_0(1-p_0)\ge7/32`$.

**One paired.** Use the first tree. If the paired bit crosses the root, mark the unpaired copies at the root just when they are opposite the required paired representative. Otherwise leave them idle. A particular required pair has mean at least $`1/4`$, from the probability that both the mate and this copy are across the root from the representative.

**Neither paired.** Use the first tree. Mark just the copies of $a$ on the left of the root and those of $b$ on the right, all at the root. Again a particular required pair has mean at least $`1/4`$. In both rules copies of a marked unpaired bit mark on only one side. They cannot give positive entries with one another.

**All other interactions.** Whenever an endpoint is on another paired bit or paired constant class, interchange that label and its mate in both trees. The tree choice and any unpaired marks in the rule do not change, and that interaction reverses sign. Other unpaired labels are idle. Thus all required outside means are zero. Bounds on those means alone would not suffice if the matching had to be specified after sampling.

In fact any single reading tested in these rules is determined by at most eight named labels, their positions and a bounded amount of discrete data. There are at most four labels of the target pair of bits needed to choose the tree or determine the root condition. Include the two endpoints tested and any of their mates. No other copies of an unpaired class need to be inspected. Equivalently specify the case, the designated representatives and their mates when present, and for each endpoint whether it is idle, on a target class or paired elsewhere. This gives fewer than $`10^6(2N)^8`$ tests, with repetitions allowed. There is no union bound over the full list of matchings.

For a single test the independent readings in $`[-1,1]`$ have average within $`\eta`$ of their mean except with probability at most $`2\exp(-L\eta^2/2)`$ by Hoeffding's inequality. The sum of these bounds is below one for $`N\ge4`$. Fix successful placements. All conditions above now hold simultaneously.

For completeness, for one centered reading the log moment generating function has value and derivative zero at zero. Its second derivative under exponential tilting is the variance of a variable in an interval of length two, at most one by measuring squared distance from the midpoint. Hence it is bounded above by half the squared argument. Add over independent layers, apply Markov's inequality to the exponential at $`\eta`$ and $`-\eta`$, and sum the two tails to get the displayed bound.

## 4. Counting patterns of one actual winner

Let $`t_a`$ be the total copies of bit $a$. On the three bits of a pattern choose two with $`t_a t_b\le N`$, if possible. The competitor from section 3 satisfies (2). At most $`N/2`$ matched entries and $`t_a t_b\le N`$ entries between the specified classes can contribute, each by at most one. A representative triple of the pattern gets at least
```math
                        1/8-2\eta=3/32 .
```
Every tight atom gets one. The same comparison therefore holds on each part of any usable law, even across copies and global reversals.

Take any actual common maximizing point $q$. Its value on the normalized pattern part must be at least $`3/32`$, because it cannot improve on the competitor's tight value and the pattern mass is positive. Some physical edge of a representative has $`q_{ij}\ge1/32`$. By (2) there are at most $`128N`$ such edges **at this point**. Each specifies the pair of bits and the sign product and can occur on at most $`2N`$ patterns. Patterns for which no eligible pair exists use at least two bits of multiplicity greater than $`\sqrt N`$. There are fewer than $`\sqrt N`$ such bits and hence at most $`2N^2`$ further patterns. This proves the theorem's upper bound.

For sharpness fix a matching of size $`\lfloor N/2\rfloor`$ and use any of the corresponding feasible competitors, for sufficiently large $N$. It attains one on every triple with a matched pair. Relabel each physical label by its own free bit. There are $`\lfloor N/2\rfloor(N-2)`$ distinct pure contacts at this same point. The relabeling still satisfies the matching hypothesis.

## 5. A dimension test for a single winning face

We prove a general test that will also account for four-atom changes. Use $`6m`$ physical labels, matched into $`3m`$ original bits, one label per sign. If there are more labels one can use the projection on this subset. Put any fixed law $`\lambda`$ on the matching's tight list, and let $F$ be its winning face. Write $`p_0=\binom m2`$, $`d=\dim F+1`$ in these projected readings.

**Claim.** If $`d^3\lt p_0^2`$, some identification of the original bits into $m$ bits with three copies per sign gives $`4\binom m3`$ patterns at one common point. The new laws can be arbitrarily close to $`\lambda`$. One more tested bank per additional copy replaces the hypothesis by $`d^r\lt p_0^{r-1}`$ for $`r`$ copies per sign.

Split the original bits into three banks of size $m$. In each take just the positive physical label of each original bit. In its edge coordinates take the projection of the difference span of $F$ and add the constant line, giving a space of dimension at most $d$. For the first bank use its ordinary identification with the new bits. For each of the next two independently permute the bits uniformly and complement each with independent probability $`1/2`$. Always give mates opposite labels.

On the space of $`p_0`$ unordered pairs a signed permutation acts by permuting pairs and multiplying by the product of their endpoint signs. For any fixed orthogonal projector $Q$ onto a subspace, conjugating by this random action gives expected projector
```math
                         (\mathrm{tr}(Q)/p_0) I .
```
Averaging the signs kills every off-diagonal entry, since different pairs differ on at least one sign. The permutations are transitive on pairs. For projectors $`Q_1,Q_2`$ the intersection dimension is at most $`\mathrm{tr}(Q_1Q_2)`$, by summing squared lengths of projections over an orthonormal basis of the first space starting with a basis of the intersection. Consequently after the two choices the expected dimension of the intersection of all three spaces in the new coordinates is at most $`d^3/p_0^2\lt1`$. Fix a choice with zero intersection. The argument for $r$ tested banks is the same. Each original mate pair already contains both signs, so there are exactly three copies of each sign.

Take a generic strictly positive law $`\mu`$ on the full tight list of the new placement arbitrarily close to $`\lambda`$. This is possible because all former tight triples remain tight. The maximizing face is contained in $F$ by the strict deficits of the finitely many outside vertices. Differences $E$ on this new face vanish on every new tight triple by genericity. On distinct bits the [opposite-copy identity](erasure.md#3-a-small-space-of-invisible-changes) gives
```math
                    E_{ij}=s_i s_j T_{ab}-g/2 .
```
Thus after adding $`g/2`$ to each edge and acting by the chosen signed permutations the same off-diagonal array $T$ lies in all three spaces. It must be zero. The scalar $g$ need not vanish. Every change of reading on a triple of three distinct bits is now **the same scalar** $`-3g/2`$, independent of the signs and the bits.

Fix a vertex of the new face maximizing on one pattern. It maximizes on that face on all of them. For each signed triple $abc$ take physical mates $`a',b'`$ and change
```math
              \mu+\epsilon(\delta_{abc}+\delta_{bb'a'}
                                     -\delta_{aa'b}-\delta_{bb'c}).
```
This [four-atom displacement](order.md#5-two-copies-suffice-to-restore-a-cubic-count) fixes the singletons and changes comparisons on the face just by $`\epsilon`$ times the reading change on $abc$. Use one sufficiently small positive step to keep all masses nonnegative and all strict outside deficits. This proves the claim. Any strict frequency conditions at the initial law can also be preserved.

## 6. Why the tree body fails with repetitions

At any law with strictly positive, mutually distinct physical pair frequencies, the winning face of $R$ has dimension at most
```math
                        O(NL\log N)=O(N\log^2 N) .
```

To see this work in the lift at a relative interior point of its winning face. Keep all node variables and scaling weights, a total of $`O(NL\log N)`$ coordinates. The largest attainable average for a physical edge with these held fixed, before (2), is the average over layers of the two scaled maxima added together. Each scaled maximum is the **minimum** of the upper bounds in (1) in that copy. All coordinates can reach their respective maxima simultaneously, since the edge bounds before (2) are separate. If a coordinate is at that maximum, each of its scaled copies has at least one upper constraint tight at the relative interior point and hence throughout the face. This expresses the average as a linear function of the retained variables there.

For any coordinate below its maximum an increase by a small amount is possible with retained variables fixed, before (2). Thus it cannot be below $`\eta`$ at the winning point, by strict positivity. If it equals $`\eta`$ and the upper variable for its positive part is zero, both inequalities on the upper variable are tight throughout the face and fix the coordinate. Any excess in that upper variable when the edge is below its cap would permit an increase. Finally at most one below-cap coordinate can exceed $`\eta`$. For two such coordinates, transfer a sufficiently small amount of reading from the one of smaller frequency to that of larger frequency, leaving the total positive budget unchanged. The decrease is possible since the lower cap on every averaged coordinate is minus one. This would strictly improve the reading. Hence all coordinates are determined by the retained variables and at most one further reading, proving the estimate. The projection of the winning face of the lift is the actual winning face. This proof permits tied choices of trees and fractional marks.

Use the largest multiple of six at most $N$, restricting to its edge coordinates. With unused labels at zero frequency, the dimension argument applies unchanged to the projected winning face. Use a generic strictly positive law on the matching's tight list in that subset. The frequencies there can all be positive and distinct. Each pair has at least two tight completions, at most one of which can introduce any other specified edge. The dimension just proved satisfies the claim of section 5. Thus this body always has cubic unrestricted count, with three copies per sign.

The cost restriction in section 5 concerns a face in **actual readings**, independent of how it was lifted. For the tree upper example the problem is the number of degrees of freedom left on such a face. The [coverage by spaces argument](../om-dense-triples/spaces.md) still gives a stronger dimension requirement when the requested small count is already assumed. Here the signed permutation estimate gives a cubic adverse count at constant repetition. Neither this positive example nor its failure supplies a joint factorization.
