# Even arbitrary losing pins cannot generally freeze the trees at the old cost

The [simpler guard](guard.md) breaks zero pinning but can itself be frozen by a single losing singleton. Here we allow **any** losing values on all the pinned source words. The obstruction survives, with repeated projections and zeros at every variable leaf. It is compatible with [the upper bound (9)](capacity.md).

Consider a common restriction choosing some sources, fixing each of those to a value of seed answer zero and leaving the others completely free. Ask that both tree answers become constant on inputs with at most one winning free word. For the [fixed wrapped response](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/result.md#family-pins-and-cost) there are exact recoveries at all sufficiently large lengths for which this requires at least

```math
D/2+\lfloor D/16\rfloor-1 \qquad (12)
```

pinned sources. There are two versions.

* Projections alone suffice using the wrapper on illegal proposals. The proposals are legal on all losing inputs and on all one-winner probes.
* Positive joint circuitry suffices with the same two proposals legal on the **entire cube**.

Neither version needs a hard output from a conditional test in order to recover the requested OR. The example obstructs the common restriction and stays below the crossing ceiling.

## Three conditional tests with incompatible requirements

Let $`s=\lceil k/2\rceil`$. Take the image $H$ of $`t\mapsto(2t-k-1)^2`$ on $`1,\ldots,k`$. For all large lengths this polynomial is allowed and has exactly $s$ distinct values. It is a minimum winning support. Split $H$ into two nonempty parts $`A,B`$. On a word $y$ write $`a(y)=[A\subseteq y]`$ and $`b(y)=[B\subseteq y]`$. Both tags cannot hold on a losing word. Each can hold alone, by taking exactly its own part.

Take six independent words $`X_0,X_1,X_2,Y_0,Y_1,Y_2`$. Indices are cyclic modulo three. Require

```math
C_i=a(Y_i)\land b(Y_{i+1}),\qquad
T_i=C_i\land h(X_i).
```

Two requirements $`C_i`$ holding together force a common selector word to contain both parts of $H$. Thus on six losing words at most one $`C_i`$ holds. When at most one selector wins at most two hold, since all three require every selector to win.

For a projection implementation, make each $`C_i`$ a physical seed leaf with positions in $A$ copied from $`Y_i`$, positions in $B$ copied from $`Y_{i+1}`$ and the rest zero. Its threshold and answer both equal $`C_i`$ by the minimum size. Give it a sibling bottom $`X_i`$ and set the fresh leaf in their parent to zero. The parent computes $`T_i`$ with score $`C_i[|X_i|\ge s]`$. These three pairs use six bottoms. On all losing inputs the total score is at most one.

For the positive implementation, use just **one** bottom with data

```math
u_x=\bigvee_{i=0}^2(C_i\land [x\in X_i]),\qquad x\in\mathbb F_m.
```

Its score is at most one on the entire cube. On all losing inputs the data are zero or one of the losing targets, so the answer is zero. When more than one requirement holds, at least one selector already wins. The data may then be a union. No correctness on this union as a selection of one target is needed. The three conjunctions cost at most $`3(s-1)`$ binary gates in total. Sharing them across the coordinates costs another $`5m`$ binary gates for the data. No new NOTs are used.

## Installation in one query

Take

```math
t=\lfloor D/16\rfloor,\qquad f=D/2-t-1,\qquad
g'=\min(g,D/2),
```

where $g$ is the available graph word count of [the legal group projection](https://github.com/amcnamara/research-complexity/blob/27a0ed9d174b4f045d634b5c5621c76ae491f3fa/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-threshold/attain.md). Use $`r=f+g'`$ free source words. There are enough graph words since $`g'\ge D/2-o(D)\ge 6t`$ eventually. Put $f$ raw free words on bottoms of the first tree. Route the other $`g'`$ words into the graph by the cited projection, zeroing surplus flags. The graph computes their exact OR. From **these graph words** choose $t$ disjoint sets of six for the construction above. Only their wires are reused. No word of the first group of $f$ is one of the six.

In the first tree reserve the indicated bottom pairs for the projection version or one bottom per group for the positive version. Place $`2U`$ fixed losing words of score one at spare bottoms, where $`U=\lceil\sqrt D\rceil`$. This fits even with pairs because $`f+6t+2U\le D`$ eventually. Zero other unused bottoms. Every fresh word except the zero words in those pairs is the identity image. Thus all remaining nodes compute OR and add the scores of their two subtrees. Set the second tree entirely to identity images, giving answer one and score $D$. Zero the padding. The graph pins $`Q-g'm`$ edges. Of $`(4D-2)m`$ physical tree inputs the variable positions are $`fm+3t(m+s)`$ in the projection version and $`(f+t)m`$ in the positive version. The others are fixed. The original requested face still has precisely $`rm`$ independent positions.

The physical K3 answer is exactly the requested OR. The raw words and the graph suffice for all winners. On total rejection the added subtrees are false. For either version the weight always satisfies $`W\ge Q(D+2U)=2P_0`$. When all inputs lose it satisfies

```math
W\le Q(D+2U+f+t+U)=3P_0-Q .
```

Use $`(z,z')=(0,1)`$ at every consumer. The first input is one. The second input with the first proposal substituted is $`[W\ge3P_0]`$. Below that last cut both proposals are legal. At or above it the second proposal equals the second input, so the wrapper returns one, necessarily correct since all-losing inputs are below the cut. In the positive version the same upper bound holds for all inputs. In the projection version one winning word can add at most one to the displayed score bound over all groups. To reach $`3P_0`$ would require all $Q$ edges, which is impossible in the group projection since some pairs within independent parts are always absent. Thus both versions are legal on the probes used below. Both use one response, eight wrapper gates, the stated outside gates and at most $`q-2`$ NOTs.

## A lower bound on the cost of freezing

Fix any such losing pins. The first tree is false at the remaining zero input. Each of the $f$ raw words must be pinned, since alone it could raise that tree. Within a group, at most one pinned word leaves some triple $`X_i,Y_i,Y_{i+1}`$ untouched. A target belongs to one triple and a selector to two. Set that target to $H$ and its two selectors to $`A,B`$ respectively, with other unpinned words zero. This is a one-winner input and $`C_i`$ holds. The projection version now raises its parent. The positive version puts $H$ into the data by inclusion. In both cases the first tree rises. Every group therefore needs at least two pins, proving (12) by $`f+2t`$. Conversely the $f$ raw zeros and two zero selectors per group suffice.

The [older exception count](https://github.com/amcnamara/research-complexity/blob/afb24aa47598bb40fcb46b32885434e721aea98c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one/tree.md#two-quantities-for-unrestricted-encoders) is $`E=0`$ in both versions. A mixed projection tag vanishes on every isolation and so does the multiplexed word. Hence the obstruction is distinct from large $E$. In fact $`r=D-t-1-o(D)`$ here and one can ignore the conditional subtrees in verifying the OR. A proof requiring the tree answers to be constant on **all** one-winner probes would discard more sources than are actually needed for the comparison.
