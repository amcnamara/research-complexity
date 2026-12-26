# Saturation at the supplied run count

**Claim for the actual keys.** Use the [signed K3 promise and gate basis](weight.md#inputs-and-promise). Write $s$ for the supplied size, $q$ for its NOT count and $M$ for its occupied runs. Take $`p=\lceil\log M\rceil`$. For the full graph and one smaller native graph in the standard layouts below, assume the vertex counts used are at least $`\max(6,4p+4)`$. There is one new exact signed-window representation with $p$ NOTs of size

```math
O\big((p+1)(s+q+1)+M(q+(p+1)^2)+n\log^2(n+2)\big). \qquad (9)
```

On **all** their full-width mixed blocks, including different allowed pinned fillings, the new source attains every rank with both answers. Each block retains the new source's complete list of $`2M`$ keys as soon as a full block exists. This preserves $M$, even if $`M=o(d)`$ is supplied. The attainable **old** keys themselves need not have had this form. At fixed layouts the quantifier is for each supplied circuit there exists a redesign working for all the indicated blocks simultaneously.

## Prescribing the data bits at every mixed weight

Take $u$ vertices. Set $`b=\lceil u/2\rceil`$, $`N=\binom u2`$ and designate $p$ disjoint unordered vertex pairs. Their edge bits in a fixed order give a binary string $`\sigma`$. For each string choose the following two graphs.

**Yes.** Use $p$ disjoint groups of four vertices, with one designated pair first in each group. Reserve another $`b-2p`$ common vertices. The count works since $`b+2p\le u`$. Take all common vertices and from each group take the first pair for bit one and the other pair for zero. Put all edges on the resulting $b$-set and no others. Call its edge set $`C_\sigma`$. It has the prescribed bits and weight $`W_u`$.

**No.** Use the balanced complete $`(b-1)`$-partite graph of weight $`T_u`$ by [Turán's theorem](https://homepages.inf.ed.ac.uk/hguo/files/16.fall-adv.comb/Lecture_3_10.10.2016.pdf). There are at least $`2p`$ parts, all of sizes two or three. Give each group of four two parts. Start with the first pair together and the second pair together. For bit one swap the second and third vertices of the group. Allocate all other vertices once, independently of $`\sigma`$, to fill the balanced sizes. In the resulting edge set $`D_\sigma`$ the first pair is across parts exactly at bit one.

Write $j$ for the ones in $`\sigma`$. At every $`W_u\le a\le T_u`$ take a yes superset of $`C_\sigma`$ of weight $a$ avoiding the $`p-j`$ designated zeros. Also take a no subset of $`D_\sigma`$ of weight $a$ keeping the $j$ designated ones. There is room since

```math
p\le W_u,\qquad T_u\le N-p,\qquad
a-W_u\le N-W_u-(p-j),\qquad T_u-a\le T_u-j .
```

The second inequality follows already from one missing edge per part. Hence both labels realize every string even when $a$ is the first or last mixed weight.

## Positive tests at the original length

For native data $G$ alone use two positive tests

```math
A_u(G)=\bigvee_{\sigma}[C_\sigma\subseteq G],
\qquad
B_u(G)=\bigwedge_{\sigma}[G\nsubseteq D_\sigma].
```

Each violation of containment is an OR of edges outside the indicated graph. Thus $`A_u\le\mathrm{HC}_u\le B_u`$. The yes representatives just constructed pass $`A_u`$ and the no representatives fail $`B_u`$.

The two tests together cost $`O(N+M(p+1)^2)`$. Use the $`2^p\lt2M`$ strings. For the clique checks precompute the conjunction on the common set and for each of the $`4p`$ special vertices the conjunction of its edges to the common set. This costs $`O(N+pu)=O(N)`$. Each pattern combines these with at most $`\binom{2p}2`$ remaining edge conditions. For the multipartite checks a violation is the presence of an edge within a part. Share the OR for parts unaffected by any switch. Each string then checks at most $`2p`$ more parts of size at most three. Count every binary gate.

### Two fixed layouts with varying pins

Choose opposite branch pins in K3. Write $x_0$ for a chosen low input of the first branch, $y_1$ for a chosen high input of the second. Use $L$ for the positive test that some bit outside $x_0$ is high on the first branch, and $H$ for the conjunction requiring the ones of $y_1$ on the second. Thus $`L=0`$ forces the first branch low and $`H=1`$ forces the second high. Branch inputs pinned anywhere below $x_0$ and above $y_1$ respectively are allowed. The two branch orientations can also be included by taking a union of sufficient yes tests and an intersection of necessary tests.

* **Direct.** On the original $Q$ graph edges take $`A^{(1)}=H\land A_v`$ and $`B^{(1)}=L\lor B_v`$. These satisfy (5) by majority. The K3 ignored filling may be **any** word of the required cardinality for each block.
* **Nested.** Use the [fixed smaller layout](weight.md#original-and-nested-placements) with its native data edges, core pins and individually adjustable exterior edges. Let $F$ be the conjunction requiring all fixed graph ones and $Z$ the OR of the positions fixed low. Omit the data and all adjustable positions from both. Use

```math
A^{(2)}=H\land F\land A_u,\qquad
B^{(2)}=L\lor Z\lor B_u. \qquad (10)
```

To see sufficiency set all fixed zeros and all adjustable bits low. A native yes already gives an original yes when the fixed ones are present. Restoring further edges cannot destroy it. To see necessity allow all fixed ones and all adjustable positions high. With no violation of a fixed zero, a native no still excludes the required clique since no exterior vertex has enough neighbors. This proof also works with [the parent's fixed panels](https://github.com/amcnamara/research-complexity/blob/ff6f9aaa559e699051efb443e45646eebac321ec/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-faces/native.md#building-two-alternatives-under-one-clique) since the actual flag positions are fixed zero. Every exterior filling of the required weight is covered. The outer K3 filling can be held fixed throughout the inner tiling.

Locate the same $p$ pairs in the smaller data vertices for both tests. For the direct tests there is no constraint on the other vertices. They can use different spare vertices or different balanced parts. Take $`A=A^{(1)}\lor A^{(2)}`$ and $`B=B^{(1)}\land B^{(2)}`$. These inequalities hold on the entire source promise, including points outside both layouts. The shared code $c$ is the value of the $p$ bits capped at $`M-1`$, computable at ordinary size $`O(p+1)`$ by a constant comparison and selection. For $`M=1`$ the empty word gives zero.

By (1), the first and last mixed weights of each full block map to the bottom and top of the signed promise. Every code occurs on a bottom yes with $`A=1`$ and a top no with $`B=0`$, independently of the allowed fills. Apply [the endpoint construction, (5)–(8)](endpoints.md). The tests cost $`O(n+M(p+1)^2)`$ in total, giving (9). One circuit is built before the block starts or the varying fills are chosen.

## The actual count with a remainder

For either fixed layout let $R$ be its native mixed length. Use $`R=Jd+r`$ with $`0\le r\lt d`$ and suppose full placements exist. Each shorter mixed block with a legal fixed filling also has a key at rank zero with answer zero and a key at rank $`M-1`$ with answer one. Indeed a certified no gives the former below the top by (7), or at the top by choosing code zero. A certified yes gives the latter above the bottom or by choosing code $`M-1`$ at the bottom. Both patterns exist on every mixed weight. Thus **every** join of mixed blocks is a fall, even for shorter blocks, including singleton replacement. Constant tails add none. The actual count in the ordered decoder is therefore

```math
K=JM+
\begin{cases}
0 & r=0,\\[0pt]
r & r\gt0\text{ and the remainder uses singletons},\\[0pt]
M_{\rm rem} & r\gt0\text{ and it uses one signed block}.
\end{cases}\qquad (11)
```

Here $`1\le M_{\rm rem}\le M`$ is its measured count. For the upper bound, any retained drop crosses a different original drop. We do not assume all $M$ survive on that partial block. The cheaper choice gives $`JM+\min(r,M_{\rm rem})`$ for a nonempty remainder. This leaves **no universal subtraction from the leading $JM$ term** on full-width blocks, either internally or across their joins. It does not rule out replacing full blocks by a different narrow tiling or redesigning the computation after placement.

If the outer K3 restriction already shortened $d$ to $w$, statements about an inner block of width $w$ must instead be measured against its actual outer count. The same construction can start from that signed **native** circuit, with the two graph tests and no branch guards, to preserve its run count on full inner blocks. That redesign has the outer graph as its input. It need not extend to a K3 circuit with the earlier count on the wider promise.

## Same degree to lower order

For the useful range $`M\le d`$, $`q=O(\log n)`$, $`s\le n^B`$ with a fixed exponent $`B\ge1`$, (9) is $`O(s\log n+n\log^2 n)`$. Here the exponent $B$ is unrelated to the guard. Thus the saturation construction does not require a fixed increase in the exponent. The new NOT count is $`p\le q`$. This conclusion uses the supplied run hypothesis only. The [ordinary-size route](weight.md#a-circuit-with-the-complete-list) produces such examples at fixed cell width. No argument here supplies $`M=o(d)`$ from ordinary size.

For assembly choose the prescribed prefixes, a subclass of the fillings covered above. All branch and data positions stay fixed. For direct tiling the one changing list is the ignored prefix. For nested tiling it is the exterior prefix with the same core and zero flags. This verifies the hypotheses of [single-read (1)](https://github.com/amcnamara/research-complexity/blob/391e003041076de22bac42a6783f68590b2a9cbd/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/singleton-read.md#statement). Use the **new** source size (9), its $p$ NOTs and the actual $K$ in (11). When $`N=\Theta(n)`$ and $`K\le N`$, this charges $`O(s\log^2 n+n\log^3 n)`$ gates and $`\lceil\log K\rceil`$ NOTs, hence size $`N^{B+o(1)}`$. For direct tiling $`N=Q`$. If the old $q$ is unrestricted keep the $`M q`$ term of (9) even though the new source has at most logarithmically many NOTs in this range. The [length conditions](weight.md#retiling-and-the-degree) still apply. A constant factor or polylogarithmic overhead is **not** a promise of fitting the exact old gate cap.

## Checks

[Palette.lean](Palette.lean) checks the space for switches, the bit read from either witness and the available weight adjustments. Trust-zero Lean 4.19.0 uses only subsets of `propext`, `Classical.choice` and `Quot.sound`. [palette.py](palette.py) checks 2,127 patterns including both parities of vertex count, representing 756,212 mixed-weight cases. It also exhausts 32,768 six-vertex graphs with one explicit switch, 28 windows and nine joins. The same data edge in a six-vertex and a sixteen-vertex layout gives 11,088 representative evaluations across 84 full and 1,302 partial paired placements using three exterior orders. Graph arguments, complexity and composition with the endpoint construction are hand proofs.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-tight
python3 -B "$dir/palette.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Palette.lean")
node graph/github_math.cjs "$dir/palette.md"
```
