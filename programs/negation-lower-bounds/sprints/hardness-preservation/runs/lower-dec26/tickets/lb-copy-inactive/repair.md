# What testing every realization already requires

The quantifier on the ordinary flags changes the problem. Here is a converse reduction for the full family of tests. It needs only **one** low pair on the high background. It uses arbitrary accepting discarded inputs in the positive test. It does not start by assuming the original matching identity.

## Hypothesis and consequence

Let $`k=\lfloor\delta h/(2b)\rfloor`$, with $b,t,m,L$ as in [the cut test](separation.md). Let $G$ be any increasing Boolean answer on the $t$ logical copies, in particular $`G=F_h(P)`$ with one fixed positive map $P$. Suppose the following tests hold.

1. Keep **any** $k$ copies. In them take any separated system of exactly $m$ paths of length between 1 and $L$. No forbidden pairs are needed. Fix ordinary flags giving precisely the conjunction of endpoint disjunctions on the full site cube. Require the tests for **every** such choice. Fill discarded copies by any accepting assignments.
2. Require $G$ high with one high endpoint per pair and all other retained sites low. Require $G$ low with one whole pair low and **all** other retained sites high.

There is a constant $`K`$ and a restriction using only wires and constants such that on every simultaneous input

```math
G\big|_{\mathrm{pins}}=\bigwedge_{i=1}^{t-k} F_{b'}(y_i),
\qquad
b'=C\lfloor r/K\rfloor^2=\Theta(b).
\qquad (12)
```

Here $`r=\lfloor\sqrt{b/C}\rfloor`$ and $C$ is unchanged. This is the **same** three-slot sequence, on the smaller side shown. In particular $`(t-k)b'=\Theta_\delta(h)`$. If $G$ is obtained from $P$, all its physical slots are still the slots of $`F_h`$, and there is no increase in the charged positive gate count. The reduction loses a constant factor in the side and does not recover the exact prescribed $`b=\lfloor\log_2 h\rfloor`$.

## Embedding with two sites available

