# A movable unmatched pigeon and a mixing distribution

We need more than the existence of a legal answer to each small probe. We will draw a single pair of words with two properties. Each word has its uniform law on the free coordinates. Observing one limits the correlation with **any** function of the other. At the same time any small restriction chosen from one word is legal with high probability.

## The base and its partial answers

Use the [eight Gabber–Galil moves](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Expander.lean#L47-L80) on a square torus, with $b$ points. Take a pigeon copy and a hole copy of the torus. For each move take two parallel colors, $`D=16`$ colors in total. An edge is indexed by a pigeon and a color, and the corresponding permutation specifies its hole. Fix one closed hole. Let $`n=2b`$ and $`k=\lfloor n/10^7\rfloor`$. Below $b$ is sufficiently large.

For every set $S$ of at most half of one shore the neighborhood in the undeleted graph satisfies

```math
|N(S)|\ge (33/32)|S|. \qquad (4)
```

Indeed [the single-step spectral bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Foundations/Combinatorics/Expander/GabberGalil.lean#L367-L374) is $`23/24`$ and [Tanner's estimate](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Foundations/Combinatorics/Expander/CutRank.lean#L96-L107) gives a factor at least $`2/(1+(23/24)^2)=1152/1105`$. The inverse moves are in the same list. Loops on the torus and repeated moves are allowed. We use one step here so there are at most eight **different** neighbors.

A full color word $z$ specifies one incident edge at each node except the closed hole, which selects nothing. A violation at an edge means exactly one endpoint selects it. A **near matching** uses distinct pairs covering all open holes, leaving just one pigeon $p$ unmatched. It has $`b-1`$ colored edges. A partial word on a domain $T$ is legal if more than $`b/2`$ different pigeons can serve as $p$ for near matchings containing the choices at $T$ other than the closed hole. Call this set of pigeons the reservoir. A legal domain can always be shrunk. The empty domain is legal as shown below.

### Hall's test and the size of the reservoir

First force a coherent matching of $f$ edges avoiding the closed hole, $`f\le 32k`$. Delete the used endpoints and the closed hole. There is one more free pigeon than free holes. Legality is equivalent to the following conditions on this remaining graph.

* Every subset of the free holes has at least as many free neighbors.
* Every set of at most $`b/2`$ free pigeons has at least as many free neighbors.

Necessity follows by choosing a possible defect outside any tested small pigeon set. For sufficiency call a set of at most $`b/2`$ free **holes** tight if it has equally many free neighbors. By (4) a tight set has size at most $`32f`$, since only $f$ pigeons were deleted. The union of two tight sets is tight, since it is still within the half bound, both the intersection and union pass the first test, and neighborhood size is submodular. Thus the union of all small tight hole sets has at most $`32f`$ free neighbors.

Choose any free pigeon $p$ outside those neighbors and delete it. The free shores now have equal sizes. Every small pigeon set still passes by the second test. If a set $S$ of more than $`b/2`$ remaining pigeons fails Hall, write $a$ for the number of free pigeons before deleting $p$. The free holes outside the neighborhood of $S$ number at least $`(a-1)-(|S|-1)=a-|S|`$. Before deleting $p$ they have free neighbors only among the $`a-|S|`$ free pigeons outside $S$. The first test forces equality, so these holes form a small tight set with $p$ among its neighbors, a contradiction. Hall gives a near matching. The reservoir therefore has size at least $`b-f-32f\gt b/2`$.

For the empty domain the first test holds by a single move permutation. For nonempty small pigeon sets the expansion in (4) is strict before deleting one hole. This proves the second test and legality at the start.

### Keeping additional answers legal

Fix any legal word on $T$ with $`|T|\le32k`$, and a new probe set $W$ with $`|W|\le32k`$, with $`|T\cup W|\le32k`$. Choose $p$ uniformly from the reservoir and any near matching missing $p$ that gives the prescribed answers. On $W$ give the matching answers, with arbitrary answers at the closed hole and at $p$. There is a set of at most $`b/200`$ exceptional pigeons depending on the old answers and $W$, **independent of the near matching and its parallel colors**, outside of which the enlarged word is legal.

To prove this, exclude $W$'s pigeons. For any remaining choice, forcing the extra matching edges still leaves a matching covering the remaining open holes. If legality fails, a minimal deficient set $S$ of at most $`b/2`$ free pigeons exists by Hall's test above. It must contain $p$. Let $Z$ consist of the closed hole, the already forced holes, the holes of $W$ and all neighbors of the pigeons of $W$. Then $`|Z|\le1+|T|+8|W|`$. It contains every hole deleted for this particular test, though the actual deleted set can vary.

Take the union over **all** such minimal deficient sets for all choices. Each contributes at most $`32|Z|`$ pigeons by (4). When appending a new $S$ to a union $U$ with $`S\setminus U\ne\varnothing`$, minimality for its own deleted holes gives at most $`|S|-1`$ remaining neighbors of $S$ and at least $`|S\cap U|`$ of $`S\cap U`$. Thus the number of new neighbors outside $Z$ is at most $`|S\setminus U|-1`$. Every nonempty running union is deficient after deleting $Z$. It stays of size at most $`32|Z|`$, by applying (4) at each step to a union of size at most $`64|Z|\le b/2`$. So altogether at most $`|W|+32|Z|\lt b/200`$ pigeons have to be excluded.

The conditional failure probability is at most $`1/100`$. In particular a legal answer always extends to any specified larger domain of size at most $`32k`$. Also any specified edge has a total extension avoiding its violation. Use a near matching with the unmatched pigeon different from that edge's pigeon. The answer at the unmatched pigeon cannot affect this edge.

## Random words

Use the alphabets $`\mathcal A`$ of permutations of $`[16]`$ and $`\mathcal B=[16]`$, with

```math
z_i=a_i(b_i).
\qquad (5)
```

Here the subscript $i$ runs over all $n$ nodes. Given a color and either symbol, the other can always be chosen. Agreement of two partial words with a legal color word means (5) at each of their common prescribed coordinates.

Start with two partial words on a common domain $`T_0`$ of at most $`2k`$ nodes and with legal colors there. Add the other ends of prescribed matching edges to the domain, filling both symbols compatibly. No choice of near matching has been lost. Now $`|T|\le4k`$ and the prescribed matching edges have no endpoint outside $T$.

Choose a uniform reservoir pigeon $p$ and an underlying near matching with the held edges, forgetting the parallel index of each free edge. On each free matched pair choose one of the two parallel colors uniformly and independently and give both ends that color. Give $p$ and the closed hole, when free, independently uniform colors. On the free nodes draw independent uniform $`a_i`$ and set $`b_i=a_i^{-1}(z_i)`$. The full words $`a,b'`$ (using $`b'`$ for the second word to distinguish it from the torus area $b$) have uniform product marginals on their respective free coordinates even given the color word and $p$. So a probe chosen from either word alone, possibly with extra private randomness, still has failure probability at most $`1/100`$ conditional on that word and randomness. This uses the exceptional set above, which was fixed before choosing the near matching.

For arbitrary real functions $`A(a),B(b')`$ the following holds with the prescribed coordinates fixed.

```math
|\mathrm{Cov}(A,B)|\le \tfrac34\sqrt{\mathrm{Var}(A)\mathrm{Var}(B)}.
\qquad (6)
```

Condition on the defect and the uncolored matching including the move of each edge. On one free matched pair, for fixed first symbols, a function of the second symbols is averaged over two parallel choices. As the first symbols vary uniformly, either choice gives a uniform ordered pair. Given the first choice's pair, the other is drawn independently at the two ends, at each end uniformly avoiding the first value. On one symbol this transition is the identity on constants and multiplication by $`-1/15`$ on mean-zero functions. Hence on the pair its norm on the mean-zero space is $`1/15`$, by decomposing into products of constant and mean-zero functions. Squaring the two-choice average and integrating shows that conditional expectation on this pair has squared norm on mean-zero functions at most $`(1+1/15)/2=8/15\lt9/16`$.

At a free singleton the conditional expectation kills mean-zero functions. On the product, decompose orthogonally according to which components have mean-zero factors. Distinct components of this decomposition stay orthogonal and each nonconstant component contracts by at least one factor of $`3/4`$. Cauchy–Schwarz and averaging over the defect and matching prove (6), since the marginals do not depend on them. Independent private randomness on either side is permitted by conditioning it out and using the variance of a conditional mean.
