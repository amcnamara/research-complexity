# A counterexample with polynomial time tests for every rectangle side

The [table argument](sandwich.md) answers the question for arbitrary languages. Its table could be expensive even for ordinary circuits. Here the language, its producer, the lists of rectangles and the tests for membership in either side are all explicit. Every test, given an ordinary description of an individual proof or context, takes polynomial time. Even the raw enabled bit $`J_K`$ has an ordinary polynomial-size circuit. The positive replacement still costs more than every polynomial. In fact it costs a stretched exponential in the entire paid size, even if we include polynomial-size **ordinary** circuits for the tests.

## Statement

For every sufficiently large prime $q$ put

```math
 k=\lfloor q^{1/3}\rfloor,\qquad r=\lfloor q^{1/1000}\rfloor,\qquad
 h=1000r,\qquad d=(2h+1)r .
```

On $`\Theta(q^2)`$ independent raw bits there is a total increasing decision $f$ with a one-NOT circuit of size $`s=O(q^2)`$ and zero cofactor $A$. A positive producer of size $`b=O(q^2)`$ computes its exact one cofactor. A single language $K$ on its proofs depends only on their supports. It has total one-hole all-one rectangle count $`R=O(q^4)`$ and satisfies $`A\lor J_K=f`$. Nevertheless

```math
 J\le J_K,\quad A\lor J=f
 \quad\Longrightarrow\quad S_0(J)\gt q^{r/20}. \qquad (1)
```

