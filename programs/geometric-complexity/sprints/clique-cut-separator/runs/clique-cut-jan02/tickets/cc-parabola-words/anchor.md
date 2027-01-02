# Removing every word difference at a compulsory increase near an anchor

Use the [price and the signed differences](mass.md). Call an entry **compulsorily zero** at $W$ if a serving vertex $q$ winning there has $`F_i(\ast,q)\gt0`$. This is the test in [the parent](../cc-parabola-defect/switch.md#what-has-to-increase) at `11092bb5714a9af66cdc59d9941c3f18783b3b80`. It implies zero in every admissible payment at $W$. The reverse need not hold. Endpoints in the following result can be arbitrary genuine prices, different for every entry.

## Result on the same full table

Start with any body of lift size $a$ and joint width $b$. Fix any unit anchor $z$. Let $X$ consist of **all** words tight there, including $`\ast`$. Let $D$ be the span of the triples tight on every word in $X$. Write $`\pi`$ for the quotient of pair space by $D$ and $C$ for the nonnegative triple cone. There is a single witness for the **whole** real table of costs at most
```math
                 2a,\qquad 3b+1+2\binom m2 ,                         \qquad (1)
```
and a relative neighborhood of $z$ in the unit hull with this property.

For every target $Y$ there with $`\pi Y=0`$ or $`\pi Y`$ on an extreme ray of $`\pi C`$, any positive payment $`c_i(Y)`$ with compulsory zeros at both endpoints of
```math
                       Y=(1-t)A+tB,\qquad 0\lt t\lt 1
```
in the constructed selection uses an entry **constant in the word at every vertex**. This holds even without requiring a positive drop. It holds with arbitrary positive mixtures in place of the two endpoints. No common endpoint list across entries is needed. In fact on each word-dependent entry where the star column is ever positive, the chosen coefficient at these targets is at most its endpoint average. The price, the column list and the payments are fixed before any endpoints or target are chosen.

This covers the directions tested in (3) of [the word bound](mass.md#bound), simultaneously at all sufficiently small radii. Thus an order-one cancellation on those words at a given vertex does **not** imply it comes from an increase with the two compulsory zeros. The support and every deficit in this result are exact, including at ties and strictly losing vertices.

## The component on the tight words

Use $R$ for the initial body, with support $h$. Every atom of a law for $z$ belongs to the tight list by positivity. Take $`z_0`$ equal to the sum of all tight triples, each once. This is nonzero and in the relative interior of their cone in $D$. Let $Q$ be the maximizing face of $R$ at a **generic** positive combination $`z_1`$ of all these triples. Specifically, avoid every tying hyperplane between vertices whose difference does not vanish identically on $D$. Then all vertices of $Q$ agree on $D$. Equivalently one can choose $`z_1`$ in an arbitrarily small relative neighborhood of $`z_0`$. Choose $`q_0\in Q`$ and set $`H=Q-q_0`$. Its vertices annihilate $D$. It costs at most $a$ inequalities by restricting the old lift by one equation and translating.

For any $`W\in C`$ and $`x\in X`$ the loss $`U_W(x)`$ factors through $`\pi W`$. The same is true of each deficit of $H$. This smaller table on $`\pi C`$ has width at most $b$. For each nonzero ray of $`\pi C`$ choose one representative and one genuine lift $W$ of it. At $`z_1+\tau W`$ for sufficiently small $`\tau\gt0`$, all winners in $R$ lie in $Q$ by finiteness. The loss on $X$ is $`\tau U_W(x)`$, and the deficit of every $`q\in\mathrm{vert}(Q)`$ is $`\tau`$ times the deficit of $`q-q_0`$ at $W$ in $H$. Use the old coefficients divided by $`\tau`$ at the representative, with the old columns for $X$ and the corresponding vertices of $Q$. Continue homogeneously on the ray, and use zero at zero. This gives one list with coefficients $`p(\pi W)`$. All these choices can be made once. No input law is consulted when selecting among descriptions of the same reading.

The quotient cone is pointed. Indeed the sum of the losses on $X$ is zero exactly on the tight triples among the generators and strictly positive on all remaining generators. Thus if $`\pi Y`$ lies on an extreme ray, each projected summand in any positive decomposition lies on that ray or is zero. The same observation handles $`\pi Y=0`$. Consequently $`p(\pi Y)`$ equals its average in **every** such interpolation.

## The other words and the common vertex

Use $`R+H`$. At each actual vertex fix a decomposition into an old vertex $q$ and a vertex $v$ of $H$ by exposing it. Use this choice for all words.

* For the quotient list, use its own entries on $X$ and its star entries on every other word. These contribute the entire deficit of $v$ throughout and exactly the desired losses on $X$.
* Away from the neighborhood, use the old list with its own columns on words outside $X$ and the old star columns on $X$. This pays the remaining losses and the entire deficit of $q$.
* Inside the neighborhood turn off that second list. Use a duplicate of the old list with the **star columns on every word**, paying the deficit of $q$. Pay the strict words separately by the following fixed entries. Turn off the duplicate and those entries elsewhere.

For $`d=\binom m2`$ let $M$ denote mass, $`u=W-Mz`$ and choose $`\delta\gt0`$ so small that
```math
        U_z(x)\ge\delta\sum_{j=1}^d |L_{xj}|
               \qquad (x\notin X),\quad U_W(x)=\sum_j L_{xj}W_j .
```
There are finitely many strict words. Use the closed patch $`|u_j|\le\delta M`$ for all $j$. On the patch use $M$ and $`\delta M\pm u_j`$ as the $`1+2d`$ coefficients. At a strict word take the nonnegative remainder $`U_z(x)-\delta\sum_j |L_{xj}|`$ on the first entry and $`|L_{xj}|`$ on the sign of $`L_{xj}`$ at each position. All these columns vanish on $X$ and in particular on the star. All payments are nonnegative. Either convention at the outer boundary gives the same numerical table. Choose the patch convention there, with zero payments at zero, and continue homogeneously.

This proves (1). For the quotient list the coefficients interpolate exactly at the targets. For the second list they vanish at the target. The duplicate is constant across words. The last entries never have a positive star column at any vertex and hence cannot have the compulsory zeros being tested. This proves the stated conclusion. Even if the initial body already has arbitrary scaled comparisons attached, the argument applies to the resulting costs. This is an existence result for real lists. Neither the scales nor the ray choices have a uniform precision or generation guarantee.

## All triple directions on free labels

Suppose a partial coloring leaves a set $I$ of free labels and every extension belongs to $X$. For any $`e\subseteq I`$ of size three the ray of $`\pi t_e`$ is extreme. Indeed suppose a genuine sum has the same image as $`t_e`$. On the partial coloring all its positive atoms have monochromatic indicator supported inside the monochromatic event of $e$. Every triple other than $e$ misses a free label of $e$. If it ever has value one, choose that missing bit, and any other missing bits, to make $e$ mixed without changing its own value. This is impossible. Thus all such triples have value zero throughout the subcube. Evaluating at an extension constant on $e$ forces the mass on $e$ to be exactly one. The remaining terms are now zero on **all** of $X$ by nonnegativity and the quotient equality. They project to zero, proving extremality. This also works for any choice of partial coloring allowed by the same $z$.

In particular all prices $`(1-\rho)z+\rho t_e`$ on these directions belong to the patch for sufficiently small $`\rho`$, uniformly over $e$. The argument keeps **all** words, including those outside the subcube and all other ties at the anchor. It applies unchanged to the common parity price and to any fixed normalized doubled comparison price. These are separate choices of anchor. Directions projecting to a sum of different rays, changes of anchor with the same budget, and compulsory zeros defined by columns other than the common star require additional arguments.
