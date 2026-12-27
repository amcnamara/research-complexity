# A graph for every word population

Let $`0\lt a\lt d`$ be fixed integers. A traversal on a nonempty simple graph is an arbitrary permutation of its vertices. An ordinary two-variable sentence with equality, adjacency $E$ and one unary predicate $F$ for the first point gives $b$ true starts. A graph passes if both $b$ and $`n-b`$ are at least $`\lceil n^{a/d}\rceil`$.

**Transfer.** Let $`\varphi`$ be any two-variable sentence on two genuine linear orders, their immediate directed successors and finitely many unary predicates. Let $`A_\varphi(x)`$ count the second orders and unary assignments on $`[x]`$ satisfying it with order one natural. There is an effective first-point sentence $`\theta`$ and a fixed integer $`M\ge2`$ such that the number of passing labelled graphs at each $`n\ge1`$ is

```math
 Q_\theta(n)=
 \begin{cases}
 n!\,A_\varphi(x)&n=(M+x)^d,\quad x\ge1,\\[0pt]
 0&\text{otherwise}.
 \end{cases}
```

Here $M$ is chosen from the description alone. The two orders may coincide. No graph vocabulary besides $E$ and the varying $F$ is used. The numerical comparison is external to $`\theta`$.

## Roles and structural positions

Use the [word rules](words.md) with fixed letters $`0,\ldots,M-1`$ and a placeholder $`\ast`$. A pattern is a word of length $d$ in these symbols, ranked by the number of placeholders. Every positive-rank pattern $P$ denotes a data role $`T_P`$ of unspecified population. Each of the $`M^d`$ rank-zero words denotes a single structural position.

For each coordinate $`i=1,\ldots,d`$ write $`L_i`$ for the pattern with one placeholder at $i$ and zeroes elsewhere. The role $`T_{L_1}`$ is the root role, required nonempty. Each root is intended to have one private partner in **every** other rank-one role. There are $`dM^{d-1}`$ rank-one positions per complete group including the root. Choose three different rank-one patterns $`A,B,C`$ outside the $`L_i`$ as the row role and its two column roles, in a fixed order.

For rank at least two write $`j(P)`$ for the rightmost placeholder position and $`P^-`$ for $P$ with that placeholder replaced by $0$. The only allowed edges between data roles at the layout stage are the following unordered pairs.

* The root role against each of the other rank-one roles.
* $`T_A`$ against $`T_B`$ and $`T_C`$.
* $`T_P`$ for each rank at least two against $`T_{L_i}`$ for every placeholder $i$ of $P$, and against $`T_{P^-}`$.

If $`P^-=L_i`$ this means a single block. For example, at $`d=2`$ the word with two placeholders has just two endpoint roles. For larger $d$, a parent of rank one can be a noncanonical partner role, even a column role. All tests below respect the roles at both ends. In particular an edge to a tuple never counts as a column incidence or as a private partner edge.

### Exact space for the parser

