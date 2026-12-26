# A single vector for all cross pairs

**Bipartite bound.** Let $`f(x)=H(x,\neg G(x))`$ be a total increasing bit, with $H,G$ positive and $B$ joint binary gates in addition to the shared NOT. Write $h$ for the binary size of $H$, treating the complemented signal as a leaf. Fix a bipartite graph of tested pairs on the raw positions. If $m$ positions have positive degree then one positive vector of joint size at most

```math
mh\le nB\le(n+B)^2/4
\qquad (1)
```

passes every pair for the given guard, at every assignment of the other bits. This uses one exponent independent of the graph, degree, supplied circuit and number of connected components.

Use the [sprint convention](../../../../SPRINT.md) of nonuniform binary AND and OR, arbitrary depth, free constants and unlimited free fan-out. Words are sets of positions. Define

```math
A(x)=H(x,0),\qquad D(x)=H(x,1),\qquad W=\{x:A(x)=0,\ D(x)=1\}.
```

On $W$ the increasing functions $f$ and $G$ are opposite. Thus $G$ agrees on comparable words of $W$. This is the only property required of the actual guard. Keep it fixed throughout. For a positive vector $T$ write $`Z(x)=\{i:T_i(x)=0\}`$. Test the image

```math
r_e(x)=(x\setminus e)\cup(Z(x)\cap e)
```

for every tested pair $e$. The required equality is $`G(r_e(x))=G(x)`$ for every $`x\in W`$. Neither the identity of the tested pair nor a setting of the other bits is supplied as extra advice to the vector.

## Paths, even cycles and arbitrary bipartite graphs

On a path take the two vertex classes alternately. For an even cycle the closing edge still crosses. On an arbitrary bipartite graph take any fixed bipartition $`U,V`$. Assign the [earlier individual replies](https://github.com/amcnamara/research-complexity/blob/3fbb560106a30db5990720d68f526938f4c76ab6/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-shared-wire/pivots.md#one-output-and-one-wire) with opposite preferences across edges,

```math
T_i(x)=A(x\cup\{i\})\quad(i\in U),\qquad
T_j(x)=D(x\setminus\{j\})\quad(j\in V).
\qquad (2)
```

Use constants at isolated vertices. Each active output takes at most one frozen positive copy of $H$. Every gate of that copy feeds all its consumers, including every test incident to that vertex. No copy of $G$ is required to produce the vector.

Take $`x\in W`$ and $`e=\{i,j\}`$ with $`i\in U,j\in V`$. At $i$ a present bit stays present, and an absent bit is inserted only when the new word still has $`A=0`$. At $j$ an absent bit stays absent, and a present bit is deleted only when the new word still has $`D=1`$. Consequently

```math
x\cap r_e(x)\in W,\qquad x\cup r_e(x)\in W .
\qquad (3)
```

Indeed the intersection is the original word with at most the permitted deletion, and the union is the original word with at most the permitted insertion. Both are comparable with $x$, and they bound $`r_e(x)`$. Positivity of $G$ gives agreement even if the tested word and $x$ themselves are incomparable. This proves (1). The same vector works on the entire complete bipartite graph between the active classes.

The count can also be bounded by $`(B+1)B`$. A positive binary output cone with $h$ gates depends on at most $`h+1`$ distinct leaves, by counting edges in the connected cone. For every raw position absent from $H$, (2) on pivots is just the constant zero on $U$ or one on $V$. Use those constants without copying gates. This includes positions read solely by $G$.

## Distinct representatives for edges

Bipartiteness is sufficient and can be relaxed. If each tested edge can be assigned to one of its endpoints so that no vertex receives two edges, the joint cost is at most $`m(2h+1)`$. For a vertex $i$ assigned $`e=\{i,j\}`$, use

```math
T_i(x)=A(x\cup\{i\})\lor D(x\setminus e).
\qquad (4)
```

At an unassigned active vertex take either rule in (2). Each output is still safe for its individual move. An attempted insertion with $`A(x\cup\{i\})=1`$ is blocked. A present $i$ can be deleted only when $`D(x\setminus e)=1`$, implying $`D(x\setminus\{i\})=1`$. For an edge assigned to $i$ the only further dangers for (3) are two insertions or two deletions together.

* With both positions absent, $`D(x\setminus e)=D(x)=1`$, so $i$ stays absent.
* With both present, deleting both entails $`T_i=1`$. Since $`A(x\cup\{i\})=0`$, this forces $`D(x\setminus e)=1`$, justifying the joint deletion.

This proves (3) and the claimed price. A tree assigns each edge to the child after choosing a root. A single cycle assigns each edge to the next vertex cyclically. Attached trees assign edges away from the cycle. Conversely, distinct representatives imply at most as many edges as vertices in each component, hence at most one cycle there. Thus the rule covers pseudoforests, including odd cycles. Different connected components may use different rules.

## Limits

These are simultaneous tests after pinning all but two positions. They do not give agreement with $G$ after changing the entire word. On the three-bit path $`1,2,3`$ put the two ends in $U$. Take $`G=x_1\land x_3`$, $`H=x_2\land(G\lor z)`$. The total output is $`x_2`$. At the pivot $`\{2\}`$, (2) keeps the middle and inserts each tested end. Each pair image keeps the guard zero. Updating the whole word at once inserts both ends and the guard becomes one.

The [earlier ten-pair extraction](https://github.com/amcnamara/research-complexity/blob/82b470f13ff888e15c822ac121649225d9c97688/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-directions/guard.md) uses two odd cycles sharing a vertex. It lies outside both classes. Its omission statement fixed specific other tags. The proofs here allow arbitrary pins.
