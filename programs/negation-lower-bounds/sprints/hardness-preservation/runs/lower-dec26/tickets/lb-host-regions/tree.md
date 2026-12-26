# Two nested gates suffice even with sharing

**HOST · family · consequence of the [local replacement bound](reserve.md).** Keep the exact strip and promises there. Consider any DAG of AND and OR gates of arbitrary depth. A leaf can test **any** Boolean predicate on a specified set of at most $`b=\lfloor L\rfloor\lfloor L/\ell^2\rfloor`$ positions. This includes signed literals. Define each gate's scope as the union of the leaf scopes below it. Require disjoint child scopes at each AND gate. There is no constraint on overlap at OR gates or between leaves not joined by an AND on the same proof tree.

**Claim.** The number of gates plus wires must exceed $`2^{c\nu/2}`$ for all sufficiently large lengths. The proof gives every leaf function unit gate price, charges sharing once, and does not require any common partition. With literal leaves alone it gives the stronger $`2^{c\lambda/32}`$ lower bound. Here $`\lambda=\log_2 m`$ and $`\nu=\log_2\lambda`$.

This covers a way of organizing regional tests by decomposable conjunctions, including different orders and groupings in different branches. At a general CNF gate, two clauses can read the same region or even the same bit. The unrestricted signed source need not have this decomposition.

## A list of functions indexed by gates and pairs

Make all gates binary and all OR children have the same scope as their parent. Also give the root the full scope. For each missing bit conjoin a fresh tautology on that bit, using disjoint conjunctions. Binarize ANDs by grouping their children. At an OR, complete all children to its original scope and then binarize. Constants may be leaves with empty scope. The new size is at most $`O(m(s+1))`$ for original size $s$. Each new leaf has at most one position. All ANDs remain decomposable.

For each gate $g$ list its function on its scope $`U_g`$. For each ordered pair $`g,h`$ with $h$ a proper descendant of $g$, list the following function on $`U_g\setminus U_h`$. Take the OR over directed paths from $g$ down to $h$. Along a path require the AND of all **sibling** functions at the AND steps. There is no requirement at the OR steps. The siblings depend only on the scope difference by disjointness and nesting. This definition charges one arbitrary predicate per pair to the list in [the replacement claim](reserve.md#a-list-fixed-before-drawing-the-winner). It does not expand the circuit by paths.

Suppose $`s\le 2^{c\nu/2}`$. All these predicates fit the first list there since $`\nu=o(\lambda)`$ and $`\lambda=o(c)`$. All leaf scopes fit the second list. For literal leaves, use **no** second list since each leaf automatically contains fewer than $`d=\lfloor c/2\rfloor`$ pivots eventually. Even $`s\le 2^{c\lambda/32}`$ then fits the first list after squaring the enlarged size.

Take the resulting winner $X$ with background $B$ and pivot set $K$. Since the circuit must accept, unfold a proof tree by keeping both inputs at each AND and choosing one true input at each OR. A change inside the scope of a tree node preserving its truth preserves root truth by disjointness at every AND on the way up. For any ancestor and descendant in this tree, the path between them witnesses truth of the listed predicate for their pair. If we replace just their scope difference preserving the predicate, some path still works and $h$ still holds because its scope was untouched. Thus $g$ and the root still hold. This remains valid for shared gates and if the new path differs from the original one.

## Choose the two scopes after seeing the proof tree

Contract the unary OR steps in the proof tree, retaining gate names at ANDs and leaves. This does not change scopes. For a node $u$ write

```math
 t_u=|U_u\cap K|,\qquad q_u=|U_u\cap (X\setminus B)|.
```

Both weights add at forks. All leaves have $`t_u\lt d`$. The root has $`t\gt k/16`$ and $`q=k`$. We show there is a subtree or the difference of a subtree and a nested subtree with

```math
 d\le t\lt 2d,\qquad q\lt 128d.
 \qquad (1)
```

Weights on a difference are obtained by subtraction. These bounds satisfy [the required conditions](reserve.md#a-list-fixed-before-drawing-the-winner) since $`2d\le c`$ and $`128d\le a`$ eventually. Thus there is a losing replacement still accepted by the root, proving the size claims.

To prove (1), suppose every candidate in the displayed pivot range has $`q\ge128d`$. Inductively, for each $u$ with $`t_u\ge d`$ we can choose $v$ below it, possibly $u$ itself, with

```math
 t_u-t_v\lt d,\qquad q_u\ge q_v\ge 32(t_v+2d).
 \qquad (2)
```

* With no child reaching $d$, $`t_u\lt2d`$. Take $`v=u`$ by the assumed subtree price.
* With two children reaching $d$, add their inductive bounds. Less than $2d$ pivots in total are lost by passing to the chosen descendants, so $`q_u\ge 32(t_u+2d)`$. Take $`v=u`$ again.
* With just one such child retain its chosen $v$ if $`t_u-t_v\lt d`$. Otherwise $`d\le t_u-t_v\lt 2d`$ because the other child has fewer than $d$ pivots. By the price of that difference, $`q_u\ge q_v+128d\ge32(t_u+2d)`$. Choose $u$ itself.

At the root (2) forces $`k=q\ge32t\gt k`$, a contradiction. This also explains the use of two gates. In a chain the first subtree reaching $d$ pivots may already contain most of the other weight.

## Scope and checks

[Bova, Capelli, Mengel and Slivovsky, Theorem 6](https://www.ijcai.org/Proceedings/16/Papers/147.pdf#page=4) give the balanced rectangle extraction for decomposable negation normal form. [De Colnet and Mengel, §4, Theorem 5](https://repositum.tuwien.at/bitstream/20.500.12708/193032/1/De%20Colnet-2023-Journal%20of%20Artificial%20Intelligence%20Research-vor.pdf#page=11) allow an adversarial subtree choice on each proof tree. Here the cut can use the **difference** of two nested scopes to meet two simultaneous weight constraints. Only the side being changed is listed. The polynomial-image replacement argument supplies the obstruction for this partial function.

[Tree.lean](Tree.lean) proves (1) by induction, including the nested difference, for all binary trees with these leaf weights and $`d\le t`$ and $`q\lt32t`$ at the root. The three reports at trust zero used at most `propext`, `Classical.choice` and `Quot.sound`. The scope interpretation, gate count and probability argument remain hand proofs. No independent review or priority claim.
