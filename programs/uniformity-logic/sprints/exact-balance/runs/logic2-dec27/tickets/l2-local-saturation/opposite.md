# A positive saturation test at the majority threshold

[Sign criterion](balance.md) · [leaf example](torus.md#subdivision-pattern) · [verification](opposite.py)

Here is a control for the remaining direction of the sign argument. It uses genuine successes lost at the marked vertices of the leaf example. **No graph gives a strict majority to this predicate**. Nevertheless it accepts every sufficiently large even order with component bound 18.

For mark $r$ let $P$ require that no neighbour is a leaf and that some vertex $z$ at distance two has $`N(z)\subsetneq N(r)`$. This uses only ordinary two-name rank at most three with the singleton. Membership in $`N(r)`$ is the rank-one test of adjacency to the mark. A neighbour of the mark is a nonleaf just when it has an unmarked neighbour. At $z$ ask that every neighbour is adjacent to the mark and that some vertex adjacent to the mark is a non-neighbour of $z$. Use the vote

```math
 P\land\phi_{8s}.
```

On the common ordinary type $H$ in the [balance theorem](balance.md), $P$ is false. On the leaf variant of the subdivided hexagonal torus, every designated corner satisfies $P$ by the leaf two steps away. Loss of its unique witness changes a true vote to false. The cancellation obstruction there applies to these votes with the adverse sign. It concerns the input graph and the method. These tori need not be balanced.

## Injection into failures

Call the successful marks winners. Every winner has degree at least two, by strict inclusion of a nonempty neighbourhood. Assign each winner two steps from a leaf to one such leaf's parent. Each parent receives at most two assignments. Match them injectively to the parent and one leaf there. These are failures. Different parents use disjoint resources, since an assigned parent has a winner neighbour and a leaf neighbour.

Each remaining winner $r$ has a dominated point $z$ of degree two. Indeed it cannot dominate a leaf, so $r$ itself is cubic. Choose one such $z$. Its two neighbours $a,b$ are both adjacent to $r$. Thus $z$ has no leaf neighbour and cannot itself be a winner. Otherwise it would dominate a leaf attached to $a$ or $b$, which would have put $r$ in the first group. The point $z$ has not been used in the first group and can pay for one winner choosing it.

At most two winners choose the same $z$. If there are two, say $r,s$, both $a$ and $b$ have neighbourhood $`\{z,r,s\}`$. Neither can be a winner. To see this for $a$, no leaf can be attached to $z$, $r$ or $s$. A degree-two point dominated by $a$ could not be adjacent to $z$ since both neighbours of $z$ are cubic. Its neighbours must then be $r,s$. That fills all six vertices into a component isomorphic to $`K_{3,3}`$ with one edge deleted. This has diameter three, contradicting success at $r$. The same reasoning applies to $b$. Use $a$ for the extra winner. It has no leaf neighbour, is cubic, and its only degree-two neighbour is $z$. Hence there is no collision with any other payment. This finishes the injection.

## Two exact populations

Use a cycle on sites zero through seven in order. At each of the four pairs $`(i,i+4)`$ join both sites to a new vertex with its own leaf. This gives order 16. Every site has a leaf at distance two and a leaf at distance four, the latter at the pair two sites over. Only the eight sites win.

For order 18 remove edges $`(7,0),(0,1),(1,2)`$. Add vertices $u,v$, both adjacent to sites zero and one. Also join $u$ to site two. The eight sites still pass $P$, and $u$ dominates $v$. The leaves at the pairs with indices

```math
 (1,0,0,1,2,3,0,1,3)
```

are at distance four from sites zero through seven and $u$ respectively. These distances follow along the indicated cycle segment or via the new common neighbours, and are checked directly in the replay. By the injection this gives exactly nine winners.

Every even order at least 112 is a sum of 16 and 18. After halving, use zero through seven copies of nine to fix the residue modulo eight. At 56 through 62 the required numbers of copies are respectively zero through six. At 63 and above there is room for all seven. Repetition is valid since the displayed predicate is component-local at every size. Below 112 there are just finitely many cases. This gives a bounded balanced witness whenever the order is accepted.

Run `python3 -B opposite.py`. It checks both orders, a pair of winners using the same dominated point, the payment counts on 12,911 labelled subcubic graphs through order six, and the votes on the leaf variant at periods 10, 12 and 18. This example separates the missing implication in the sign argument from a lower bound for the decision problem.
