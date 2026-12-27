# Exactly when one label suffices

Use the [triangular model at the assigned revision](https://github.com/amcnamara/research-complexity/blob/f5eb9646ebb56e8d87825124c066cc4cdab93c94/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-triangular/upper.md) with the supplier budget extended to every integer $`p\ge0`$. In detail, $`R,b\ge1`$ are integers and $`K=2^b`$. The finite sets $X,Y,Z$ have no size bound. The legal inputs are exactly a nonempty product promise $`P(x,z)\land Q(y,z)`$. The Boolean answer there is given both by $`D_1(y,z)`$ and by $`D_2(\beta(x,y),z)`$ for a label $`\beta(x,y)\in[K]`$. A deterministic exact chain has output $`D(B(A(x),y),z)`$. Public maps and local computation are free. The lengths of $A,B$ are fixed at $p,q$ bits, allowing padding. The reader sees only the report and $z$.

Let $`M(F)`$ denote the largest length of a list $`(x_i,z_i)`$ with $`x_i\in F\subseteq X`$, $`P(x_i,z_i)`$ and $`\neg P(x_i,z_j)`$ whenever $`i\lt j`$. The empty list is allowed. Write $`W(R,b,p)`$ for the supremum of the least possible $q$ over tasks with $`\tau(P)=M(X)\le R`$.

**Exact endpoint.** For all these parameters,

```math
W(R,b,p)=b\quad\Longleftrightarrow\quad p\ge b(R-1).
```

One supplier, an arbitrary observer word of $b$ bits and a reader asking for any one bit give $`W\ge b`$. All questions are legal, $`\tau=1`$, and different words must give different reports.

## Sufficiency with one common decoder

At a nonempty class $F$, seek for each $y$ a label working on every $z$ with $`Q(y,z)`$ and some incident $`x\in F`$. If all such labels exist, end this branch. Otherwise fix a failing $y$ and split by the $K$ values of $`\beta(x,y)`$. All choices and tie breaking are public. The splitting test is determined by $F$ before seeing the actual observer input.

For each nonempty child $G$ of label $l$, take a question witnessing failure of $l$ and a supplier in $F$ admitting it. Every member of $G$ misses this question by the two given identities. Appending the witness pair to a longest list from $G$ gives $`M(G)+1\le M(F)`$. When $`M(F)=0`$, no question is incident. When $`M(F)=1`$, any supplier admitting some question admits every incident question, since a missing one would give a list of length two. That supplier's labels work for every $y$.

Thus the supplier can send the branch choices in at most $`b(R-1)`$ bits with padding. The observer knows the leaf and sends one working label for its actual input. The common reader applies $`D_2`$. It needs no indication of the leaf.

## Necessity even with a redesigned code

For $`R\ge2`$ put $`t=R-1`$. Take $`x\in[K]^t`$, $`y=(u,h)\in[t]\times\{0,\ldots,K\}`$, $`z=(v,i)\in[t]\times[K]`$ and

```math
P(x,z)\iff x_v\ne i,\qquad Q(y,z)\iff u=v,\qquad f=[h=i].
```

The observer alone determines the answer given $z$. The separate label is $h$ if positive and $`x_u`$ if $h=0$. The decoder tests equality with $i$. In a triangular list the first supplier leaves only one possible new question per row. Hence $`\tau(P)\le1+t`$. Equality holds by starting with the all-ones supplier and a question with $i=2$, then changing a single coordinate to two in turn and asking for index one at that coordinate.

If a supplier class contains two words differing at row $u$, every question in that row is incident to some member. For its fixed first message the observer must therefore encode all $`K+1`$ different functions on that row, the zero vector and the $K$ unit vectors. A common question distinguishing any two of them is legal for both using the same member. No $b$-bit report suffices. Thus every class must be a singleton to use only $b$ bits, forcing $`2^p\ge K^t`$. This proof even allows the reader to know the first message.

## A failed use of the original blocks

Let $`X=[2m+2]`$ with $`m\ge1`$, and let $Z$ consist of its singletons and unordered pairs. Use membership for $P$. All binary colorings of $X$ are observer inputs. A question is allowed by $Q$ when it is monochromatic, and asks for that color. The separate bit is the supplier's color. For every $F$, singleton questions give $`M(F)=|F|`$.

Any global first-incidence order of representatives includes every supplier because of the singletons. Let $a,b'$ be the last two. A coloring can isolate $`F=\{a,b'\}`$ from the other suppliers. At $F$ color $a$ and exactly $m$ earlier suppliers zero, and the others one. In either singleton child, the opposite member of $F$ and its $m$ same-color partners give $m$ allowed pairs lost by the child. They touch $m$ different original blocks, those of the earlier partners. The triangular length drops by just one. The estimate fails by an unbounded factor for every fixed order, even with two successive splits by actual labels. The [local progress proof](../sb-triangular/upper.md#why-discarding-questions-releases-triangular-length) needs representatives in the parent. This example only tests that inference. A supplier could name itself in $`\lceil\log_2(2m+2)\rceil`$ bits.
