# The shallow-prefix bound transfers to grids

On the [fixed square torus](boundary.md), a growing NOT saving at size $`P^8`$ exists. Yet the **same shallow-prefix restriction** as on the ordered family rules it out. The conclusion below uses only the [two external rational implications and source construction](squares.md#hard-source-and-the-direction-of-every-answer) for hardness. The placement uses neither expansion nor the simultaneous packing behind the ordered family.

Let $`\ell=\log_2 P`$. Fix $`H\ge3`$. In one topological order take $`j\le k`$, $`j=O_H(\log_2\ell)`$, and suppose that after **every** setting of earlier NOT outputs, the first $j$ NOT inputs have unbounded AND/OR descriptions of depth at most $H$, of polynomial total size over these settings. Positive descriptions suffice, and the proof allows signed literals. Later gates are unrestricted. For the same graph, charge, full promises, gate accounting and zero error as [before](boundary.md#experiment-and-permissible-answers), every such separator satisfies

```math
 k\ \ge\ j+\ell-(H-1)\log_2\ell-3\log_2\log_2\ell-O(1).
 \qquad (1)
```

In particular $`j=\lceil H\log_2\ell\rceil`$ gives $`k\ge\ell-O(1)`$, with surplus tending to infinity. The inexpensive tile circuit therefore cannot have this prefix in any topological order with a fixed polynomial description bound across an unbounded sequence. This is a restriction on actual input functions of the NOTs. No minimum depth for a particular syntax is assumed.

**More generally**, a connected simple four-regular host with any fixed odd charge suffices if it contains $M$ vertex-disjoint square grid minors of side at least

```math
 C\,\ell^{(H-1)/2}(\log_2\ell)^{3/2}.
 \qquad (2)
```

Here $C$ is sufficiently large depending on $H$, description exponent and the fixed source constants. With $`W=\lceil(D+10)\ell\rceil`$ for an exponent $`D\ge1`$ bounding the number of description gates by $`P^D`$, the conclusion is $`2^{k-j}\ge 1+M-jW`$. Thus $`M=\Omega(P/\ell^H)`$ already suffices for the original leading restriction at the indicated $j$. On the torus packing actual squares gives the stronger (1). This geometric sufficient condition makes no assertion about the existence of those minors in the ordered graph or in arbitrary expanders.

All historical repository references below use `c060812c806717c8acbca153a2de1d39121b3dfc`. I derived this extension after the initial prediction about unrestricted copies. It is adversarial research, with no independent review verdict.

## Preserving one input in every group

Replace each independent permission of each [source matrix](squares.md#a-rectangular-array-of-affine-constraints) by a tree of odd majorities, on distinct leaf parameters. An individual parameter may occur at several physical ports. A successful restriction will leave one independent bit per tree, for **every** tree. The majorities are constraints realized by local rows as shown below. They are never computed by free circuit gates.

A stage acts on many identical disjoint voting trees. Each tree has common arities $`b_i`$ at each level $i$, numbered from its leaves. A full leaf word is regular if at every internal vertex the two child vote counts differ by exactly one. Let $B$ be the number of regular words giving output one, also the number giving zero by complementation. Every regular word has exactly

```math
 A=\prod_i \frac{b_i+1}{2}
```

eligible leaves, where the factor at each level is $`(b_i+1)/2`$. Follow children voting with their parent. At every step there are that many choices. Flipping the final leaf reverses the majority all the way up, preserves all margins of one and makes the same path eligible in the opposite word. Erasing this leaf therefore gives a restriction returning exactly its sole free bit. Each such restriction has exactly one endpoint of each sign and can be recovered from either endpoint and an eligible position. There are $AB$ restrictions. Draw uniformly and independently between trees.

This generalizes the single-level count in [signed switching, (23)](../../../../../../../nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-weight-redesign/signed.md#balanced-version-of-a-blockwise-switching-argument), also used in [the later balanced comparison](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-mixed-guards/balanced.md). The product $A$ of eligible counts replaces the number of majority positions in one flat group. A uniform star and arbitrary remaining bits would not preserve the trees.

### Switching at one stage

For any DNF of width $u$ with signed literals, $`u\ge1`$, and $`A\ge128u`$, the probability of canonical decision depth at least $W$ is at most $`2\cdot8^{-W}`$. Complement for CNFs. Remove contradictory terms and repetitions. At each node stop if resolved. Otherwise query all free variables of the first nonfalsified term in a fixed order, then re-evaluate. For a bad restriction take a deterministic witnessing path and stop just after the first whole term reaching $W$ queries. There are $`W\le r\lt W+u`$ queries, in distinct groups because each has only one free bit.

For $m$ groups, let $`N_r`$ count bad restrictions of this length. Fill queried bits by the satisfying values in their queried terms and complete each untouched group either way. Record each queried literal position within its term, a last-position marker and its actual path answer. On untouched groups record the erased position among eligible leaves in the completion, in group order. The completed word locates the first queried term as the first satisfied term. Earlier terms already had fixed falsifiers. Restore its queried bits to their **path answers** using the record. The same reasoning now locates the next queried term. Only after recovering the groups restore the stars, including the untouched ones by their eligible positions. This also recovers the extra untouched completions. Thus

```math
 N_r\,2^{m-r}\le (2B)^m(4u)^r A^{m-r},
 \qquad
 \frac{N_r}{(AB)^m}\le(8u/A)^r\le 8^{-r}.
```

Summing gives the claim. Width expansions in the proof need no circuit gates.

### Scheduling the descriptions

Use $H-1$ stages with $u=1$ first and $u=W$ thereafter. Concatenate the voting levels from these stages, the first stage nearest the physical leaves. At each stage partition the current variables by the disjoint next subtrees. Given any previous restrictions, draw fresh independent regular restrictions within those subtrees. Each makes its output one of its leaf variables exactly. The next stage always receives the required number of independent variables. No uniformity assumption on the final full-tree restriction is used.

At height one, an OR has width-one terms and an AND width-one clauses. Subsequently expand a child tree of depth below $W$ by its accepting paths for an OR parent, or by clauses excluding its rejecting paths for an AND parent. These are signed tests of width at most $W$, even after constant and repeated wire substitution. Trees from earlier stages can only shrink. Bound the probability of first failure over all gates, stages and earlier NOT settings by $`2(H-1)P^D\,8^{-W}=o(1)`$. Hence one restriction works simultaneously. At height $H$ each final description now has a certificate on one side of width at most $W$, with no further switching needed.

On the resulting product of positive source choices $`R^M`$, walk down the actual prefix. For a constant next output on the retained positives, fix the prefix bit at no cost. Otherwise choose a positive with the certifiable outcome and fix its at most $W$ touched **whole** copies to that same witness. These choices preserve every previous positive decision by inclusion. At least $M-jW$ independent hard copies remain. Each still has its all-ones choice, and a negative in any one of them forces a host negative regardless of the earlier prefix. The [one-sided guard and descent](squares.md#what-the-physical-circuit-must-spend) prove $`2^{k-j}\ge1+M-jW`$. Nothing about a discarded positive witness needs to be communicated to the physical circuit.

## Making the voters fit

A flat group of $W$ inputs charged a square of side proportional to $W$ per permission could consume the intended saving. Two details reduce this cost. First, each voter transmits **one field element**, including to its parent. Second, the arities grow from the leaves so the area for routing one voter can be charged to its descendants.

### Arity and area

Use odd square arities to place the children in equal rows and columns. At the first stage use just $`17^2`$ children. At the second use the smallest positive integer $F$ with $`9^F\ge512WF`$, so $`F=O(\log W)`$ and $`9^F=O(W\log W)`$. Start with $`F_0=0`$ and take successive levels

```math
 F_i=\min(F,2^{i-1}+i+2),\qquad b_i=9^{F_i-F_{i-1}}
```

until $`F_d=F`$, using indices local to this stage. Since $`2^d\le4F`$, the eligible count at this stage is at least $`9^F/2^d\ge128W`$. The first arity is at most $`9^4`$. At each further level $`F_i-2F_{i-1}\le-i`$. Each remaining stage needs only one level of arity the least odd square at least $256W$. Such a level has at least $128W$ eligible choices. Over the entire tree the number of leaves is $`N=O_H(W^{H-2}\log W)`$.

Now index levels across the entire tree, put $`N_i=\prod_{j\le i}b_j`$, $`N_0=1`$, and choose a common binary extension field of bit dimension $`r=\lceil\log_2(1+\max_i b_i)\rceil=O(\log W)`$. The preceding schedule gives

```math
 \sum_i \sqrt{b_i/N_{i-1}}=O_H(1).
 \qquad (3)
```

Indeed the first stage and first level of the second cost bounded constants. The remaining terms of the second stage are bounded by $`3^{-i}`$ in its local numbering. Every later arity is $O(W)$ and already has at least $W$ leaves below each child.

### Exact field symbols

A leaf allows any supplied symbol if enabled and only zero if disabled. Use one unary site per bit with the same permission parameter. A voter with $b=2h+1$ children uses $b$ distinct fixed elements of the field. Its incoming symbol $z$ must be the coefficient of $`X^h`$ in a polynomial of degree at most $h$ whose evaluations at those elements are the children's symbols.

Inductively each child allows either the whole field or just zero. With $z=0$ take the zero polynomial. With $`z\ne0`$ feasibility requires at most $h$ disabled children by the root bound. Conversely multiply the factors for the disabled points by a power of $X$ reaching degree $h$, then scale by $z$. This realizes **every** requested symbol exactly when a majority is enabled. In particular the parent does not have to copy the child construction separately for each coordinate. The root receives the column coefficient in one coordinate and zeros elsewhere. All tests are binary linear since all evaluation points are fixed. This is the field-valued version of the [earlier monic test](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-shallow-front/proof.md#a-sparse-affine-realization-of-a-flexible-permission).

### Layout of the equations

A voter has $O(br)$ binary variables and equations, counting its incoming symbol, lower coefficients and child outputs. Use the [rectangular array](squares.md#a-rectangular-array-of-affine-constraints) on top of its child layout, one horizontal equation per row. Each variable occupies a vertical track. Variables may be freely initiated or terminated locally, with all unused incidences fixed to zero. Reserve the first $r$ top entries for the input. Assign output tracks to the child routes below. These tracks may be spaced arbitrarily by using zero matrix columns, since additional width is already paid. No hard subproblem is solved inside a port.

Let $s$ be the common side for the child boxes, each with $r$ adjacent input positions along its top. Arrange $`\sqrt b`$ columns each of $`\sqrt b`$ boxes. Just left of each column reserve $`\sqrt b\,r`$ vertical tracks, one per arriving bit for that column. Just above each box reserve $r$ horizontal rows. In those rows, turn its own tracks right, one per row, then down into its inputs. Other vertical tracks continue straight through independent horizontal crossings. Paths use disjoint edges and stay outside box interiors. Put the extra incoming and local variable tracks of the parent array in a left margin of width $O(br)$. Its equation rows span this margin and the columns of boxes. Both dimensions of the new square are at most $`\sqrt b\,s+C_0br`$ for an absolute constant, padding if necessary. A leaf has side $O(r)$. Dividing the recurrence by $`\sqrt{N_i}`$ and using (3) gives side $`O_H(r\sqrt N)`$ per full voting tree.

The hard matrix has $`O(\ell)`$ columns and $`O(\ell)`$ rows. Give each column its own tree. Apply the same arrangement with the next square number of boxes, padding unused slots. The input to each box needs only one variable bit from the matrix, with its other coordinates zero. The top array now enforces the source equations on the binary column coefficients. Total side is

```math
 O_H\big(\sqrt{\ell}\,r\sqrt N+\ell r\big)
 =O_H\big(\ell^{(H-1)/2}(\log_2\ell)^{3/2}\big).
```

This proves the torus cost. Tiling with that side leaves $`M=\Omega(P/(\ell^{H-1}(\log_2\ell)^3))`$, with $jW=o(M)$. On every leaf setting, feasibility exactly means the conjunction of the corresponding source successes. The [single covering-table construction](squares.md#a-rectangular-array-of-affine-constraints) works also on internal field constraints after binary expansion. Every enabled local tuple is covered on failure. All variable ports are constants or positive wires. In a surviving group every repeated label comes from its one column, so every directed discrepancy in a varied copy still gives the corresponding source answer. This completes (1).

## Why ordinary grid minors suffice

Replace each grid site by a constant-size tile before taking a minor model. We require a subcubic implementation of the full relation on wire bits. The [older product crossing](../../../../../shared-computation/runs/lift-dec27/tickets/lift-component/crossing.md) transports chosen private products. At a site carrying two wires the north, west bits $(x,y)$ must give east, south bits $(y+a x,x)$, for $a=0$ or $1$. Run two parallel wires left to right, initialized at north and west. Add the bottom into the top, then the new top into the bottom. This gives $(x+y,x)$. For $a=0$ add the bottom once more into the top. Each addition uses one trivalent equality at the unchanged wire and one trivalent parity at the changed wire. Summation is binary. Both output bits are forced, and every input extends. A bend uses equality.

For explicit coordinates in a seven-by-seven square indexed from zero, take parallel rows two and four and vertical rungs at columns one, three and five. Connect the north midpoint via $(1,0)$ down to the first upper vertex and the west midpoint via $(0,4)$ to the first lower vertex. From the last vertices reach the east midpoint via $(6,2)$ and the south midpoint via $(5,6)$. Coordinates are column then row. Omit the third rung when unused. Neighboring side midpoints join by one edge. Free starts, fixed inputs, required outputs and free terminations replace the corresponding access arm by an internal unary endpoint, with the exterior edge pinned to zero. A permission end can use one such unary endpoint with its bit-one tuple labelled by its parameter. Unused positions are zero. This implements all array, turning and interconnection sites, including independent crossings.

In each connected branch set of the grid minor join the at most three used attachments in a tree. Take their median for three or an attachment for one or two. Repeated attachments give zero-length arms. Put the relation at this representative and equality on the paths. All incidences off the resulting subdivision are pinned to zero. Vertex-disjoint grid models thus give a single physical map. Host connectivity and odd charge permit the same offsets for each required negative witness regardless of where the singleton lies. There is no separate charge path competition between the models.

## Reproduction and attribution

[Votes.lean](Votes.lean) proves the field-symbol equivalence and the counting inequality given the decoder bound. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and trust zero reported `propext`, `Classical.choice` and `Quot.sound` in union. [votes.py](votes.py) enumerated 324 restrictions of a ternary tree of depth two. On one ordered signed DNF over two such trees, 419,904 restriction and answer combinations gave 281,736 zero-query paths, 116,760 one-query paths and 21,408 two-query paths. It decodes every nonempty path. The replay also checked 512 two-level field interfaces over four elements, 2,300 schedules, 72 stacked layouts and eight crossing cases. The geometry, tree law, decoder injection, instantiation and asymptotics remain hand arguments.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-stress
python3 -B "$d/votes.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Votes.lean")
```

[Carmosino et al., ICALP 2021, Lemma 15](https://drops.dagstuhl.de/storage/00lipics/lipics-vol198-icalp2021/LIPIcs.ICALP.2021.44/LIPIcs.ICALP.2021.44.pdf#page=8) give blockwise switching with one free position. The internal balanced restriction cited above preserves one flat majority. [Kardeş v1, Lemma 2.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1) use recursive majority for negation elimination and fixed savings for polynomial-size monotone families respectively. [Amireddy, Jayasurya and Sarma v1, Theorem 4.3](https://arxiv.org/pdf/2301.00136v1#page=17) give an adaptive monotone decision tree of height $k+1$. These comparisons do not by themselves supply the field interfaces, the regular endpoint count on varying arities, or a simultaneous grid placement charged at one physical exponent.

I searched the program and cumulative indexes, public semantic index and offline academic graph for grid minors, rank, switching, recursive majority, span programs and limited negation. I checked references and citations for `10.4230/LIPIcs.ICALP.2021.44`, `2301.00136` and `10.1007/978-3-030-58150-3_23`, `2612.00464` and its arXiv DOI. The snapshot used S2AG CS v2 of 10 November 2026, citing years from 2020, Crossref to arXiv through July 2026, arXiv changes through 25 December and selected OpenAlex updates including 26 December. The last preprint had five selected OpenAlex citations and no S2AG resolution. Historical graph and some vectors were stale. Coverage of recent and alternate editions is incomplete. Priority remains open.