Inside one logical copy embed the smaller graph, initially ignoring the ability to repair a matching. Here is the precise use of [the constant scale transfer](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/transfer.md#placement-through-a-final-constant-change-of-scale). Work on its intermediate torus of side $`s=\lfloor r/K\rfloor`$ and place one entire $`F_{Cs^2}`$ there with its own torus coordinates. There is no extra padding since the side is $`Cs^2`$. There are $C$ paired split labels per point. Each smaller edge is a stay or follows at most 17 unit moves. There is a fixed bound $`J_0`$ on the number of labels and interior visits per point. For each word and position, a prefix permutation fixes the initial point and at most $`3C`$ original edges can leave it. Sum over the bounded set of words and positions. Choose $K$ for that bound, independently of $h$.

The transfer gives old label representatives in the torus of side $r$ and at most 14 indices per point including private interiors. Allocate these **away** from the two reserved site labels and the additional labels below. This is permitted because a stay or unit step allows every choice of the local indices. Use the old directed labels exactly as in [the edge implementation](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/transfer.md#all-sizes-and-slot-positions). Each original left label can send one edge toward an original right label on an enabled smaller edge. Each private interior either matches to its twin or passes the edge through in full. No spurious partial path is possible. These equivalences hold also when the representatives have other external options, provided the private interiors have none. The ignored slots of $`F_{b'}`$ need not be read. They can also be assigned distinct ignored slots by increasing $K$ in the original transfer.

Choose adjacent sites $v,w$ in distinct boxes, for instance the unit move from $`(0,1)`$ to $`(1,1)`$ for the [scaled boxes](separation.md#boxes-with-no-short-translations). At each point allocate two further labels. Orient a spanning tree of the connected unit graph toward $v$ on the first labels, and away from $v$ on the second labels. Connectivity follows from the two-step unit translations. Give both trees loops. Add arcs from every original left representative to the first label at its point and from the second label there to every original right representative. There are no other connections to the embedded graph.

From the first root label to the second allow just two routes. Each goes through the two site labels at $v$ or at $w$, in order, with the designated site bit on the middle arc. The routes through $w$ use a unit step in each direction. The site labels have loops. All other site labels have loops and no other incoming edge to the source of their site arc. The free sites there are therefore immaterial. Keep split interiors and padding high. Assign one color per intended arc, taking the prescribed colors for the sites, turn off unused external slots and give otherwise unused labels loops. This uses at most $`14+2+2`$ indices per point. There is no degree assumption on the trees after they receive the representative arcs. All required label adjacencies are available **before** the fixed split.

## What the extra routes implement

A perfect matching after the split is equivalent to a permutation on old labels, by [the port argument](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/test.md#pins-on-exactly-the-prescribed-slots). If both chosen sites are low, no nonloop part of a cycle can pass through the trees from the embedded graph back to it. With the bridge absent, the nonloop tree directions have no cycle of their own. Thus the answer is exactly $`F_{b'}(y)`$. A matching of the smaller graph always extends by loops on the additional labels.

If $y$ has a matching of size $`b'-1`$ and either site is high, route from the one unmatched left representative through the first tree, through that site and down the second tree to the one unmatched right representative. The internal labels on this route are disjoint from the private edge interiors and use separate copies of the two trees. All remaining new labels take loops. This extends to a perfect matching, including when the unmatched left and right indices are paired with one another.

For every rejecting $y$ there is a maximal rejecting $`y^+\ge y`$. It has matching number exactly $`b'-1`$. Indeed the all-high word accepts, and adding any one of its missing flags yields a perfect matching, from which deleting that edge leaves a matching of the indicated size. An ignored position could not be such a missing flag. Consequently at $`y^+`$ the logical function of **all** its sites is exactly

```math
z_v\lor z_w .
\qquad (13)
```

We have no reason to assert (13) on inputs of larger deficiency. Monotonicity of the tested answer is what permits the use of maximal negatives.

## Exchanging a dummy path for the failed copy

Designate $k$ dummy copies. Give one of them a single path with the indicated two-site test. Across the other $`k-1`$ dummy copies place a separated system of $`m-1`$ paths. There is room by [the selection argument](separation.md#selecting-the-systems-after-the-restriction) with all sites free and no forbidden pairs. Use any of the [programmed logical pins](sound.md#exact-programmed-answers-and-the-first-gap) on the dummies. Fix **all** dummy sites high in the restriction. Use the embedding above in each of the other $`t-k`$ copies, pinning both designated sites low and all its other sites high. This specifies the same input substitution for all $y_i$.

* If every smaller input accepts, keep the $k$ dummies. The other copies all accept. The tested positive input with one high endpoint per pair is below this restricted input, so $G$ accepts.
* If one smaller input rejects, increase it to its maximal negative. Keep that copy in place of the single-path dummy. The latter now accepts as a discarded copy. Increase all other smaller copies to the all-high **logical** inputs, which accept. Equation (13) supplies the one replacement path. There are still exactly $m$ paths and exactly $k$ retained copies. The entire resulting input is a tested negative above the restricted word, with just one retained pair low. Thus $G$ rejects on the restricted word too.

This proves (12). Only the tested inputs used to compare with the fixed substitution vary. Neither $P$ nor any of its output slots changes. Even the positive test could be confined to the chosen dummy realization, provided the discarded accepting words are arbitrary. On the negative side the essential extra realizations are those in (13) for all maximal negatives of the smaller graph.

The proof identifies a missing case in the constructions here. A correct one-word realization can use pins that reveal the route in advance. In (13) all the edges of a maximal negative may be present except for an arbitrary obstruction. The logical truth table on the sites is the same one disjunction. Its ordinary flags need not give a route program. The argument gives a reduction for universal tests and leaves the linear-size product problem at constant density open.
