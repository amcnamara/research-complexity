# Pricing departures from the span

Consider the [same crossing](crossing.md) with a single tag block $B=1$, hence $d=N-2$, and allow any ordering of the nonanchor words. Write $`D=n(n+1)/2`$, let $`p_i`$ be the lifted vertex of word $i$ in the list and $e$ the lifted vertex of the second anchor. The first anchor is zero. Use the whole [space of side and wall readings](span.md), denoted by $S$.

Take **any** homogeneous exact child for $`h_n`$ with $`M'`$ physical maxima. Let $`b_*`$ be the dimension of the span of its readings modulo $S$. One additional independent function requires at least one new maximum. Counting dimension here allows unbounded sharing and all changes of basis. For a subspace $W$ of the raw gradient space, let $`J(W)`$ count consecutive pairs $`p_i,p_{i+1}`$ that are linearly dependent in the quotient by $W$, including a zero member.

**Claim.** For some $W$ containing $e$, of dimension at most $`b_*+1`$, one has

```math
             M'\ \ge\ b_*+N-2-J(W).                                \qquad (26)
```

There are orders for all large $n$ for which every redesign saving $`\Omega(N/n)`$ over (22) must have $`b_*\ge D-O(n\log n)`$. This holds even when the redesign is chosen after the order. It is a necessary change of readings, insufficient for a new lower bound on unrestricted size. In this single-block test the order is chosen to price a much larger change than the one exclusive closer.

## One subspace for every skip

Write each maximum as a positive part of a gap, with linear additions free. Read the gates in order. If a reading is independent modulo $S$ of earlier selected readings, select it. Otherwise subtract a combination of the earlier selected readings to leave a function $f$ in $S$. Keep this as the adjusted reading. These operations are triangular and cost no maxima. Every earlier wire is in the span of raw inputs, earlier selected functions and earlier adjusted readings. At the end the output in $S$ uses just raw inputs and adjusted readings, since the selected functions are independent modulo $S$.

