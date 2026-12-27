# A disjoint union of products forced at one physical NOT

Take **any** simple cubic graph $L$ on $n$ vertices, with one charged vertex. Let $D$ be its full two-address vertex-search rectangle cost for that charge. Match it vertex by vertex to any connected simple cubic graph $B$ of the same order. Write $G$ for this graph on $v=2n$ vertices, $P=16v$ ports, with just the original charge. In the [closed two-address promise](../../../../CONTROL.md#the-promise-matters) the legal positive words $U$ are all words above some raw row, and the legal negative words $V$ are all words below some raw column.

For **each** $`2\le t\le n/2+1`$ we construct a correct one-NOT circuit. Its forced pairs $W$ form exactly $t$ nonempty products, disjoint on both sides, each solved by a single fixed forward port. The crosses between different products all contain the same hard game. In the [entry model](dispatch.md#hypotheses-and-bound), including arbitrary re-covering and all shared vertices,

```math
R_t\le t,\qquad
D+1\le(k+1)(R_k+2^{k+1}-k-2)\quad(1\le k\lt t).
\qquad (2)
```

Here $`R_k`$ minimizes the total physical vertices in a binary rectangle DAG covering $W$ with at most $k$ entries. The original separator is priced separately below. For the final size separation we will choose $L$ with $D$ large compared with $`2^t`$.

## Marker coordinates

A raw row has one bit of address per edge. Each vertex block contains only the selected tuple of four incident bits. A raw column has a two-bit table per edge. A port is present if the table values selected by its tuple have parity equal to the vertex charge. A forward port has positive bit one and negative bit zero. Odd total charge makes the two closures disjoint, since edge contributions on any raw row cancel twice in the sum of all equations.

Take a spanning tree of $B$. Together with **all** matching edges this gives a spanning tree $T$ of $G$. Select $t$ distinct non-tree edges $`e_i`$ of $B$. There are $3n/2-(n-1)=n/2+1$ available. At a fixed endpoint of each $`e_i`$ let $`p_i`$ be the input port whose tuple has a single one on $`e_i`$. Write $`d_i`$ for the adjacent port obtained by toggling the matching address. Let $`q_i`$ be the OR of the fifteen ports other than $`p_i`$ at that endpoint. These definitions work even when several chosen endpoints coincide. Use the producer and cut

```math
h=\bigwedge_{i=1}^t q_i,\qquad z=\neg h.
```

Every positive has a port at every vertex. Thus $h(x)=0$ implies that some $`p_i(x)=1`$ for $`x\in U`$.

## An increasing test that survives deletions

At each endpoint of each tree edge, group the sixteen ports into eight pairs differing only on that address. The test $J$ requires at least one member of **each** of these pairs.

**Claim.** If $`y\in V`$ and $J(y)=1$, every checked pair has exactly one member in $y$. In particular $`d_i(y)=1-p_i(y)`$.

Choose any raw column above $y$. If its table on a tree edge has equal entries, each tuple pair there has identical raw bits. The test then forces **all** raw ports at both endpoints. Conversely, if a vertex is full in the raw column, every incident table has equal entries, by toggling that one address. Fullness therefore spreads along the spanning tree. A column full everywhere would have every vertex pass on the all-zero address, contradicting odd charge. So each tree table has distinct entries. Every pair in the raw column is complementary. The test prevents deletion of its unique surviving member. This proves the claim even though $V$ permits arbitrary deletions. A check on a collection of isolated edges alone would miss the propagation argument.

Use also the increasing test $K$ that at most one of the $t$ marker ports $`p_i`$ is absent. Set $`H=h\land J\land K`$. On negatives $H=1$ implies that at most one $`d_i`$ is one. The proof uses no test for membership in the raw column image.

## The circuit and its complete set of forced pairs

Fix an increasing separator $f$ for $U,V$. Use independent gates for $f$ and keep all binary gates even when an equivalent expression could be simplified. With one shared NOT use

```math
\begin{aligned}
s_i&=h\land p_i, & A_i&=z\lor s_i,\\[0pt]
m_i&=(f\land p_i)\lor(H\land d_i), &
F&=(f\land h)\lor\bigvee_{i=1}^t(A_i\land m_i).
\end{aligned}
```

The only parents of $z$ are the $t$ gates $`A_i`$. A positive with $h=1$ passes by the first term. Otherwise $z=1$, some $`p_i=1`$, and its term passes. On a negative the first term vanishes. If any $`m_i=1`$ then $`H=d_i=1`$, which implies $h=1$ and $`p_i=0`$ by the claim. Thus $`A_i=0`$. This proves correctness including both closures.

A traversal begins at $F$ on a pair in $`U\times V`$. At a disagreeing gate it may take **any** child having value one on the positive and zero on the negative. At an input or at $z$ it stops. An exit to any disagreeing monotone subcircuit has a path to an input. The fixed binary OR tree can reach every term that is one on the positive, since all terms are zero on the negative. Define

```math
\begin{aligned}
X_i&=\{x\in U:h(x)=0,\ p_i(x)=1,\ p_j(x)=0\text{ for }j\ne i\},\\[0pt]
Y_i&=\{y\in V:H(y)=1,\ p_i(y)=0\}.
\end{aligned}
```

The $`X_i`$ are pairwise disjoint, and so are the $`Y_i`$ by $K$. We have the exact identity

```math
W=\bigcup_{i=1}^t X_i\times Y_i.
\qquad (3)
```

Indeed, if $h(x)=1$ the base term lets a traversal avoid $z$. Otherwise the active terms are exactly the nonempty set of indices with $`p_i(x)=1`$. In each, $`m_i(x)=1`$. For the visit to be forced, every active term must have $`m_i(y)=1`$, since a disagreeing $`m_i`$ allows a monotone exit. On a negative this condition is equivalent to $`y\in Y_i`$. Hence there is just one active term and $`x\in X_i`$. Conversely on the indicated product only that term is active. Its $`m_i`$ is one on both sides, forcing $`A_i`$. Its $`s_i`$ is zero on both sides, forcing $z$. This proves (3) with all ties permitted. Each product has the fixed forward port $`p_i`$. Using those products themselves as $t$ sinks proves $`R_t\le t`$.

## A full game across every two different tags

On $L$ take **all** raw addresses $a$ and **all** tables $b$, independently. Extend them to $G$ by the following separate maps.

* For row $`x_i(a)`$ use address one on $`e_i`$ and zero on all other edges outside $L$.
* For column $`y_j(b)`$ use the table $(0,1)$ on every edge in $T$ and on $`e_j`$, and $(0,0)$ on all remaining edges outside $L$.

The first word has exactly marker $`p_i`$ and has $`q_i=0`$. The second passes $J$, lacks precisely marker $`p_j`$ among the markers, and has $h=1$ because toggling the matching address makes half the tuples pass at each vertex. Thus these words lie in $`X_i`$ and $`Y_j`$ respectively. When $`i\ne j`$ every selected exterior edge value is zero, including along the matching. Consequently no forward port can lie in $B$. Each forward port on $L$ names a vertex defective on $(a,b)$ by forgetting the tuple. This decoder is independent of both tags, even if a sink is shared by several crosses. Applying [the entry reduction](dispatch.md#a-binary-graph-for-arbitrary-splitting) proves (2). In particular $`D\le R_2+1`$ for any $`t\ge3`$ by the separate three-tag test.

## Original circuit bill

Binary AND and OR and the unary NOT cost one each. Depth, fan-out, input ports and wires are free. Beyond $f$ the cost is at most $32v+25t-35$ gates.

| Part | Gates |
|---|---:|
| Producer $h$, including the local ORs | $15t-1$ |
| Tree test $J$ on $16(v-1)$ pairs | $32v-33$ |
| Test $K$ | $3t-5$ |
| Form $H$ | $2$ |
| Unary NOT and base term | $2$ |
| Six binary gates for each indexed term and final binary OR tree | $7t$ |

For $K$ compute the test first on two bits by OR. At the next index take the OR of the previous test AND the next bit with the conjunction of all previous bits. Share the successive prefix conjunctions. This costs one gate for the first pair and three per further bit. All shared gates in the table are charged once.

For an explicit $f$ use the OR of all $`2^{2v}`$ raw row conjunctions of length $v$, costing $`v2^{2v}-1`$ gates. More generally this works with **any** increasing $f$ paying its actual size. Its cost is at least $(D-1)/2$ by fixing the exterior addresses and table entries to zero and taking disagreement rectangles of its reachable gates and inputs. The directed differences then lie on $L$ and have the stated fixed decoder. A cone of $s$ binary gates has at most $2s+1$ such vertices. Since the full constructed circuit contains that subcircuit, it pays at least the same amount. Local repair cannot be charged as additional gates if existing computations are reusable. Indeed replacing $z$ separately at $`A_i`$ by $`p_i`$ works for all legal inputs. Each $`A_i`$ becomes $`p_i`$, so on positives the original base or a marked term still passes, and on negatives every active $`m_i`$ has $`p_i=0`$.

## Checks and scope

[Guard.lean](Guard.lean) proves complementarity from the tree, local table law, domination, odd obstruction and pair tests. It also proves both output conditions and (3) in terms of the possible exits from the displayed circuit. The interpretation of the OR tree, the combinatorial graph construction, the price and the edge-table instantiation remain hand arguments. The five declarations under Lean 4.19.0 report at most `propext`, `Classical.choice` and `Quot.sound`.

[circuit.py](circuit.py) builds the binary gates outside a supplied $f$. It checks the upper circuit on 1,400, 20,064 and 297,792 pairs of abstract signatures for two through four tags, respectively. It tests all 292,868 combinations of affine stars, subwords and incident edges for the pair rule. On two matched copies of the complete graph of order four it uses a tree with three chords, including repeated marker endpoints. With 296 gates outside $f$ it checks all 2,359,296 pairs of tags and first-copy private inputs. All 786,432 diagonal pairs force the NOT. The 1,572,864 crossed pairs have exactly the expected forward ports on the first half and none elsewhere.

```sh
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-entries
python3 -B -Werror "$d/circuit.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Guard.lean")
node graph/github_math.cjs "$d/circuit.md"
```

This extends the [two-parent construction](https://github.com/amcnamara/research-complexity/blob/ba3ae859766e640d9483033bbc25248fee767cb2/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-reverse/parents.md) and uses the [matched graph setting](https://github.com/amcnamara/research-complexity/blob/b5114005b21a1e415ef6af8df17354617c5e1c63/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-reverse/ports.md#two-placements-of-one-linear-space). The new issue is to preserve a full hard relation simultaneously on **all** crosses while producing only the required visits on the closed promise. Independent review and priority are open.