Here $`J_K`$ is existence of an enabled proof in $K$, and $`S_0`$ is minimum positive size, infinite for a nonmonotone function. The counting convention is [the same](sandwich.md#the-comparison) throughout. In particular the lower bound allows every positive DAG, with arbitrary sharing. The decision has $`S_0(f)=O(q^2)`$. No claim is made about optimizing over languages.

## The raw bits and the source

Partition the points of $`\mathbb F_q`$ into $`k^2`$ vertices in $k$ classes of size $k$, and $`N=q-k^2`$ marker positions. Use consecutive residues in this order. Give each unordered pair of vertices in different classes a data bit. Give each marker position $i$ the $q$ independent bits $`a_{i,v}`$ indexed by field elements $v$. Include selector bits $`u_0,u_1`$.

* $P$ requires some edge in every pair of classes.
* $B$ says that in at least one class two different vertices touch present edges.
* $M$ requires at least $d$ occupied marker positions. A position is occupied if any of its bits is one.

Use again

```math
\begin{aligned}
 D&=PM(u_0\lor u_1),& C&=B\lor u_0u_1,& G&=B\lor u_0,\\[0pt]
 H(v)&=D(C\lor v),& A&=DC,& f&=H(\neg G)=D(B\lor u_1).
\end{aligned}
```

The last equality holds for all inputs by checking the selectors when $`B=0`$. Both constant substitutions fail on inputs with $`P=M=1,B=0`$, using the two different singleton selectors. All sizes follow by ORs over edges, testing two touched vertices per class by a prefix scan, and counting occupied slots up to $d$ using the recurrence for at least $j$ among the first $i$ positions. This recurrence uses the OR of the previous result for $j$ and the product of occupancy with the previous result for $`j-1`$, with the usual constant boundary values. Here $`Nd=O(q^2)`$.

The data with $`P=1,B=0`$ consist exactly of one complete transversal clique. Take any such clique, any $d$ distinct positions bearing one marker value each, and selectors $`(0,1)`$. The resulting positive is missed by $A$. A valid positive $J$ must accept **every** such input. In particular it succeeds on every superset of any of them, even on the $A$ region.

## The excluded tests

For every polynomial $p$ over the field of degree strictly less than $d$, define the following support $`Y_p`$ on the data and marker bits.

* Include $`a_{i,p(i)}`$ at every marker position $i$, with no other value there.
* Color vertex $v$ by reducing the integer representative of $`p(v)`$ modulo $`k-1`$. Include a data edge exactly when its endpoints have different colors.

There is no transversal clique in $`Y_p`$ because it has only $`k-1`$ colors. Use **all** these tests, with no choices of advice.

Use a positive producer with one final AND reading the same $D$ twice. Unfold each occurrence independently. A proof chooses one branch at each OR, both children at each AND, and ends with raw labels or one. Accept exactly when its support contains $`u_1`$ and its data and marker support $S$ satisfies

```math
 \forall p,\quad S\nsubseteq Y_p. \qquad (2)
```

Every accepted proof is sound since it enables $D$ and uses $`u_1`$. At a miss, $`P=1,B=0,M=1`$ and the selector is $`(0,1)`$. An enabled proof exists. Every such proof uses $`u_1`$ and contains the complete transversal clique since its own data enable $P$ with $B$ still false. Thus every such proof passes (2). On the other hand, on $`Y_p`$ with selector $`(0,1)`$, no enabled proof can pass (2). It follows that $`A\lor J_K=f`$ and a valid $J$ must reject **every** excluded test. The [separation lemma](separation.md) proves (1) from exactly these two obligations after fixing the selector at no cost.

## All one-hole matrices, including both uses of the shared wire

At any node inside $D$, the exterior of a one-hole proof contains the other complete proof of $D$. The exterior therefore contains labels from at least $d$ distinct marker positions. At most one polynomial can have a support containing the exterior data and markers. Indeed choose any $d$ of those positions and one value there. Two polynomials fitting them have a difference of degree less than $d$ with at least $d$ roots, hence are equal.

Compute the candidate by interpolation and test the whole exterior against it. If it fails, every filling satisfies (2). Otherwise the candidate $p$ is unique and (2) requires an inside label outside $`Y_p`$. Take the rectangle of all rows against columns with no fitting polynomial. For each data or marker label take the rectangle of rows containing it against columns having a fit whose support omits it. Intersect this cover with the two rectangles testing $`u_1`$ inside or outside. [Cover.lean](Cover.lean) proves this factorization from uniqueness of a missed test. No agreement of choices across occurrences is required. This is one cover for the entire physical matrix. The root has one column and can use one rectangle with row test $K$. Each leaf has at most one row. There are $`O(q^2)`$ physical nodes and $`O(q^2)`$ rectangles per node.

Both sides of every rectangle are decidable in polynomial time from the individual proofs and contexts. Every such description has polynomial size. Use trees for $P$ and the occupancy ORs. Each invocation of the counting recurrence in a proof descends into only one predecessor and at most one occupancy test per level. The same path bound applies with a hole, including a hole where a subproof cannot be completed. Interpolation, testing membership in the resulting graph and checking all labels cost polynomial time with elementary field arithmetic. The root uses the same procedure on a complete proof. Thus even the **aggregate** ordinary circuit cost of these separate tests can be included at polynomial expense.

The column tests can even be taken increasing in their support. For each label $e$ add all the columns having no fit to its rectangle. The column condition is now that appending $e$ to the exterior leaves no fit. For an increasing extension to arbitrary label sets, require at least $d$ occupied exterior positions as well. This agrees on actual contexts and permits the same interpolation test. Root acceptance also extends to an increasing support test by imposing the same occupancy threshold. This says nothing about the **positive circuit cost** of those tests.

## Even the exact enabled answer has a short ordinary computation

Let $x$ denote all present data and marker labels on a raw input. On the entire cube,

```math
 J_K=D u_1 [\forall p,\ x\nsubseteq Y_p]. \qquad (3)
```

Necessity follows since every enabled support lies in $x$ after ignoring the selector. For sufficiency, take a first proof of $D$ using $`u_1`$. If its projected support has no fit, repeat it. Otherwise it has a unique fit $p$ by the $d$ occupied marker positions. Choose any label in $`x\setminus Y_p`$. Every present edge can be used by a proof of $P$ in its own class pair. Every present marker label can be used in a choice of $d$ occupied positions, since the counting recurrence allows every such choice. Thus a second enabled proof of $D$ can include the chosen label. The union has no fit. [The second proof lemma](Cover.lean) checks this implication from uniqueness and label availability.

Equation (3) gives a polynomial-time ordinary test on raw inputs. Reject if $`D u_1=0`$. Otherwise interpolate on any $d$ occupied positions and check against all labels of $x$. Consequently the obstruction survives even if the size of this ordinary evaluator is added to the price. It gives a monotone function with a short ordinary circuit, and every **positive** circuit between the specified lower and upper requirements is large. Changing the language on the same producer to accept every proof using $`u_1`$ makes the enabled answer $`D u_1`$ cheap. This change keeps soundness and coverage but removes the required zeros.
