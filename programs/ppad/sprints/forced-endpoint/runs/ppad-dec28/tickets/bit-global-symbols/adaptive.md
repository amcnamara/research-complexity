# Keeping one input through the whole transcript

For the [same family and model](lines.md) let $r=n+1$, $n\ge3$. The exact cost with $p$ adaptive global questions is

```math
v+\ell\ \ge\ C_n(\max(0,r-p)).
```

Each question can inspect the entire endpoint, including both tags. Computation and tree size remain free. We charge no other input access because none is allowed. The result includes the [repeated-failure question](https://github.com/amcnamara/research-complexity/blob/8690a75663fcca6ba4c5e52926dfcb83aae8dd85/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-joint-answers/slices.md#adaptive-consequences-and-sharpness), whose replies all destroy intact slices.

## The finite game at any length

Move tested candidates to the leaves of the negative continuations as in [the one-call proof](lines.md#removing-the-graph-and-the-tests). Retain at most $`L=v+\ell`$ centres per leaf. Remove any query identical to an earlier question on that path by following the edge with the earlier answer. This uses the deterministic reply convention. We now have a tree of depth at most $p$ whose nodes are colourings $`F:D^J\to D`$ restricted to canonical labels. Different original functions restricting to the same colouring remain different questions. Even if their allowed answers could be correlated, the required guarantee here is over **all** deterministic rules legal for that index. Any assignment of permitted values to distinct original functions along a path extends to such a rule by arbitrary legal choices elsewhere.

Write $`N(X)=\bigcup_{x\in X}B_x`$. Let $Y(T)$ consist of the indices having some path in the tree $T$ with valid canonical witnesses but no hit. For a leaf with list $P$ this is the complement of $N(P)$. At a question with children $`T_a`$,

```math
Y(T)=\bigcup_{a\in D}\left(Y(T_a)\cap N(F^{-1}(a))\right).
```

An index in this union stays fixed from the first call to the failing leaf. It fails all the original membership tests there too. If a hypothetical prefix was impossible because an earlier test had to succeed, its candidate already covers the index. Thus success requires $`Y(T)=\varnothing`$. Conversely any tree with empty loss set yields valid questions by evaluating its colourings on the first failed comparisons and using the canonical candidates. This direction works even if all repeated calls can obtain fresh answers.

For a given tuple of child trees, there is a colouring making the root succeed exactly when every tuple of rows from the child loss sets has a full column, by [the box criterion](lines.md#removing-the-graph-and-the-tests). For this criterion one can freely **complete lines** in any child loss set. If two rows of a line belong to $Y$, adjoining the rest of the line preserves $N(Y)$. Indeed a word avoiding some point of the line in every coordinate also avoids one of its two existing points, by choosing the free entry different from the word's entry. The criterion only depends on the sets $N(Y)$, since a bad tuple exists just when they share a word.

## The projection test

Fix a coordinate $i$, a digit $t$ and a child tree. Replace **all** future witness words $d$ by words with $`d_i=t`$. Regard the restricted questions as functions on the other $r-1$ coordinates and project every leaf list onto them. Every failure in this smaller tree lifts to the whole line of indices with the same remaining coordinates and $`z_i\ne t`$. The path and witnesses work on every such index. A projected list miss already forces a miss in the full list. Coincidences of restricted functions impose no new consistency constraint in this test. We may even insist on consistency in the smaller tree, since the lifts are legal on the original distinct questions.

This has two uses. First, one projected failure puts a complete line in the enlarged loss set since $n-1\ge2$. Second, two distinct projected failures give two actual losses in **every** prescribed slice $`z_i=s`$ by taking $`t\ne s`$.

## Proof for the first global dimension

The zero-call result is the definition of the covering number, and [one call](lines.md) is established separately. For $`p\ge r`$ one candidate suffices, and for $p=r-1$ the [singleton bound](https://github.com/amcnamara/research-complexity/blob/8690a75663fcca6ba4c5e52926dfcb83aae8dd85/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-joint-answers/cycles.md#arbitrary-functions-at-the-first-informative-alphabet) rules out one candidate. Here $`C_n(1)=2`$.

It remains to take $`2\le p\le r-2`$. Put $k=r-p$, so $`2\le k\lt n`$ and $`C_n(k)=k+1`$. The latter holds because $k$ centres can be met in distinct coordinates, while $k+1$ constant centres suffice. Suppose $L\le k$. A tree can be padded at its root with a constant question if necessary. Each child has depth at most $p-1$. Apply the projection test to that child. The smaller problem has $n$ blocks. The [earlier slice lemma](https://github.com/amcnamara/research-complexity/blob/8690a75663fcca6ba4c5e52926dfcb83aae8dd85/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-joint-answers/slices.md#keeping-a-slice) gives a path leaving at least $`n-(p-1)=k`$ freely varying digits. That lemma uses only canonical labels, and each witness need work only on its own call. At a repeated colouring one may simply keep the earlier reply.

On $k$ free axes even a list of $k$ centres misses **at least two** words. Pad shorter lists to $k$ rows and assign one row to each of the $k$ axes, matching its entry there. If two rows differ in some column, choose assignments putting first one and then the other on that column. The resulting words differ and both meet every centre. If all rows are identical, match their first entry and vary the second freely. Extra free axes can be fixed arbitrarily.

Thus the enlarged loss set for every child contains a line in every direction and two distinct points on every slice. These imply `Lines` and `Thick` in [Lines.lean](Lines.lean). Empty root loss would give `Separates`, contradicting [the line argument](lines.md#the-line-argument). The upper bound uses one block per call followed by an optimal cover of the other blocks.

This extension uses no fresh formal premise. The game reduction, lifting, two-miss count and application of the earlier hand-proved slice lemma are hand arguments. The argument reaches $n+1$ blocks because a bijection to the remaining directions is used in the line lemma.
