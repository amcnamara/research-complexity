# One producer gate changes the answer

Use the [grouped labels, selector and decision](construction.md). The price $R$ always sums all-one rectangle counts of the one-hole matrices over **all physical nodes**, including leaves. The maximal language accepts a proof when the decision is true on its support. It has $`R=O(n)`$ both on the specified minimum producer and on a producer with one additional gate.

## Minimum producer

In the read-once formula $Q$, let a hole lie in either of the two halves of $D$, including the root of that half. Every context includes a complete word on the other half. Those $d$ positions are distinct, so they determine a unique polynomial $p$ of degree less than $d$ by interpolation.

A selector-one context accepts all rows. So does a column whose other labels already violate $p$. Cover those columns by one rectangle. Every other column accepts exactly when some label in the row disagrees with $p$ at its point.

For each point $i$ usable inside this node, compare the chosen value there with $`p(i)`$ one binary digit at a time, in either direction. The row set consists of rows using that point with that digit. The column set consists of remaining contexts with the opposite digit. This uses at most $`2\lceil\log_2 q\rceil`$ rectangles per such point, valid also for rows occupying only some of the available points.

* Inside a balanced OR of values at a **single** point, a column either accepts all rows or forbids just the value $`p(i)`$. For a node on $a$ values take one rectangle for full columns and compare the local indices of the other columns' forbidden rows using at most $`2\lceil\log_2 a\rceil`$ additional rectangles. The sum of these costs is $`O(q)`$ per point. At depth $j$ there are at most $`2^j`$ nodes of size at most $`\lceil q/2^j\rceil`$, giving the convergent geometric sum after reversing the levels.
* Above individual point ORs, each point is below $`O(\log q)`$ ancestors within its half. The digit rectangles thus total $`O(q\log^2 q)`$ there, plus a constant per node.
* At $D$ there are only two selector columns. At the selector OR there are two rows. The overall root has one column, and every leaf at most one row.

There are $`2dL=\Theta(q)`$ points, so the total is $`O(q^2)=O(n)`$. These are genuine covers of the splice tests. The individual side tests can be evaluated in polynomial time, by the same interpolation as for the source.

The small covers allow many changes of language. For any subset of the $Lq$ labels of the first group, accept on the optional selector-one branch just when the chosen first label is in this subset. Keep the compulsory selector-zero test. Membership of a completed proof depends only on its support. At each cut the selector-zero part restricts the old cover by where that selector is present, inside or outside. The optional part requires two presence tests, for the selector and for a label in the subset, each the union of an inside and an outside rectangle. A constant factor and at most four extra rectangles per node suffice. All $`2^{Lq}`$ choices are distinct and have linear total count.

At the first half root the maximal language has, on selector-zero columns, the inequality matrix of the two interpolated polynomials. All $`q^d`$ polynomials occur on either side. Rows are missing disjoint nonempty classes of these columns and are full on selector-one columns. Hence the $`q^d`$ row types are prime. The columns with a missing class are prime as well. This is a separation from prime width. Its proof does not use a prime-width cost for the ticket.

## All producers with the minimum gate count

Consider any positive binary DAG computing this same $B$ with $n-1$ gates. Merge equal input leaves and take the output cone. Every variable is essential. The wire count $`2b\ge b+n-1`$ is tight. There is no room for a constant vertex, unused gate, or repeated consumption. Indeed every non-output vertex already needs one outgoing wire, counting two reads by the same gate separately. Thus the cone is a formula with one occurrence of each variable.

Each proof of such a formula is inclusion-minimal for truth. At a product the child variable sets are disjoint. At an OR a proof confined to one child uses no variable of the other, which is false on its all-zero input. Induction proves the claim. Conversely every minimal true input enables a proof of precisely that support. Here the minimal true inputs of $B$ are exactly the words with one selector. On selector zero the obligations are forced on those supports even if there are multiple proofs of the same support. All enabled proofs at a polynomial graph $`Y_p`$ with selector zero would have false supports. The [separator lower bound](separator.md) thus applies to **every** minimum producer, regardless of the new rectangle price.

## A single extra paid gate

Take $`Q'=Q\land Q`$, with both wires reading the same physical output. It computes exactly $B$ and costs $n$ gates. Accept all true supports. When $`B=1`$ and $`u_1=1`$ choose a proof using that selector and repeat it. When $`B=1`$ and some group has two available labels, choose the two proofs differing there. Their joint support satisfies $A$. In the remaining true case repeat a non-fitting word. Conversely any enabled acceptance implies $f$ by monotonicity. Thus

```math
 J_{K'}=f,\qquad J=f\text{ works with }S_0(J)=O(n).
```

A pair rejects exactly when both proofs use selector zero and the **same fitting word**. At any hole in $Q$ the other invocation is complete. At most one filling can reject, since a given word and selector determine the entire read-once proof uniquely. If there are $a$ rows, take one rectangle for all full columns and compare row indices against the forbidden row of each other column in $`2\lceil\log_2 a\rceil`$ rectangles. This single cover includes both possible uses. At the new root one rectangle suffices.

The balanced OR nodes have total cost $`O(n)`$ by the size calculation above, applied within each group. An AND subtree over $j$ groups has at most $`2(Lq)^j`$ rows, hence costs $`O(1+j\log q)`$. The sum over these ANDs is $`O(d\log(2d)\log q)=o(n)`$. The new total is again linear. The old size and the new size differ by just **one gate**, even with the same guard, support-only acceptance and linear covers.

## Scope if producers may be optimized

The example therefore cannot refute a polynomial conversion free to enlarge the producer. In general, if new rectangle counts are unrestricted, adjoin an OR branch computing $A$ to any supplied producer for $B$. This costs at most $`b+s+1`$ gates and preserves $B$ since $`A\le B`$. The maximal language covers every true input, by the new branch on $A$ and the old witness on misses. Its enabled answer is $f$. In this relaxed model a polynomial positive replacement exists exactly when $f$ has polynomial positive size in the given price. One direction takes $J=f$ and the other computes $`A\lor J`$.

With a polynomial new-cover requirement, if languages may use branch tags, accept the old language on the old branch and all proofs on the added one. The covers extend with linear overhead. If acceptance must be a function of support, that rule could assign different values to the same support. The argument does not bound the price of reconciling such overlaps in general. On the family above the one-gate construction is support-only and needs no such exception.
