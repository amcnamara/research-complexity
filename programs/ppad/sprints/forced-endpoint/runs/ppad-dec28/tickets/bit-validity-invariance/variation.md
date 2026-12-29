# How many raw coordinates can vary in a short sparse print?

For any Boolean circuit on $n$ bits with $g$ binary gates, let $V$ be the set giving a designated bit. Suppose $`1\le t=|V|`$. Let $`v(V)`$ count the input coordinates on which **both** values occur among members of $V$. With binary logarithms,

```math
v(V)\le \log t+\big(10(g+1-n+\log t)+2\big)\log(2t) .\qquad (6)
```

This concerns functions and **all** implementations. At length $M$, a genuine shared verification circuit with at most $`n+O(\log M)`$ gates and polynomially many invalid names thus confines all invalid names to a subcube of dimension $`O(\log^2 M)`$. For an empty list the confinement is trivial. The bound applies without a promise on the costs of computing the maps themselves, provided the charged verifier alone satisfies the gate bound. The squared logarithm cannot in general be reduced to a single logarithm.

## A read-once estimate

In a binary tree whose raw leaves are distinct and with any constants, suppose exactly $`m\ge1`$ assignments to its leaves give a required output. At most $`2\log m`$ coordinates vary among them.

Use induction. A constant or a single leaf gives the bound directly. If each child value is fixed on the required assignments, counts multiply and variations add. If just one child value varies, all assignments to that child are allowed alongside the fixed-value fibre of the other. Use its number of raw leaves and the induction hypothesis on the other child.

If both child values vary there must be a matching of two permitted value pairs, covering both values on both children. With $a,b$ raw leaves respectively, the two fibre sizes of each child are positive integers summing to $`2^a,2^b`$ respectively. The sum of the two matched products is at least $`2^a+2^b-2`$, by minimizing separately in each first fibre size at its two endpoints. This is at least $`2^{(a+b)/2}`$ as $`a,b\ge1`$. Even counting every coordinate gives the estimate.

## A path with two boundary values

Consider a chain of binary gates starting at a bit $A$ and ending at a bit $B$. At each gate the other input comes from a read-once tree on fresh variables, disjoint across the chain. Let $X$ be the set of all these variables. An assignment $x$ to $X$ induces a unary transformation $`T_x:A\mapsto B`$. For a nonempty set of endpoint pairs $E$ assume that for each $`(a,b)\in E`$ the fibre $`\{x:T_x(a)=b\}`$ has size between one and $t$. We claim at most $`2\log(2t)`$ coordinates vary over the **union** of these fibres.

* If an initial value has two allowed final values, at most $2t$ total assignments are possible to $X$. A single pair is covered by the read-once estimate. If both initial values have the same single final value, treat $A$ as a fresh raw leaf and apply that estimate with $`m\le2t`$.
* Otherwise the two pairs form a permutation. The union consists of the assignments giving this permutation or a constant transformation. Its size is at most $2t$. If every step is always invertible, the two fibres coincide. Use the read-once estimate with the initial value fixed.
* If two distinct steps can each be made constant on the incoming bit, fix one such side assignment for each step in turn. Then the whole composition is constant for **every** choice outside that step, so the complement of its side variables has at most $`\log(2t)`$ variables. The two complements cover $X$.
* If only one step can be constant, its outside has at most $`\log(2t)`$ variables as above. If it is always constant, the entire cube is in the union. Otherwise there is exactly one value of its side bit for which the step is invertible. If the desired permutation occurs, fix the outside assignment witnessing it. Now every assignment inside that side tree gives the desired permutation or a constant, so the tree has at most $`\log(2t)`$ variables too. If the desired permutation never occurs, membership in the union is just the condition that this step be constant. This is one read-once side condition with all remaining variables free. Use the read-once estimate, counting free variables by their factor in the size.

This estimate permits arbitrary binary tables including ignored operands and does not require independence between the endpoints.

## From a circuit to the trees and paths

Trim to the output ancestors. Let $q$ count the retained gates, $a$ the distinct used raw inputs and $h$ the distinct used constants. A single raw or constant output is included as a one-node tree. Unseen bits contribute at most $`n-a\le\log t`$. Counting uses with multiplicity shows that the excess over one use for every nonroot node is

```math
\rho=2q-(q+a+h-1)=q+1-a-h\le g+1-n+\log t .
```

Cut the outgoing uses of each node with at least two uses, retaining that node as a tree root. Each cut use leaves a marked input position in its receiving tree. There are at most $`\rho+1`$ roots and at most $`2\rho`$ marked positions since $`d\le2(d-1)`$ for use count $`d\ge2`$. Each original raw input now belongs to exactly one tree.

In a tree without marks consider the root values occurring in $V$. For each one, fix a global example attaining it. Replacing the tree's raw variables by any assignment yielding that same value preserves the global output. Thus each such fibre has size at most $t$. If both values occur the whole cube has size at most $2t$. Otherwise the read-once estimate applies. In either case at most $`2\log(2t)`$ coordinates vary.

In a tree with marks retain the paths from the marks to the root. A branching vertex in this retained tree combines two retained children. Along the other stretches each gate combines a retained child with a mark-free side tree. With $l$ marks there are at most $2l$ such stretches, since each starts above a mark or above one of at most $l-1$ branching vertices. Their side trees account for every raw leaf of the tree. For each stretch take all endpoint pairs attained in $V$. For any such pair, fix an attaining global assignment, and vary just the variables of the side trees while preserving the endpoint transition. The lower endpoint is unaffected by acyclicity and absence of further uses of those variables. The upper value is unchanged, and no interior wire of the stretch or side tree has an outside use. Thus every resulting assignment still belongs to $V$. This gives exactly the size hypothesis of the path estimate.

Summing the contributions from unseen inputs, at most $`\rho+1`$ unmarked trees and at most $`4\rho`$ stretches proves (6).

## Sharp order and limitation

Use $l$ selector bits and $l$ disjoint blocks of $l$ bits each, for $`l\ge2`$. Accept exactly when one selector is on and every block except its chosen block is zero. Add $`2^l`$ padding bits fixed to a specified word containing both a one and a zero. All selectors and block bits vary. There are $`t=l2^l`$ accepted names. Per block use $l-1$ OR gates and one test against the selector. Combine the failures by OR. Track whether one selector has been seen and whether two have been seen with a constant number of gates per selector. Finally require the prescribed padding with one gate per bit. This costs $`n+O(l)`$ gates.

Complement that indicator as the validity result and use [the free maps](sparse.md#realizing-a-validity-function-at-no-additional-gate-cost). With a constant predicate and no suffix gates the length is $`M=\Theta(l2^l)`$, the invalid set meets the cubic bound and its varying coordinates number $`l^2+l=\Theta(\log^2 M)`$. An argument based solely on exhaustively reading the smallest containing subcube therefore need not have a polynomial clock. The [forest counting argument](limits.md#when-the-budget-alone-supplies-a-certificate) can still work at this gate count.
