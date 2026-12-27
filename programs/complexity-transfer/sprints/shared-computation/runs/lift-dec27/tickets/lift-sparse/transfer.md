# One small set of rows for every Boolean CNF

**Finite transfer.** Let $`n\ge1`$, $`m\ge2`$, $`s\ge1`$ be integers. Put $`X=[m]^n`$ and $`Y=\{0,1\}^{n\times m}`$. Write $`D_A(F)`$ for the minimum number of physical vertices, including sinks, of a rectangle DAG on $`A\times Y`$ for the clause search of an unsatisfiable Boolean CNF $F$ on $n$ variables. A pair $`(x,y)`$ allows **every** input clause occurrence false on $`z_i=y_{i,x_i}`$. The root is the full domain. Each internal rectangle is covered by two children. The children may overlap, extend beyond their parent and have arbitrary fan-out toward parents. A sink has one fixed answer valid on its entire rectangle. Define

```math
B=s(nm+5+2\lceil\log_2 s\rceil),\qquad N=B+1,\qquad q=1+\lceil n\log_2 m\rceil .
```

There exists a nonempty $`A\subseteq X`$ of cardinality at most $N$ such that **simultaneously for every such formula**, of any arity and any length,

```math
D_A(F)\le s\quad\Longrightarrow\quad D_X(F)+1\le q(D_A(F)+1). \qquad (1)
```

The same holds for every superset of this $A$ inside $X$. Thus any full-product lower bound $H$ transfers as $`D_A(F)\ge\min\{s+1,(H+1)/q-1\}`$. The sample need not depend on a width threshold, on an answer alphabet size, or on the proof of $H$.

## Extend rows with all column sides frozen

Fix any correct DAG on the sample, writing $`R_v\times T_v`$ for its rectangles. Keep the whole graph, the labels and **all** $`T_v\subseteq Y`$ fixed. Compute the largest possible row sets $`E_v\subseteq X`$ from children to parents.

* For a sink labelled $C$, include $x$ if $C$ is false on every $`(x,y)`$ with $`y\in T_v`$. This is a box $`\prod_i L_i`$. Address $a$ belongs to $`L_i`$ if every literal on variable $i$ in $C$ is false at $`y_{i,a}`$ for every $`y\in T_v`$. All quantifiers here are universal. Repeated literals, both signs, empty clauses, unused coordinates and empty column sides obey the same rule.
* For an internal vertex with children $j,k$, include $x$ exactly when

```math
T_v\subseteq \bigcup_{u\in\{j,k\}:\ x\in E_u} T_u . \qquad (2)
```

The test (2) is one truth table on two membership bits. It handles even a column covered by either child, and tests all columns of the parent. Its description takes four bits regardless of the sizes of the column sets.

By induction $`R_v\subseteq E_v`$, since the original covers supply a child at every required pair. The same induction applies to any feasible replacement of the row sets with these fixed data. Conversely the enlarged rectangles satisfy all covers and sink conditions by construction. For root $o$ put $`E=E_o`$. Intersect every enlarged row set with $E$ to get a correct DAG on $`E\times Y`$ at no extra cost. This works simultaneously at all parents of a shared node. No splitting by incoming history is used.

## Sample before seeing the search problem

There are at most $`2^B`$ possible predicates $`x\in E`$ from all DAGs of at most $s$ vertices. Discard disconnected vertices. Order children first with root last, inserting unused boxes at the beginning to fill $s$ slots. A record is either a box of $nm$ bits, or two earlier indices and a four-bit table. Allowing even arbitrary truth tables and all index pairs gives at most

```math
(2^{nm}+16s^2)^s\le 2^B
```

codes. This counts only root predicates. It allows arbitrary column subsets without writing down their contents, and never encodes a formula or a clause name.

Draw $N$ independent uniform rows of $X$. Each coded set of density at most one half contains the whole sample with probability at most $`2^{-N}`$. The union bound gives failure probability at most $`1/2`$. Fix a successful list and remove repeats. Its support $A$ has the required hitting property. Any correct DAG of size at most $s$ on $A$ forces $`A\subseteq E`$, hence $`|E|\gt |X|/2`$. The same argument applies if additional rows were required initially.

## Recover the full domain at a fixed price

Identify $`[m]`$ with the cyclic group of order $m$. For $q$ independent uniform elements of $X$ the expected number of rows missed by their translates of $E$ is less than $`m^n2^{-q}\lt1`$. Fix a cover. For a translate $`E+h`$, pull the enlarged DAG back under the separate maps

```math
x\longmapsto x-h,\qquad y\longmapsto y',\qquad y'_{i,a}=y_{i,a+h_i}.
```

Indeed $`y'_{i,x_i-h_i}=y_{i,x_i}`$, and the column permutation respects the full table domain. Thus the very same sink labels work. Join the $q$ roots by a binary tree with each new row side the union below it and column side $Y$. This costs $`qD_A(F)+q-1`$ vertices, proving (1). Without closure of the Bob domain under the shifts this last step needs a separate argument.

## Accounting and scope

Alice can receive a public row index using $`\lceil\log_2|A|\rceil`$ bits, or the row itself in $`n\lceil\log_2m\rceil`$ bits. A public list costs at most $`|A|n\lceil\log_2m\rceil`$ bits. Bob retains all $nm$ bits. For a formula with $p$ occurrences a fixed answer uses $`\lceil\log_2p\rceil`$ bits. As in the full model, the formula and domain are public, local sets are unrestricted, and only physical vertices are charged. Choosing the domain is nonuniform. No sampling guarantee on the distinct images of any circuit game is needed.

The [GAME comparison at c6c8286](https://github.com/amcnamara/research-complexity/blob/c6c8286124d4a2d7b510ab2066f72ffdb48c31eb/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-game/separator.md) already gives a gate per internal node and arbitrary address lists at a sink via monotone separation. Equation (2) is a direct maximal extension for fixed column sides. The step used here is to count the possible extensions across **all** formulas, hit their large complements once, and cover the full domain by translates. This finite argument needs neither a published lifting bound nor a claim of priority. It concerns binary rectangle DAGs. A general triangle need not have a common column side for all rows.
