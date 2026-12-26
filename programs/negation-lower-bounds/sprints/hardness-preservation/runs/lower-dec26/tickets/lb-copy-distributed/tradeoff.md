# The distributed cut bound and the failed identity

Use [the high-pin restriction and parameters](pool.md) and the $d$ cells of [the common layout](layout.md). For every permitted $R$ and forbidden graph $E$, take **any** assignment of one ordinary control word per allowed system. The logical product on the full retained site cube must be exactly the AND of the endpoint disjunctions for that system. No designer of the map gets to choose these words.

Use the costs of [(14) and (15)](https://github.com/amcnamara/research-complexity/blob/4e4a2f6b42367488ee1443b35d454acc5f42b394/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-cuts/avoid.md#choice-of-tests) after restricting to $R$. For any positive implementation of the restricted **slot functions**, cut arbitrary signals, even at several nested levels. At every use of a cut signal substitute its own independent control bit. Include output uses. The three costs refer to that same cut and realization.

* $`q_E`$ is the gate count of any one positive binary circuit on the retained sites supplying every nonconstant section of the remaining map. Sections are obtained by fixing a prescribed ordinary word and any independent bit vector.
* $`e_E`$ counts distinct remaining slot functions on this domain having more than $B$ nonconstant sections.
* $`r_E`$ is the [satisfied-pair cost](https://github.com/amcnamara/research-complexity/blob/4e4a2f6b42367488ee1443b35d454acc5f42b394/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-cuts/pairs.md#a-smaller-cost-that-still-works-for-the-matching-identity). For a system, its assigned word and any fixed nonendpoint sites, pin as few pairs as possible to satisfying values to make the entire **actual** cut vector constant on the full cube of the unpinned endpoints. Take the worst minimum over these choices. Each pin may independently use $`01,10`$ or $`11`$.

**Claim.** A single map on the original $t$ copies, using $`O_\delta(h)`$ positive gates, has for all these choices

```math
r_E\ge m-O_\delta(m^2J^{13}/h)
\quad\text{or}\quad
\left(e_E\ge m\ \text{ and }\ q_E\ge 2^{\Omega_\delta(m^2J/h)}\right).
\qquad (10)
```

Since $`mJ^{14}/h=O(J^{17}/D_0)=o(1)`$, the loss in the first alternative is $`o(m/J)`$. The exponent in the second dominates $`\log_2 h`$. In particular (15) holds whenever $`q_E=o(hJ)`$. This is a counterexample to inferring a cheap cut from the gate budget, including after choosing the retained half and the sparse exclusions together.

## Finishing the fixed wiring

The inputs to the control array are the $`N'=p(3b-n)`$ pooled bits $`U_{G,j}`$ of (3). These are computed signals, not fresh variables. Set

```math
A=\lceil N'/m\rceil,\quad D=\lceil d/m\rceil,\quad
k=\lceil 8A(A+D)m/a\rceil .
```

Here $`A=O_\delta(J^6)`$, $`D=O(J)`$, $`a=\Theta_\delta(h/(mJ))`$ and $`k=O_\delta(m^2J^{13}/h)=o(m/J)`$. Choose an $`a\times d`$ array of indices of pooled bits, with repetitions allowed. Require **every** $k$ columns to name all but fewer than $`m/4`$ indices. This is the [earlier disperser calculation](https://github.com/amcnamara/research-complexity/blob/4e4a2f6b42367488ee1443b35d454acc5f42b394/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-cuts/cells.md#distributing-control-positions-among-columns) with both sides enlarged. Independent uniform entries miss some specified $`\lceil m/4\rceil`$ positions on a specified $k$-set with probability at most $`\exp(-ak/(4A))`$. Summing over both sets gives at most $`2^{d+N'}\exp(-ak/(4A))\lt1`$. Fix a successful array before $R$ and $E$ are known. The circuit uses no randomness.

Write $`b_{li}`$ for the pooled bit in row $l$ and column $i$. Use the distinct tags from (6), writing $j$ for an actual tag site and $`T_l`$ for the set of tags in row $l$, including an extra row zero. Compute

```math
H_0=\bigwedge_{i=1}^d Z_i,\qquad
H_l=\bigwedge_{i=1}^d(b_{li}\lor Z_i)\quad(1\le l\le a),
\qquad Y_{lj}=H_l\lor z_j\quad(j\in T_l).
\qquad (11)
```

These gates cost at most $`d-1+a(2d-1)+(a+1)t\tau=O_\delta(h)`$, since $`d=O(mJ)`$. Equations (4) and (8) cover all earlier gates. Install the outputs on different edges of a fixed physical perfect matching. The prescribed graph has such a matching by its construction. There is room by (6). Set its other edges high and all other slots low. The physical output is therefore the AND of exactly the displayed functions, with no alternate matching available. This completes the one map.

## Distinct ordinary words despite discarded copies

Now fix $R$ and $E$ and use [the layout](layout.md#one-setting-for-all-choices). Write $I$ for its $m$ used cells. For each choice $`x\in\{0,1\}^I`$ of one path per cell let $`u_x`$ be the word prescribed for that system. Under the fixed selector settings the pooled array of $`N'`$ control bits is a vector $`c(x)`$. It keeps all the control flags of the selected data copies and has ones for inactive groups. It is independent of the endpoint values on this restriction.

The vectors $`c(x)`$ are distinct. In fact, outside the chosen data copies fix every **retained site** high for this argument only. The all-high site input accepts under every $`u_x`$, so all the logical factors there outside the data copies accept. The product inside the data copies must have exactly the selected endpoints as its essential sites. Different $x$ give different such sets, so the control words on those data copies must differ. The selectors need not be active during this logical argument. The resulting distinction of ordinary control coordinates is preserved when we restore the selectors in (3).

## Reading free columns with independent cut bits

Take any positive implementation agreeing with (11) on the retained site cubes at all prescribed ordinary words. A redesign after learning $R$, $E$ and the realization is allowed. Denote the actual vector of cut values at ordinary word $`u_x`$ by $`g_x(z)`$ and the remaining slot function by $`P_{lj}(z,u_x,v)`$. Both are increasing in the sites, and the latter is increasing in the independent bits $v$. Substitution of $`g_x(z)`$ for $v$ restores the original slot by topological evaluation.

Fix the common selectors and move, start and bypass guards. All other nonendpoint sites are low unless needed by these settings. In particular every tag in a retained copy chosen for no role is low. Call these the available tags. The control words are untouched. Each $`Z_i`$ for $`i\in I`$ reads its active pair and every other $`Z_i`$ is high.

If $`r_E\gt m-k`$, the first alternative in (10) holds. Otherwise for each $x$ choose satisfying pins leaving at least $k$ groups free and the cut vector constant at $`v_x`$ throughout their cube. Choose $k$ such free columns $`K_x\subseteq I`$. For each $`i\in K_x`$ take the compatible word $y$ lowering its pair and raising all other free pairs, keeping the pins. The corresponding common probe $`w^i`$ leaves the selectors, guards and available tags fixed. Among data sites outside the selector positions set high just the four endpoints of **both** paths of every other used cell. All other unreserved data sites are low. This word depends on $i$ and the layout, independently of $x$ and the pins.

Then $`y\le w^i`$. The two words have the same pooled controls, $`Z_i=0`$ and all other $`Z`$ values high. For any available tag in row $`l\ge1`$, writing $`b_{li}(x)`$ for the bit indexed in $`c(x)`$, the [common probe argument](https://github.com/amcnamara/research-complexity/blob/4e4a2f6b42367488ee1443b35d454acc5f42b394/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-cuts/cells.md#reading-a-common-probe-after-arbitrary-orientations) gives

```math
\begin{aligned}
b_{li}(x)
&=P_{lj}(y,u_x,v_x)\\[0pt]
&\le P_{lj}(w^i,u_x,v_x)\\[0pt]
&\le P_{lj}(w^i,u_x,g_x(w^i))=b_{li}(x).
\end{aligned}
\qquad (12)
```

Indeed $`v_x=g_x(y)\le g_x(w^i)`$. This is the point where raising unchosen data sites could change an internal cut. Equality of the actual answers suffices. The sections used in (12) are included when counting all independent bit settings, even when cut signals include pooled controls or selectors.

## Many distinct remaining functions

Use the rows $`l\ge1`$ in which $`b_{li}(x)=0`$ for at least one $`i\in I`$ and one $x$. Call their set $S$. Every other row is identically one on all columns of $I$ for this family, so needs no observations. For $`l\in S`$ let $`A_l`$ be the minimum over available tags $j$ of the number of distinct functions $`P_{lj}(\cdot,u_x,v_x)`$ as $x$ varies, including constants. Fix a minimizing tag per row. To identify $x$, record those sections, $`K_x`$ and the bits in positions of $`c(x)`$ missed by the array on $`K_x`$, padding to $`\lceil m/4\rceil`$ bits. Equation (12) reads all named positions in rows of $S$. The other entries on these columns are known ones. Thus $`c(x)`$ and hence $x$ are determined. We obtain

```math
2^m\le\left(\prod_{l\in S} A_l\right)\binom{m}{k}2^{\lceil m/4\rceil}.
\qquad (13)
```

Here $`\log_2\binom{m}{k}=o(m)`$ since $`k=o(m)`$. Some row of $S$ therefore has $`A_l\ge2^{m/(2a)}`$. Each of its available tags has at least this many sections, of which at most two are constant. One slot alone implies $`q_E\ge 2^{m/(2a)}-2-M`$ by counting available signals, including free site wires. This proves the claimed exponential bound.

Every available tag of this row exceeds $B$ nonconstant sections. They still give distinct slot functions after cutting. Choose the witnessing $x$ and $`i\in I`$ with $`b_{li}(x)=0`$. The actual common probe with that column low has $`H_l=0`$, even if the column was paid for in that experiment. Raising just one available tag leaves every signal in (3) unchanged because all its selectors are high. That output changes and the others stay low. Equality as remaining functions would imply equality after substituting the actual cut vector at that same word. This proves distinctness even if only the restricted control domain is used. By (7) we get $`e_E\ge 2m`$, completing (10).

## First failed physical requirement

In the layout with all inactive data sites low and the guards set as above, the active endpoint cube has the exact desired output for all $`2^m`$ systems. Each $`Z_i`$ on a used cell reads its selected pair. Their product is necessary because row zero has an available low tag, and sufficient at every other slot.

Choose one used cell and lower both selected endpoints while every other selected pair is high. The physical and logical answers reject. **Raise just one endpoint of the unchosen path of this cell.** The logical answer still rejects because the prescribed word realizes its product on the entire site cube. All $`Z_i`$ are now high, so the fixed physical perfect matching is present and accepts. This failure occurs after every retention considered above. The construction gives no implementation of the full identity.