Use [the binary role markers](https://github.com/amcnamara/research-complexity/blob/250059d3371f9b1e327aae5c62c19cde4bdd7d14/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-quarter/layout.md#structural-recovery-in-two-names) with the following parameters. The number of data roles is $`R=(M+1)^d-M^d`$. Put $`j=\lceil\log_2(R+1)\rceil`$ and $`g=j+r`$, where $r$ is the number of input and truth bits needed on a row below. Take one center with disjoint arms meeting at the center, of lengths

```math
 3,\ldots,g+2,\quad f,\quad L,\quad L+1,\qquad
 L=(M^d-g(g+5)/2-f-2)/2 .
```

Take the unique $`f\in\{g+3,g+4\}`$ giving integral $L$. Search increasing $`M\ge2`$ until $`L\gt g+4`$ and $`dM^{d-1}\ge d+3`$. This terminates since $`g=O_{d,r}(\log M)`$ for fixed $`d,r`$. Center and arm positions total exactly $`M^d`$. Assign the rank-zero words in lexicographic order to center first, then paths by increasing length and positions by depth.

Number positive-rank patterns lexicographically from one with $`\ast`$ last. Every data point must meet the first steps of the first $j$ arms exactly in the nonzero binary code of its role. The next $r$ first steps permit arbitrary bit edges only from $`T_A`$. No other data attachments, extra structural edges or unlisted data edges are allowed.

From the actual $F$, enforce the bounded-distance parser of the linked construction. Require all points within $`2L+1`$ and a singleton last nonempty layer. From its member use layer $`L+1`$ as center if singleton, otherwise require and use a singleton layer $L$. From this center require at each listed arm length a unique point there with no neighbor in the next layer. Follow unique inward neighbors to depth one. Require disjoint positions, all other vertices at depth two with the indicated codes, and all layout conditions. A ball is a fixed iteration of adjoining points with a neighbor in the last ball. Layers are differences. Testing that a unary predicate has one member requires existence and ruling out two distinct members. Each operation uses two names.

A passing parse thus exhibits the prescribed layout. On that layout all data have depth two, regardless of their incidences. The two longest arms are free of attachments. Outside these arms the longer tip is uniquely farthest. From positive depth $i$ on the longer arm the shorter tip wins since $`i+L\gt L+1-i`$. From the shorter arm the longer tip wins. The longer tip sees the center alone at distance $`L+1`$. From the other tip, the center is alone at distance $L$ with multiple points at distance $`L+1`$. Endpoints at depths at least three and their paths are recovered uniquely. Hence every start reads the same layout. If no parse succeeds the sentence is always false.

## Certification of a group

The following test takes a **unary singleton** $H$ designating a root, supplied by a start as explained below. It does not change $F$ in the parser. For a unary predicate $D$ use the abbreviation

```math
 N_D(v)=\exists w\,(D(w)\land E(w,v)).
```

At the root require a singleton neighbor set $`H_P=T_P\land N_H`$ in each other rank-one role. Require every such partner to have only this root as neighbor in $`T_{L_1}`$. Write $`H_{L_1}=H`$. These conditions make the group private, so different private roots have disjoint positions.

### Order and truth checks

Use the [matched column tests](https://github.com/amcnamara/research-complexity/blob/250059d3371f9b1e327aae5c62c19cde4bdd7d14/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-quarter/layout.md#orders-and-source-checks) at $`H_A`$ with its own columns $`H_B,H_C`$. Compare every row to this row by strict inclusion of neighborhoods in each column role, requiring inequality except on the designated row. Both inclusions are available by comparing a candidate row's incidences with the unary predicate $`N_{H_A}`$ on columns. Call strictly larger rows later. Require the designated column in each block to touch exactly the designated row and all later rows. On full coverage this gives two strict chains with the column at each row's own cut. Conversely the orders specify all these edges.

Use [relative successors](https://github.com/amcnamara/research-complexity/blob/b5914b18711a853d4f231497f9ed9d8000cf1228/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-simple/incidence.md#relative-successor-with-just-two-names) and [the truth equations](https://github.com/amcnamara/research-complexity/blob/b5914b18711a853d4f231497f9ed9d8000cf1228/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-simple/transfer.md#the-two-names-in-an-equation) to check the source at this row. A later candidate is next if each column it touches is touched by all later rows. The inner row quantifier rebinds the candidate name locally. For previous use the union of earlier neighborhoods. Store the input bits and one bit per quantified occurrence after existential normalization, giving $r$ bits in all. Each such occurrence has at most one free variable. At the designated row check its value against the existence of a candidate row satisfying its Boolean body after substituting inner bits at the appropriate arguments. Replicate closed values at every row and require the outer Boolean condition. If all groups pass, induction on the formula forces every truth bit uniquely, with precisely the source models remaining. This argument for full coverage will not be applied to partially checked rows.

### Coordinate and extension checks

At the same private root, for any pattern $P$ and its placeholder $i$ define a unary test $`I_{P,i}`$ meaning that a point of this role reads **this root** at $i$.

* At rank one use the designated slot $`H_P`$.
* At rank at least two use $`T_P\land N_{H_{L_i}}`$. Require **ownership** on this side by
  $`\forall v\forall w\,((I_{P,i}(v)\land T_{L_i}(w)\land E(v,w))\to H_{L_i}(w))`$.

For every pattern $P$ of rank at least two put $`Q=P^-`$ and $`j=j(P)`$. Require extension by the current root at $j$ for **every** parent vertex, including any defective ones,

```math
 \forall v\,(T_Q(v)\to\exists w\,(T_P(w)\land E(v,w)\land I_{P,j}(w))).
```

For every placeholder $i$ retained in $Q$ additionally require copying on every parent edge,

```math
 \forall v\forall w\,\big((T_Q(v)\land T_P(w)\land E(v,w))
 \to (I_{Q,i}(v)\leftrightarrow I_{P,i}(w))\big).
```

These are ordinary two-name formulas. Inside each unary test one can shadow the other name, since only the argument is free there. A root is **certified** if it passes privacy, order, truth, ownership, extension and copying. This definition uses local incidence tests alone. It never invokes the final voting sentence on another start.

## Reading the words on any parsed graph

Take one letter per certified root, in addition to the $M$ fixed letters. Let the actual number of certified roots be $x$. A vertex reads its role's fixed coordinates. Each placeholder of a rank-one slot reads the root letter if it belongs to that certified group. A higher-rank placeholder $i$ reads a root letter if the point touches its certified slot in $`T_{L_i}`$. Other variable readings can be undefined. These readings are single-valued by privacy and ownership. For [the formal statement](Words.lean) read only the absent entry beyond position $d$.

All words of ranks zero and one have representatives. To obtain a word of rank at least two, replace its rightmost group letter by $0$. A parent representative exists by induction. At the root for the removed letter apply extension to this parent. At each previously used root the copy rule transfers the appropriate coordinate along that same edge. Thus the child reads all required letters. This works when two or more occurrences use one root. There is no requirement that parent vertices be voters. If the parent role happens to be the first coordinate role of a two-placeholder child, the very same edge implements the two requirements.

These are the seed and step hypotheses of [word expansion](words.md#how-to-realize-a-power-by-local-tests). They give at least $`(M+x)^d`$ vertices irrespective of failures elsewhere in the graph.

## Which starts vote

The sentence requires the layout and a pattern ending in $`d-a`$ fixed zeroes. Use the rank-zero word itself as the pattern for a structural position.

1. A structural start satisfying that condition votes true.
2. At rank one require certification of the group. Its root is the actual $F$ in the root role. At a partner it is the unique root neighbor, required to exist. Privacy ensures that the partner is the designated slot.
3. At a start of a higher eligible pattern $P$, require for each placeholder $i$ exactly one neighbor in $`T_{L_i}`$. Its unary definition is $`K_i=T_{L_i}\land N_F`$. For $`i=1`$ this point is itself the root. Otherwise require its unique neighbor in the root role. Test certification at each of these designated roots. Lastly require the actual start to be the only vertex of role $P$ touching all the $`K_i`$. This is the unary uniqueness condition
   $`\forall v\,((T_P(v)\land\bigwedge_i N_{K_i}(v))\to F(v))`$.

The choices over coordinates, patterns and roles in these tests are finite disjunctions or conjunctions in the description. Substitution of the root singleton into certification never substitutes for $F$ inside the parser. All starts designating the same root therefore agree on its certification.

Each true start reads a full word. Different true starts cannot read the same one. For rank zero this is by the structure, for rank one by private slots and for higher ranks by the last uniqueness condition. The fixed suffix permits only $`(M+x)^a`$ true starts. In particular, even if a tuple has many indistinguishable copies, the copies cannot create extra votes.

## Equality and labels

The [two inequalities](words.md#two-inequalities-suffice) force every vertex to represent a word, with exactly one vertex per word. Every root is therefore certified and every partner belongs to its private group. Since the root role is nonempty, $`x\ge1`$. Every higher vertex is the unique representative of its tuple. Its links to coordinate slots are prescribed by ownership. Its parent is prescribed too. There is an edge from the required parent by extension and uniqueness of the child. Every parent edge preserves all retained coordinates, and the fixed coordinates of the parent are known, so it cannot have another parent. No additional data edges are available. In particular, **all** root checks hold and the order and truth argument now applies.

Conversely, given a source model, make one vertex per word. Insert the structure, private groups, the two incidence blocks and all bits. Connect each higher vertex to its coordinate slots and to the word obtained by replacing its rightmost group letter by zero. Use a single edge for coinciding requirements. Every root is certified. Exactly the words with the specified suffix vote, yielding the two exact populations. The false side has at least as many starts as the true side.

Index the group letters by order one on their rows. All word positions can now be read from the graph without a choice, as can the unary input bits and order two. The truth bits and all edges have already been fixed by this information. Assigning the $n$ labels to the words gives $`n!`$ distinct labelled graphs per canonical source model. The graph determines $x$ uniquely from the size and has no nontrivial automorphism. This proves the asserted identity including zero in the gaps.

## One failed row

Consider the impossible source on a nonempty order

```math
 \neg\exists u\,\neg\exists v\,S_1(u,v)
```

where $`S_1`$ is immediate successor. On $`m\ge1`$ groups build the complete layout and orders and set the inner successor-existence bit true everywhere. Set the outer existential bit false everywhere. The outer equation and the sentence then pass at every row. The inner equation fails at precisely the last row.

The remaining groups still pass extension and copying, which see the complete physical words. Exactly the suffix-eligible words avoiding the last group vote. Thus $`n=(M+m)^d`$ and $`b=(M+m-1)^a`$. The prescribed comparison rejects. A smaller power would eventually admit these graphs with a false source as explained in [the exponent comparison](words.md#why-the-exponent-matters). This example uses one failed local equation with every vertex still present.
