# When sharing comparison tests gives a cheap conversion

Here is a sufficient condition visible at the inputs to a priority circuit. It permits arbitrary reuse of all test gates. It also gives consequences for **any** polynomial list of witness subcubes on the tournament relation, independently of the actual circuitry used to select among them.

## Overlap and private comparisons

Use $m$ nonempty distinct subcubes $`Q_i`$, each forcing its assigned witness, which together cover the inputs. A priority rule returns the label on the first satisfied test. Repeated labels are fine. Repeated cubes can be dropped after their first occurrence. Let $G$ have one vertex per test and join two tests if simultaneously satisfiable. Let $`\delta`$ be its degeneracy, the smallest possible maximum number of later neighbors in any vertex ordering. This ordering for counting purposes need not agree with the priority.

There is an integer list preserving even the [individual choices](choices.md) with

```math
T,M\ \le\ \#\{\text{nonempty cliques of }G\}\ \le\ m\,2^\delta . \qquad (11)
```

Indeed expand $`Q_i\prod_{j\lt i}(1-Q_j)`$ for each $i$. A mutually compatible family of literal cubes has a consistent union of literals, hence a common assignment. Exactly the nonempty cliques survive as products, each once at its last priority position, with coefficient of magnitude one. Every product forces its assigned witness. Charge a clique to its earliest vertex in the degeneracy ordering and choose a subset of that vertex's later neighbors. This proves (11), before any merging. For a gate DAG with these test wires, $`m\le K`$ since every forced witness here requires multiple literals. Thus bounded degeneracy gives a linear conversion on this class even if computing the tests involves extensive reuse. A circuit ORing witness cubes within each exact indicator may use the same argument by listing the cubes in any order. Distinct answers then never compete.

There is another upper bound on **support**. Call a compatible family irredundant when each member fixes at least one comparison not fixed by the other members. Let $v$ be its largest possible size. Each nonempty intersection is described by some inclusion-minimal subfamily, necessarily irredundant. Different intersections have different such descriptions once ties are fixed. Consequently for the ordinary [identity (2)](transfer.md) the support after merging satisfies

```math
T\le \sum_{j=1}^v\binom mj\le(m+1)^v . \qquad (12)
```

Pad the increasing list of indices by zeros for the last inequality. For tagged support one may multiply by the number of labels. No analogous bound on mass follows from this merging argument. The parameter $v$ here is precisely the largest number of tests which realize **all** truth patterns as the orientation varies. In the forward direction start from a common assignment and flip one private comparison for each test that should become false. Conversely the all-true pattern gives compatibility. Falsifying just one member requires changing a literal that no other member fixes.

In particular let $`L=\log_2 n`$, take $`m\le n^a`$ with fixed $`a\gt 0`$ and retain all orientations. Equations (3), (11) and (12) imply that every such covering family has

```math
\delta\ge (1/4-o(1)) L^2,\qquad
v\ge (1/(4a)-o(1)) L . \qquad (13)
```

These statements use the support argument even when the selector need only return *some* valid answer. If the priority list must realize the [first selector](selector.md), (9) gives $`\delta\ge n-O(\log n)`$ and $`v\ge (1/a-o(1))n/L`$. In particular controlling the lengths of individual tests would leave a separate overlap problem.

## An exact count on the first selector

Use all bare stars first. Then list the cubes $`C_{jhk}`$ in [equation (1)](selector.md#gate-output-and-copy-costs) by **decreasing** $h$. There is no tie at a common $h$. The cube is equivalent to $j$ winning the prefix through $`h-1`$, vertex $h$ beating $j$, and $k$ the first to beat $h$. Thus it records the loss of the prefix winner with no replacement. In particular the prefix through $h$ has no winner.

To verify the priority rule, once there is no prefix winner, a new winner can arise only when a new vertex $t$ beats all predecessors, namely $`P_t=1`$. On inputs with no final winner take the last change from a prefix with a winner to one without. It occurs at some $`h\ge3`$. Exactly the indicated cube holds, and every $`P_t`$ beyond it is false. This gives (1). Equivalently any later successful $`P_t`$ after a hit requires either a later hit or a final star. Thus priority produces the original answers without testing suffixes. The list has $`n+2\binom n3`$ entries. Its gates, including all priority flags, can be assembled in $`O(n^3)`$ size from prefix tables and shared prefix ORs of tests.

Associate to a triangle test the interval $`[j,h]`$ and to a star its vertex. Two triangle tests ending at $`h\lt H`$ are compatible exactly when the second interval starts after $h$. Otherwise the later required prefix winner would already win the prefix through $h$. If it starts after $h$, all comparisons of the second cube touch its two endpoints, both beyond $h$, so the tests have disjoint comparison sets. A star can coexist with a triangle test exactly when its center exceeds the triangle endpoint $h$. Distinct stars conflict. Hence every compatible family consists of disjoint comparison sets. Moreover distinct such families give **distinct products**. An extra cube forced by a consistent product would be compatible with each factor and use no comparison in it, which is impossible. This excludes even collisions after removing the answer labels.

The maximum number of simultaneous tests is exactly $`\lfloor n/2\rfloor`$. There are at most $`\lfloor(n-1)/2\rfloor`$ triangle intervals since their endpoints $h$ are in $`3,\ldots,n`$ with no consecutive pair. With a star, the intervals end before $n$. For attainment use $`h=3,5,\ldots`$ through $n$, each with $`j=h-1`$ and $`k=1`$, and add the star at $n$ for even $n$.

Let $`f_s`$ count compatible triangle subfamilies on $s$ labels including the empty choice, with $`f_0=f_1=f_2=1`$. Choose the last interval if it ends at $s$. For each $`j\lt s`$ there are $`s-2`$ choices for $k$ and the earlier intervals lie before $j$. Thus

```math
f_s=f_{s-1}+(s-2)\sum_{i=0}^{s-2}f_i,\qquad
T_{\mathrm{priority}}=M_{\mathrm{priority}}=f_n-1+\sum_{i=0}^{n-1}f_i . \qquad (14)
```

The last sum chooses an optional star. Both logarithms are $`\tfrac12 n\log_2 n+O(n)`$. In the construction at odd endpoints vary $k$ independently, yielding at least $`\lfloor(n-1)/2\rfloor!`$ products. For an upper bound choose the set of interval endpoints in at most $`2^n`$ ways. Their order forces the pairing. Allow $n$ choices of $k$ per interval and $`n+1`$ choices for the star or its absence.

This is the cost of **expanding this rule**, even after merging. Reorganizing the very same flags into (1) reduces the exponent to $`n+O(1)`$ as in (9). Allowing the contributions to move between labels admits the further reduction to order $`(\log n)^2`$ in the exponent. These are three different operations on the same data. [Finite replay](priority.py) tests priority, disjoint comparisons of compatible cubes, the count (14), and the signed sums against the independently built gate values.