In each adjusted reading expand the unique coefficients in the [displayed basis](span.md#independence) and absorb its purely linear term into the raw inputs. Expand each gate gap using raw inputs, earlier selected functions and the remaining basis functions from earlier adjusted readings. For each selected gate put its resulting raw gap row into $W$, together with $e$. Fix these expansions once. There are $`b_*`$ selected gates.

Let $l$ be the greatest prefix index already reached by the adjusted readings, initially zero. Suppose the next adjusted reading first reaches $`j\gt l`$. On the open set

```math
          \mathcal U_l=\{u:s_i(u)\lt\min(0,b(u))\text{ for }1\le i\le l\}
```

every earlier basis term is $`0,b`$ or $`\max(0,b)`$. Here $`b(u)=e\cdot u`$ is the second anchor score. Thus every gradient of an earlier selected reading on an open linear piece in this set belongs to the **same** $W$, by induction over the selected gates. The current positive part adds at most its own raw row $w$. Subtracting the selected readings and a linear term therefore leaves **gradient differences** in $`W+\mathbb R w`$. No term from a discarded branch is assumed to cost zero.

In fact this space contains all $`p_i`$ for $`l\lt i\le j`$. Use the coefficient at $`A_j`$ if nonzero. Put the second anchor strictly above the scores to be tested. A tie between zero and $`s_j`$ above all remaining scores except $b$ gives the jump in direction $`p_j`$. For $`l\lt i\lt j`$ put $`s_i=s_j`$ below $b$ and above zero, with all remaining scores below zero. Only $`A_j`$ among terms of index at most $j$ can then bend on this pair. This yields $`p_i-p_j`$. The tests exist inside $`\mathcal U_l`$ by the [four-word simplex](span.md#prices-for-the-proof) and generic perturbation to remove other ties. If using $`B_j`$ instead, exchange the two anchors. The first jump now gives $`p_j-e`$, and $e$ is already in $W$. If only $`C_j`$ has a nonzero top coefficient, tie zero with $`s_j`$ above $b$, and for the pair tests put both anchors below the tied scores and above the rest. The same jumps follow.

Hence every consecutive pair inside $`(l,j]`$ is dependent modulo $W$. There are $j-l-1$ such pairs, disjoint **as positions** across increases of the running index. The index must reach $d$ since the output is $`C_d`$. Thus at least $`d-J(W)`$ unselected gates are needed in addition to the selected ones, proving (26). For zero new dimensions the extra mark argument in (25) gives the sharper exact $N-1$.

## An order uniform over all real redesigns

Here is a quantitative version, with deliberately loose constants. For every sufficiently large $n$ there is a single order in which

```math
        \dim W\le D-40n\log_2 n
        \quad\Longrightarrow\quad J(W)\le 4N/n^2                     \qquad (27)
```

for every real $W$.

**Few words in a deficient subspace.** A linear subspace of dimension at most $`D-40n\log_2 n+1`$ contains at most $`N/n^6`$ lifted words for large $n$. Indeed, on these words at least $`40n\log_2 n-1`$ independent relations among the single and pair monomials hold. Eliminate to distinct leading monomials in degree then lexicographic order. At most $n$ are singles. Greedily choose disjoint leading pairs, discarding at most $2n$ pairs per choice. This gives at least $`18\log_2 n`$ disjoint pairs for large $n$.

All monomials are spanned on this set by the squarefree monomials avoiding those pairs. For a monomial containing a chosen pair, substitute its relation times the remaining factors. Each term decreases in the order, also after reducing bit squares. Induct. All functions on the word set are spanned by monomials, by expanding point indicators. Each disjoint forbidden pair multiplies the available count by $`3/4`$, which proves the estimate. This is a degree-two evaluation rank argument.

**Dependent adjacencies.** For fixed $W$ as in (27), at most $`N/n^6`$ vertices map to zero. They account for at most $`2N/n^6`$ consecutive pairs in any list. Every class of nonzero proportional images also has size at most $`N/n^6`$ by adjoining one representative to $W$. Choose a uniform permutation of the $d$ nonanchor words. If $`J(W)\gt4N/n^2`$, for large $n$ there are at least $`q=\lfloor N/n^2\rfloor`$ disjoint adjacent position pairs with nonzero proportional images. Indeed the nonzero bad edges lie on a path and at least half can be taken disjointly. For fixed positions, reveal the pairs successively. After choosing the first word of each pair, the conditional probability for its mate is at most $`2/n^6`$ since at least $`N/2`$ choices remain. The failure probability is bounded by

```math
      \binom{d}{q}(2/n^6)^q\le(2\mathrm e d/(q n^6))^q.
```

**Finite patterns.** There is no union over a continuum of probabilities. For the quotient map $`\pi`$, the dependent pairs are exactly those whose exterior products $`p_i\wedge p_j`$ lie in the kernel of $`\bigwedge^2\pi`$. The span of the products in that kernel recovers exactly the same subset of the finite list. A basis from the list has at most $`\binom D2`$ members. Thus at most $`(1+N^2)^{\binom D2}`$ bad-pair patterns occur. Apply the probability bound to one representative subspace of the required dimension per pattern. The logarithm of this number is $`O(n^5)`$, while the log failure bound is at most $`-\Omega(N\log n/n^2)`$. This proves (27), with randomness used only for existence.

Combining (26) and (27), $`b_*+1\le D-40n\log_2 n`$ implies

```math
                    N-1-M'\le 1+4N/n^2-b_* .
```

In particular even a subspace of outside repairs of dimension $`(1-\epsilon)D`$ for fixed $`\epsilon\gt0`$ cannot save order $`N/n`$ over the pruned side for these orders. This test does not cover every order or force a small $`b_*`$ at a minimum. The reviewed lower bound for unrestricted **total** cost is already larger than $D$. This argument prices **where** new readings must come from.
