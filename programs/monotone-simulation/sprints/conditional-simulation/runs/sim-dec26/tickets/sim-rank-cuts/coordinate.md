# If only one matching input bit is named

What makes the word requirement in the [completion obstruction](proof.md) consequential? Consider a weaker choice. For nonconstant increasing $f$, require a one-hot index $i(x)$ with $`x_{i(x)}=f(x)`$. One may view these as the $n$ positive candidate answers $`g_i(x)=x_i`$. They cover the cube. Even a whole chain can use one index, by extending it to a maximal chain and taking the bit that changes when $f$ does. Such an index by itself is not a certificate that the answer is correct.

Write $a$ for the **minimum** number of ones forcing a yes and $b$ for the **minimum** number of zeros forcing a no. Thus $a$ is the smallest yes weight and $n-b$ is the largest no weight. These are separate minima over inputs, unlike worst-case certificate complexity.

**Criterion.** A polynomial-size joint representation with a growing saving exists exactly if the same is true of the scalar answer and $a+b=o(n)$. As before the source premise, if made, is eventual ordinary size $`n^A`$ with fixed $A$. All ranks, gate counts and wires here refer to the [whole-cube cuts](proof.md#what-has-to-share-the-rank).

## Common ranks and their price

With no size limit the minimum rank count $K$ for this choice satisfies

```math
\max(a,b)\le K\le a+b-1.
```

Start at zero. While the answer is zero set the named bit high. This is possible since it must be a zero. The first $a$ points, of weights zero through $a-1$, are all no points. Successive choices on them must differ, so each step strictly increases rank by one-hot stability. Starting at the top and clearing the chosen bit gives the bound $b$.

Take minimum forcing sets $P$ for one and $N$ for zero. They must intersect, or both assignments could hold. Put a common member last in both lists. On a no take the first missing bit of $P$. On a yes take the first present bit of $N$. If their one-based positions are $j$ and $k$, use ranks $j-1$ on a no and $a+b-1-k$ on a yes. Both rules are nondecreasing and the two ranges meet at $a-1$ where the names agree. Thus each label is determined by rank. All cuts are increasing and have finite positive size by their up-set DNFs. This proof gives no polynomial bound for arbitrary $f$.

For polynomial size suppose the scalar score $2r+f$ has all its cuts in one positive DAG of size $S$ with $L$ ranks. Form a vector $V$ of the $2L-1$ nontrivial score tests (constants allowed) and the bits in $`P\cup N`$ once each. Use

```math
R=\sum V=2r+f+\sum_{j\in P\cup N}x_j,\qquad
K\le 2L+|P\cup N| .
```

The scalar answer is the parity of the number of true score tests. On $V$ alone a polynomial ordinary circuit can compute it and the indicated first-hit flags by scanning the two lists. In detail, exactly one of the counts zero through $2L-1$ is identified by adjacent unary thresholds with the upper one complemented. OR the odd counts for the answer. Prefix ANDs of present or missing bits and the complementary test at the selected position give the first hits. Gate the two choices by the answer and its complement and OR equal labels. This specification has size $O(L+n)$ and gives one hot bit. To actually pay for all complements, for $`m=|V|`$ form all positive weight cuts of $V$ and all tests omitting a single bit in $`O(m^3)`$ gates. On rank $j$, the complement of each bit is the test for at least $j$ other true bits. Propagate both signs of the specification on each rank. Clip each resulting positive output $g$ to $`[R\ge j+1]\lor([R\ge j]\land g)`$. These are precisely the odd cuts on every input. Total positive size is $`S+O(m^3+(m+1)(L+n))`$. The shared bisection and $n+1$ output masks from the first note finish the count. Conversely a one-hot selection alone supplies $f$ by masking and ORing the $n$ original bits at $2n-1$ binary gates and no NOTs. This proves the criterion.

## A failed projection test

An initial guess in this investigation was that the minimum number of ranks at unlimited size equals one plus the fewest pin assignments leaving a free coordinate projection. An attempted induction would pin a currently named coordinate and repeat on the restricted face. The next name can already be pinned. The following family disproves the guess even at polynomial cost.

Let $T$ be majority on $2s+1$ bits for $s\ge1$ and put $`f=\mathrm{Maj}(u,v,T)`$ with two fresh bits. Here $a=b=2$. Rank $r=f+u$ has positive cuts at polynomial size. Name $u$ at ranks zero and two, $v$ at rank one. At rank one $u$ differs from $f$, forcing $v=f$. A two-rank choice is impossible. At the bottom, switching the named zero high leaves a no but forces a rank increase. At the top, switching the named one low leaves a yes but forces a rank decrease. With two ranks the resulting yes shares the bottom rank, which is impossible because the singleton of the bottom name is a no and would lie between them if that name were high. Thus three ranks suffice and are necessary.

A projection onto $u$ or $v$ requires the other bit and $T$ pinned to opposite outputs by independence, costing at least $s+2$ pins, attainable. A projection onto a bit of $T$ requires $u,v$ pinned oppositely and all other $2s$ majority bits pinned, costing $2s+2$. Hence the minimum pin count grows while the common rank count stays three.

## Same target, different information requested

* **K3.** In [Kardeş v1, (1) and (6)](https://arxiv.org/pdf/2612.00464v1#page=4), either value can be forced on a recursive child of height $j-1$ by fixing $j$ seed blocks. At each node fix the fresh seed to that value by the corresponding endpoint and recurse down just one of the other two children. Fix both root children to force the root, leaving its entire HC input free. Consequently $`a,b\le 2j m_{\rm seed}=o(n)`$ for the fixed seed length. This stays polylogarithmic. If a scalar growing saving ever holds, one matching coordinate can also be supplied at a growing saving. Supplying a visible bounded-width certifying word is impossible at that saving by the first note.
* **Native HC.** For $`h=\lceil v/2\rceil`$ the first yes requires $`a=\binom h2`$ edges. This is linear in the number of input bits. Even the matching-coordinate requirement alone defeats a growing saving under all one-hot choices, independently of any scalar upper bound.

This contrast uses the fixed benchmark inputs. It does not transfer an HC selector lower bound to the K3 coordinate problem by restriction. The K3 selector can name a root-child bit already set to the correct value. The argument for full completions works across that same restriction because it tests a certifying word on the entire original cube.
