# Both roundings of every fixed positive rational power

Let $k$ be the bit length of the positive size $n$, with $k$ starts of each sign required. Fix **any** integers $`u,v\ge1`$. For either degree cap

```math
 D=\lfloor k^{u/v}\rfloor\qquad\text{or}\qquad D=\lceil k^{u/v}\rceil ,
```

existence through a unary horizon is uniformly inspectable exactly under [the clock assertion](upper.md#a-precise-sufficient-time-bound) $H$. The inspector has one polynomial per fixed description. This extends [the integer root comparison](roots.md) without any assumption that inspectors transfer by monotonicity. The problem has a negative answer at horizon zero.

The upper direction again uses [the binary certificate](upper.md). The cap has an effective onset above any constant and is computable in polynomial time in $k$ by integer powers and comparisons. When the fixed seed fails, the live size is polynomial in $k$, including when $`u\gt v`$. Hence $H$ suffices.

Here is the converse. The main issue is the ceiling. Its strict upper bound on the number of possible words may still allow duplicate words. First use the strict bound to force every candidate to vote. Then use those voters to verify a counter. This gives **exact equality** for a second population, the one bearing the computation.

## Expressing operations on sets

Use [the five arms and reading test](layout.md#five-arms-and-the-only-possible-voters). Remove the gate, its special neighbors, the old selector definition and all permissions for external edges at arms zero and one. Retain arm two and its $s$ attachment positions, taking $p$ sufficiently large as specified below. All data are in disjoint roles at depth $`p+1`$. Exactly as in the original argument, any successful reading forces the same center, frame and roles for every successful reading. The role $I$ of candidates must have at least two elements. In the ceiling case add one more role $B$ required to be a singleton. Otherwise $B$ is empty. Only starts in $`I\cup B`$ can vote true.

We use a fixed list of directed relations between sets of data, **only by images and inverse images of unary sets**. To represent a relation give it a separate sequence of fresh internal roles, all distinct, and use paths from its source set through those roles in order to its target set. Take neighbor images and intersect with the prescribed roles. For inverse images reverse the path. These are two-variable operations even when the two endpoint sets coincide. No path predicate with two free variables is needed. On any graph the operations give the two images of the very same relation, possibly with many paths for a given pair. Auxiliary subsets, including tile classes, can be marked by adjacency to separate roles. In a realization give each marked point its own marker in the appropriate role. All guards are ordinary closed conditions, or unary conditions on the given start singleton $F$, using [the permitted operations](layout.md#permitted-operations).

### Restricting the number of slots

The center has degree five, so put $`m=D-3\ge2`$ in the analysis. For $`R=D`$ or $`D-1`$ and a fixed positive integer $d$, a slot set $W$ can be required to have **at most** $`R^d`$ points. Use the expansion of $`(m+c)^d`$ with $`c=3`$ or $2$ respectively. For each unit of the coefficient at $`m^j`$, use $`j+1`$ fresh level roles. Require the first to have at most one point. Require every later point to have an earlier neighbor one level back. Each nonfinal point must have a neighbor in an auxiliary role for this list, and each nonfinal root another neighbor in a second auxiliary role.

As in [the count for integer roots](roots.md#lower-direction), each nonfinal point has its coding edge, an auxiliary neighbor and a previous-level or second auxiliary neighbor, all disjoint from the next level. Therefore it can supply at most $m$ children, even with shared descendants. Take as $W$ the union of final levels. A list of depth zero contributes at most one point. Every voter must enforce these guards. In a realization one can take **any** number of slots up to the bound, by deleting arbitrary final points from complete trees of branching $m$ before attaching other data. No lower bound on child counts was imposed. Different slot sets have separate lists.

### Why even one failed candidate costs an extra letter

Use an alphabet $A$ and a slot set $W$ for words of some fixed positive length $h$. Write $`D_i(S)`$ for the image of $`S\subseteq A`$ in $W$ along the letter relation at coordinate $i$. The degree $D$ and these images play different roles. A unary subset $`Z\subseteq W`$ marks diagonal slots. For every coordinate $j$ provide a directed edit relation $`E_j`$ from $W$ to $W$. These are the checks.

* At every voter require $`D_i(A)=W`$ for all $i$. Require that every member of $A$ has some image in $Z$ at coordinate one, using the inverse image of $Z$.
* At every voting $F$ in $A$ require $`D_i(F)`$ disjoint from $`D_i(A\setminus F)`$ for all $i$. Require $`Z\cap D_i(F)=Z\cap D_1(F)`$ for all $i$.
* At every such $F$, every slot must have an $`E_j`$ successor in $`D_j(F)`$, for each $j$. For every $`i\ne j`$, require both $`D_i(F)`$ and its complement in $W$ closed under $`E_j`$.

A voting letter means a start in $A$ satisfying the **entire** sentence. Let $b$ count them. For any slot and coordinate, if a voting letter is read it is the only possible letter. Otherwise all readings are failed letters. Collapse all such readings to one symbol $`*`$ for this argument only. Each slot now gives a unique abstract word. If any letter failed, its required diagonal representative reads $`*`$ at coordinate one. The equalities on $Z$ for every voting letter force $`*`$ everywhere on that representative.

Starting with that representative, one can write **any** abstract word. Leave the desired stars in place and use one edit for each remaining position. The closure tests preserve every other coordinate, including stars since all voting letters remain absent there. When no letter failed, start with any diagonal slot instead. Therefore with $`f=1`$ if some letter failed and $`f=0`$ otherwise,

```math
 (b+f)^h\le |W|.
```

The proof uses no veto by a failed letter. It still works if many failed letters share the same diagonal slot. When all letters vote, the complete word set with ordinary digit relations, constant words marked and every single-position substitution allowed realizes the checks. Edits can leave a letter unchanged.

## Rounding and the table size

Fix a machine $P$ and positive power $a$ from $H$. Whenever a computation table is used, take word length $`h=2au`$, split equally between the tape and time axes. Require all general layout, slot, marking and computation conditions at every voter. Conditions referring to a particular letter are required at voters of the indicated alphabet. This conjunction, restricted to $F$ in the candidate roles, defines the sentence. In particular no separate success predicate is used by any formula.

**Floor.** Use $`A=I`$. Give the table a slot bound of $`D^{2av}`$. There is no extra voter. If the graph qualifies,

```math
 k^h\le b^h\le(b+f)^h\le|W|\le D^{2av}\le k^h .
```

Thus $`b=k`$, all letters vote and each word occurs once. Equality of the two powers holds, for instance, at $`k=t^v`$, $`D=t^u`$.

**Ceiling.** First use a separate word set $`W'`$ of length $u$ over $I$ with bound $`(D-1)^v`$. Its letter checks are required at voters in $I$, with its general guards required even at the possible extra voter. Write $b$ for the number of votes in $I$. Now

```math
 k-1\le b,\qquad (b+f)^u\le|W'|\le(D-1)^v\lt k^u.
```

Consequently $`b=k-1`$, $B$ votes and $`f=0`$. In particular $`|I|=k-1`$. The unused space in $`W'`$ need not vanish. Use a new alphabet and a bound on the separate computation slots as follows.

| Case | Alphabet $A$ | Size | $R$ for the slot bound $`R^{2av}`$ |
| --- | --- | --- | --- |
| $`u\le v`$ | $I$ | $`k-1`$ | $`D-1`$ |
| $`u\gt v`$ | $`I\cup B`$ | $k$ | $D$ |

All letters of $A$ now vote. Require $`|A|=t^v`$ for some $`t\ge2`$ by the counter below. In the first case $`(t^v+1)^{u/v}`$ lies in $`(t^u,t^u+1]`$ since the function $`x^{u/v}`$ has derivative at most one on $`[1,\infty)`$. In the second case $`k=t^v`$. Thus **in both cases** $`R=t^u`$, so the number of required words $`|A|^{2au}`$ equals the slot bound. Each word occurs exactly once.

Conversely take $`k=t^v+1`$ in the first ceiling case and $`k=t^v`$ in the second. In the first case $`|I|^u=(D-1)^v`$. In the second $`(t^v-1)^u\le(t^u-1)^v`$ since

```math
 (1-t^{-v})^u\le(1-t^{-u})^v .
```

Thus $`W'`$ can always be realized with one slot per actual word over $I$, by pruning if needed. The table itself always fills all of its slots.

## Order, counter and computation

On $A$ use a directed relation with forward image $O$ and reverse image $`O^{-1}`$. At every voting $F$ in $A$ require that $`F,O(F),O^{-1}(F)`$ partition $A$ and that $`O(O(F))\subseteq O(F)`$. Once all letters vote, this is precisely a strict linear order. For any nonempty subset $`J\subseteq A`$ restrict images by intersection with $J$ at every step. On that order the least and greatest points have no predecessors and no successors, respectively. For any singleton $`S\subseteq J`$, the immediate successor, when present, is

```math
 O_J(S)\setminus O_J(O_J(S)).
```

Wrap to the least point if there is no successor. Require the indicated extrema and cyclic successors to be singletons wherever used. This works for $`J=A`$ as well.

For the ceiling case use a marked subset $`J\subseteq A`$ of at least two letters. Provide $v$ projection relations from $A$ to $J$. At every voting letter $F$ of $A$ require its images to be singletons. Impose the following counter checks on those digits.

1. At the first letter of $A$ all digits must be the first of $J$.
2. The letter is the last of $A$ if and only if all its digits are the last of $J$.
3. At a nonlast letter apply the projections also to its immediate successor in $A$. Require equality with the current digits, except that each position with all less significant digits maximal must take its cyclic successor in $J$.

These tests compare unary sets and use no quantification over digit positions. Reading in order from the least letter, the number starts at zero and increases by exactly one, with the first occurrence of the maximum precisely at the last letter. Therefore $`|A|=|J|^v`$. Conversely for $`|A|=t^v`$, choose any $t$ ordered letters as $J$ and use the ordinary base $t$ expansion of the rank.

On the computation slots $W$ require a partition by marked tile classes. Use the [boundary, step and tile tests](grid.md#successors-and-tiles) with the ordered letters of $A$ and these new digit images. For each axis use its own directed relation on $W$. At each voter in $A$ check every step on source digits equal to its letter, with the stated cyclic carry. Thus the unique word for each address implies the exact table and one consistent computation. The side length is $`|A|^{au}`$. As in the grid proof, accepting loops permit padding and no computation of at most $`|A|^{au}-1`$ moves can require more tape positions. In particular every qualifying graph implies genuine finite acceptance, without any lower size assumption.

## Paying for every relation and every role

All exponents, lists and auxiliary roles are chosen before the horizon. We spell out the size argument since a direct incidence from each letter to all its words would violate the degree cap. Consider the intended witnesses for integer $`t\ge2`$ with $`k=t^v`$ or $`t^v+1`$ as above, and $`D=t^u`$ or $`t^u+1`$. Then $`m=D-3`$ tends to infinity and $`t\le m+3\le3m`$ once $`m\ge2`$.

* Before the relation paths, the number of data points and markers, including every internal point and auxiliary of the slot lists, is bounded by an explicit polynomial in $m$ with nonnegative coefficients. For each list of depth $j$ one can count $`3\sum_{i=0}^j m^i`$ points, then add at most one marker per unary tag per data point. Use $`1+(m+3)^v`$ for the total number of candidates.
* Choose a fixed $`e\ge1`$ so that this bound is at most $`m^e`$ for $`m\ge2`$, by adding the rounded-up binary logarithm of the coefficient sum to its degree. For each relation and each source with incident pairs, join the source to the root of a private tree of branching at most $m$ and depth $e$. Put one leaf for each outgoing pair at that depth, by pruning a complete tree. Similarly provide a private incoming tree per target. Link corresponding leaves by one edge per pair. For loops use distinct copies for the two sides. Give each internal path position, including the two leaf levels, its own role for this relation. The sequence from source to target passes down one tree, across the matched edge and up the other tree. The ordered roles implement exactly the intended relation. No pair sharing a tree can lead to another endpoint in the wrong direction.
* If there are $r$ relations, at most $`2r(e+1)m^{2e}`$ additional points suffice by counting paths per pair. An endpoint spends at most two edges per relation. Only candidates and slots are endpoints or marked, so their total degree is bounded by a fixed constant including their coding edges and any slot parent. All tree interiors for relations have degree at most $`m+2`$ including coding. Matched leaves have degree three. Nonfinal points of slot lists use at most $`m+3`$ with their coding and auxiliary neighbors. Choose the onset to make all constant bounds at most $`m+3`$.
* After the internal relation roles are fixed, let $s$ be the final number of roles. Bound the data count by $`m^{e'}`$ for a fixed effective $`e'`$ as above. Use $`p=s+e'+3`$. The coding trees from arm two have depth at least $`e'+4`$, so branching $m$ suffices. They use at most $p$ points per coded point including the point itself. The attachment steps use at most $`m+2`$ edges. Every data edge joins two points of intended depth $`p+1`$. The depth and role checks therefore recover precisely the intended sets. The center and ordinary arms meet the cap. Every intended candidate votes and nothing else votes true.

Consequently $`1+5(p+4)+pm^{e'}`$ bounds the live size. Substitute $`m\le t^u`$ for an upper bound polynomial in $t$. An effective onset ensures this fits in $`2^{t-1}\le2^{k-1}`$ by the [polynomial ratio argument](grid.md#ambient-size-and-cost). Add isolates up to the latter size, which also supplies the false votes for $`k\ge4`$. The fixed sentence is expanded in full, with its construction and writing charged to a computable cost depending only on the description. No arithmetic predicates are supplied to it.

## Time bound

For the $H$ query on positive argument $z$, choose the least $t$ with $`t^v\ge z`$. Below the onset use finite search. Otherwise choose $k$ as above and query the inspector through $`2^{k-1}`$. Since $`t\le z^{1/v}+1`$, $`k=O_v(z+1)`$. Both writing the unary query and running the inspector cost at most $`2^{O_{P,a,u,v}(z+1)}`$. Acceptance by $`z^a-1`$ ensures an accepting history fits, since the side at that $k$ is $`(t^v)^{au}\ge z^a`$. A negative reply rejects. A positive reply implies finite acceptance, so check the exact deadline by increasing-depth enumeration through $`z^a-1`$, stopping on acceptance. The total search then never exceeds a constant depending on the fixed machine, apart from polynomial input processing. This is the same one-sided filtering used in [the root comparison](roots.md#paying-for-the-larger-unary-query). No exponent depending on the input is used.

## Checks and limits

[Slots.lean](Slots.lean) proves that single-coordinate edits with preservation reach any prescribed word given a starting slot agreeing at the missing-letter positions. It also checks the floor and strict ceiling voting inequalities given the counting bounds. The derivations of those hypotheses, the finite cardinality argument, the counter, the graph construction and the running time proof are by hand.

[rational.py](rational.py) checked 10,151 power and rounding cases including 2,267 with spare preliminary space, 20,218 projection sequences and 8,192 forward and reverse images on directed relations realized by typed paths. It also checked all 512 subsets of the nine two-letter words over two successful letters and one merged symbol representing two failed letters. Only the full set passed, exceeding the eight preliminary slots at $`u=2,v=1,t=3`$ in the ceiling case. These are component checks. The extended formula is specified constructively here. The [end-to-end syntax tests](checks.md) apply to the separate direct construction for logarithmic degree.

```sh
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-logdegree
python3 -B "$p/rational.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$p/Slots.lean")
```
