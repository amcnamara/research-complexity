# A sharp threshold for partial certificates of the one-fall bit

**Candidate for [extract](../../../../../../OBLIGATIONS.md).** Give some raw bits a second input representing their complements. Require agreement with the history on true encodings and an increasing answer everywhere. The least extension always has a polynomial positive circuit. At the opposite extreme, bound the number of unspecified bits **separately in each certificate**, leaving the entire data board unspecified if desired. Take the greatest increasing extension subject to rejecting inputs over this cap. At the old NOT budget and up to any fixed number more, its polynomial-size regime coincides with its polynomial **positive** regime under the sparse matching premise below. Thus neither choice can witness an adjacent jump in that range.

All comparisons are for a total bit on the same independent inputs on both sides, arbitrary nonuniform redesign, free constants, wires and fan-out, and one gate per binary AND, binary OR or unary NOT. Only the lower bound uses a hardness premise.

## The answer and the encoding

Use the [history recursion (7)](https://github.com/amcnamara/research-complexity/blob/0ec51eb7198ea953ffa70c34cfa5bf9ce19514a3/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-history/rank.md#recursion-and-chains) and [even answer](https://github.com/amcnamara/research-complexity/blob/0ec51eb7198ea953ffa70c34cfa5bf9ce19514a3/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-history/one.md#the-one-output-test). Let $`m\ge2`$, $`2\le u\le m`$, $`j\ge1`$. On the old scales $`u=\lfloor m^{1/16}\rfloor`$ eventually meets these conditions. Write $`t_j`$ for the positive prefix length and $`f_j=[t_j\text{ even}]`$. A leaf has length its own bit. Each internal node uses two fresh square boards $X,Y$ of side $m$ and two vectors of length $m$ forming $Z$. At a node of height $h$ with child width $`w=2^{h-1}`$, the length is given by the following table. The four switch bits $`a,p,q,s`$ are the positive tests in the cited recursion. Here $q$ is a local bit.

| Case | Length |
|---|---|
| $`a=0,p=0`$ | $0$ |
| $`a=0,p=1`$ (left exposure) | Left child length |
| $`a=1,s=0,q=0`$ | $w$ |
| $`a=1,s=0,q=1`$ (right exposure) | $w$ plus right child length |
| $`a=1,s=1`$ | $2w$ |

Specifically $`a=[|Y|\ge m+1]`$, $p$ is $a$ OR coverage of all rows and columns by $`X\cap Y`$, and $`q=[|Z|\ge 2u-1]`$. The test $s$ fires at weight at least $2u$, or at weight $`2u-1`$ for a malformed selection or a forbidden edge. At that exact weight, omission of a column bit in a threshold detects its absence. This gives positive tests as in the source. Left exposure means $Y$ is exactly a permutation contained in $X$. Right exposure requires $`a=1`$ and $Z$ selecting exactly $u$ rows and $`u-1`$ columns with every selected row's neighbors in the selection. No increasing pair can go from left to right exposure because a permutation still present would require $u$ different columns. The reverse order contradicts increasingness of $a$. At height one the only odd length is one. Every length threshold is increasing by the positive recursion, whose second half can be nonzero only when its first half is full. At every greater height, odd lengths arise only on exposures, with even offsets. Induction therefore gives

```math
v\le v',\quad t_j(v),t_j(v')\text{ odd}
\quad\Longrightarrow\quad t_j(v)=t_j(v').                         \qquad (5)
```

Write the raw assignment as $v$. Select any subset $S$ of coordinates. Use code $`E(v)=(v,\bar v_S)`$ and denote an arbitrary input by $`(x,z)`$. The lengths are

```math
D=2^j+(2^j-1)(2m^2+2m),\qquad N=D+|S|\le2D.                       \qquad (6)
```

Here $x$ and $z$ are independent inputs. Encoding from scratch would cost $`|S|`$ unary NOTs by direct wiring. The [prefix obstruction](lift.md#when-can-this-extension-absorb-a-fall) also prices any cheaper joint encoder.

**Admissibility.** An increasing extension exists exactly when $S$ contains every coordinate on which a single increase can lower $`f_j`$. Necessity compares the two encoded points. For sufficiency, comparable codewords have equal selected bits. Change the other bits one by one, so the prescribed values are ordered. Take the upward closure of the prescribed ones.

In this example the mandatory bits are every $X,Y$ cell, every $Z$ bit at heights at least two, and the left leaf of every bottom node. To see the first claim take a permutation through the cell on both boards and the left child odd. Deleting the cell in either board loses coverage, giving length zero. For $Z$ take $Y$ full, $X$ empty and a valid selection through the specified bit, with the right child odd. Removing the bit gives the even middle length. At the bottom use a left exposure to vary the left leaf. Each witness reaches the root by fixing exposures on its path. Odd child lengths exist by following left exposures. Conversely, at height one $Z$ and the right leaf can only increase the even answer, since at $`a=1`$ that answer is $`s\lor(q\land r)`$ for right leaf $r$, and at $`a=0`$ they do not matter. Above a bottom node the answer either ignores it or copies it. Hence these optional bits exhaust the exceptions.

## Least and greatest answers

Call $00$ in a selected pair a hole and $11$ a collision. Let $C$ assert no holes and $K$ assert at least one collision. Both are positive with $`O(N)`$ gates. On unselected coordinates take $`z_i=0`$ for formulas below.

* The least extension $L$ accepts iff there is an accepting codeword below. Such preimages exist exactly at $C$ and then form the interval $`[\ell,x]`$, where $`\ell_i=\neg z_i`$ on $S$ and zero elsewhere.
* The greatest extension $U$ accepts iff every codeword above accepts. When $K$ holds there are none. Otherwise their preimages form $`[x,\bar z]`$ with the convention above.

Both are increasing and agree on the code by admissibility. For the least extension use

```math
L=C\land\bigvee_{i=0}^{2^{j-1}}
     \big([t_j(\ell)\le 2i]\land[t_j(x)\ge 2i]\big).                \qquad (7)
```

An even length anywhere in the box implies the test. If both endpoints are odd, (5) makes their lengths equal and rules out the test. Otherwise an endpoint is a witness. Gaps in attainable lengths cause no problem. The lower-end comparisons are positive in $z$ by De Morgan duality applied to $`[t_j\ge 2i+1]`$, with constants on the other coordinates. Use one original and one dual copy of the shared history DAG plus $`O(N+2^j)`$ positive gates. Direct threshold tables suffice in $`O(2^j m^4+j2^j)`$ gates for one copy, including all omitted-column tests.

For integer $`d\ge0`$, let $`B_d`$ require **at most** $d$ holes in each $Y$ and separately in each $Z$ at every node, counting selected positions only. Every $X$ and leaf is unrestricted. This is positive by counting occupied positions with binary threshold tables. Define

```math
U_d=B_d\land U.                                                    \qquad (8)
```

This is the greatest increasing extension required to be zero outside $`B_d`$. It still agrees on every codeword. For $`d\ge m^2`$ it is $U$.

## Cost of bounded uncertainty

Put $`D_{\ast}=\min(d,m)`$. For fixed integer $`c\ge0`$ and sufficiently large $`D_{\ast}`$ the comparison is

```math
2^{\Omega_c(D_{\ast})}\ \le\ S_{j+c}(U_d)\ \le\ S_0(U_d)
\ \le\ N^{O(1)}2^{O(D_{\ast})}.                                       \qquad (9)
```

The upper bound holds also for small $d$. The lower bound uses CF below. On the history scales with $`m/\log N\to\infty`$, polynomial size at **any** allowance at most $`j+c`$ is equivalent to $`d=O(\log N)`$ and hence to polynomial positive size. For unbounded $`D_{\ast}/\log N`$ the lower bound exceeds every fixed power on a subsequence, eventually so if this ratio tends to infinity. For the extension itself $N$ means (6), without padding. One may instead use a larger padded length throughout with the same growth condition on $m$.

### A positive test for every completion of a certificate

We adapt the [omission parities in (18)](https://github.com/amcnamara/research-complexity/blob/9a18bec14fa6f67ee951975481b8163a06088827/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-distance/price.md#few-holes-without-identifying-an-absent-bit). Suppose a block of $b$ pairs has no collisions and at most $d$ holes. A supplied positive circuit $P$ agrees with a desired test on complete orientations. Other data inputs stay fixed. We need the AND over **all** completions, without detecting holes by negation.

For $`k=\min(d,b)\ge1`$ choose $`O(e^k k\log(b+1))`$ colorings by $k$ colors such that some coloring is injective on each set of at most $k$ positions. A random coloring succeeds on a given $k$-set with probability $`k!/k^k\ge e^{-k}`$. Take a union bound and extend smaller sets to size $k$. Hardwire the resulting list. For $`k=0`$ use $P$ directly.

For each coloring require at most one hole per color by positive occupancy tests. For every prescribed parity vector $`\sigma\in\{0,1\}^k`$ keep all present ports. Add port $v$ at $i$ if one can pick a present port at every **other** position of the same color with parity $`\sigma_{\mathrm{color}(i)}\oplus v`$. Compute even and odd possibilities with positive AND and OR, using prefix and suffix tables. Take the AND of $P$ on these augmented words over the parity vectors, gated by the occupancy test. OR over colorings.

In a class with a hole only that hole can gain a port and it gains exactly one. In a full class additions can only enlarge the input. Thus every trial contains a genuine completion, sufficient when every completion passes. Conversely, for each passing coloring and each completion, choosing that completion's parities gives the **exact** completed word. This tests every rejection as well. The construction costs $`O(e^k k\log(b+1)2^k(b+|P|+1))`$ gates for $`k\ge1`$, where $`|P|`$ counts gates. This is the same parity device as the earlier comparison. Its use here concerns a universal quantifier over certificate choices.

### Applying it at a switch

On a collision-free input consider the box $`[x,\bar z]`$. A subscript “min” or “max” means the corresponding endpoint on the indicated coordinates. Comparisons using complements at the maximum below are implemented by **dual** positive gates.

1. Let $A_L$ mean no left exposure is possible. For every completion of $Y$, test that it fails to be a permutation contained in $`X_{\max}`$. On a complete orientation this is positive in the two ports of $Y$ and $`z_X`$ by testing wrong row or column counts or an edge marked absent. Apply the parity construction. At $`d\ge m`$ use a second bound. An edge $`(i,l)`$ is available if both $X,Y$ allow it and no other edge in row $i$ is forced in $Y$. A perfect matching of these available edges is exactly a possible certificate, even when two forced entries make a row unusable. Edge **unavailability** is positive. Dualize the matching table that adds one row at a time, tracking the subset of used columns. This takes $`O(m2^m+m^3)`$ positive gates.
2. At heights above one let $A_R$ mean no right exposure is possible. Either $`a(Y_{\max})=0`$, or every completion of $Z$ fails to give a valid Hall selection at $`X_{\min}`$. The first test is dual positive and the second uses the parity construction on at most $2m$ positions. Complete orientations supply both signs for the selection tests, and forbidden edges use only positive $X$. At these heights all $Z$ bits are selected.
3. At the bottom with leaves $l,r$ set $`T=a\lor(p\land l)`$ and $`H=s\lor(q\land r)`$. Use the following positive test, with one copy of each guard where needed.

```math
Q_1=\neg T(\bar z)\ \lor\big(H(x)\land(A_L\lor z_l)\big).          \qquad (10)
```

If $a$ is impossible then length one is possible precisely when $T$ holds at the maximum. In that case $T$ requires a left exposure with $l$ set, making the second disjunct false. If $a$ is possible, the first disjunct is false. To avoid length one on that side one needs $H$ at the minimum since $a$ uses only $Y$ and $H$ uses no $Y$. The other side must lack a left exposure with $l$ set. This proves (10), including optional positions at the bottom.

4. At higher nodes use

```math
Q_h=(A_L\lor Q_{h-1}^{L})\land(A_R\lor Q_{h-1}^{R}).             \qquad (11)
```

An odd length is possible exactly when one exposure and the corresponding odd child are both possible. The guard and child variables are disjoint. At the root compute $`B_d\land(K\lor Q_j)`$. This handles every off-code input, including arbitrary collisions. All tables are shared on a DAG. Summing over fewer than $`2^j`$ nodes and using $`\min(d,2m)\le2D_{\ast}`$ proves the positive upper bound in (9).

**A second totalization.** Even if one also requires agreement with the least extension on **every** complete input, use $`V_d=B_d\land Q_j`$ without the collision override. It agrees with $`U_d`$ on every collision-free input. On a complete input admitting a yes codeword below, positivity gives one. If all codewords below reject, (5) fixes a single odd length on their box. Above height one all resolutions therefore expose the same child with all odd resolutions. A forced exposure fixes its certificate exactly by the weight constraint on $Y$ or $Z$. Its corresponding impossibility test is false, even in the presence of other collisions. For left exposure $`X_{\min}`$ in this **lower** box contains the permutation, and for right exposure $`X_{\max}`$ still obeys the Hall restriction. At height one the first disjunct of (10) is false since $T$ holds even at the bottom of this lower box. If $a$ can fire, $H$ fails at the top by rejection there. Otherwise the left exposure and $l$ are forced. In each case (10) or (11) gives zero. Here $T$ ignores all unselected coordinates, so the convention on $z$ is harmless. This proves agreement with $L$ on complete inputs. The lower bound next uses only collision-free inputs, hence also applies to $`V_d`$.

## A restriction surviving arbitrary redesign

Choose $k$ disjoint diagonal squares of side $b$ in each bottom board, $`kb\le m`$. Use the same nonempty graph $G$ on each, with $`k|E(G)|\le d`$. There are $`t=2^{j-1}`$ bottom nodes. All settings below are constants and projections, with **no** input complement computed in the restriction.

* At every bottom node fix $l$ and all $Z$ bits high. This forces $s$, so only the left exposure can give length one. In $Y$ leave just the host edges in the $k$ squares as holes, fix a diagonal permutation on the spare rows, and fix all other cells to zero. In $X$ set the lower input to zero and the negative ports on host edges to independent deletion bits. Use zero on the other negative ports. These settings are available for every admissible $S$. The upper box permits exactly the undeleted host edges there. Consequently avoidance of an odd length is the OR of $k$ disjoint copies of $`g(w)=\neg\mathrm{PM}(G\setminus w)`$.
* At each higher node leave $X$ entirely open, fix $Z$ to a selection of $u$ rows and $`u-1`$ columns, and take $Y$ a fixed permutation plus **one** optional extra edge. Both exposures are possible. Use that permutation in $X$ with the extra edge absent for the left, or empty $X$ with the extra edge present for the right. Only one $Y$ hole and no $Z$ holes are needed. The children are independent, so (11) now gives AND.

The restriction of (8) is therefore AND of $t$ ORs of $k$ copies of $g$. The same restriction is forced on **any** extension agreeing on the tested partial assignments. Only the holes on $Y$ and $Z$ count towards the cap. All inputs have $`B_d=1`$ and $`K=0`$.

### Why both multiplicities count

Here is the rank argument, a specialization of [Fathi, Lemma 8 and Theorem 9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=9). Assume $g$ rejects zero and accepts the top, and its positive size exceeds $P$. A circuit of size at most $P$ with $r$ NOTs gives an increasing rank $R$ in $`[0,2^r-1]`$ by the word of inputs to NOTs. For every $v$ the odd cut $`[2R+f\ge2v+1]`$ has positive size at most $P$ by the [reverse sweep](lift.md#when-can-this-extension-absorb-a-fall), freezing **all** NOTs. Here $f$ is the restricted answer.

Hold all but one row accepted and vary that row, whose answer is OR. If all its yes words have rank at least $v$, some no word has rank at least $`v+k`$. Start at all blocks low. On the first block all yes inputs reach cut $`2v+1`$. It must accept some no input as well, or it computes $g$. Freeze such a no input, raising the rank to at least $`v+1`$. All subsequent variations in the next low block preserve that lower bound. Repeat with the next threshold. This proves the row claim.

Start every row at the top. Settle each row in turn at a yes input of minimum rank, leaving the others accepted. Its starting rank dominates every rank on the row by monotonicity, so the row claim forces a drop of at least $k$. Thus

```math
2^r-1\ge tk.                                                       \qquad (12)
```

Take $`r=j+c`$ and $`k=2^{c+1}`$, so (12) fails by one. No assumption was made on how the redesigned circuit computes its first guard, later guards or intermediate answers.

**CF input for (9).** Use [Cslib Frontier, degreeThree_lower_bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L94-L107), public formal source of 25 December 2026. See the [input audit](https://github.com/amcnamara/research-complexity/blob/e4cbf6daf035dc1fe02eab1f8f1c13c889b3ba4a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/audit.md) and [target build](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md). For every sufficiently large side $b$ some degree-at-most-three bipartite host requires $`2^{\Omega(b)}`$ monotone size for deciding perfect matching on all its subgraphs, counting input nodes. The host must have a matching or the test is constant. A positive circuit for $g$ dualizes to one for matching on the available edges. Wiring to the all-pairs promise costs at most $`3b+2`$ additional nodes for inputs and constants. This preserves the exponential bound. No uniform host selection is needed. Take $`b=\lfloor D_{\ast} /(3k)\rfloor`$ and use (12). This proves the lower bound on one fixed function, since the selected hosts occur only in the restriction.

The restriction works also at a varying NOT allowance $r$. Take $`k=\max(1,2^{r-j+1})`$, so $`tk\ge 2^r`$. The host constant is absolute. Whenever $`D_{\ast}/k`$ is sufficiently large the bound is $`2^{\Omega(D_{\ast}/k)}`$. In particular if $`D_{\ast}/\log N\to\infty`$, polynomial size forces

```math
r\ge j-1+\log_2(D_{\ast}/\log N)-O(1).
```

The constant can depend on the polynomial degree. This is a necessary budget only. Changing $r$ by one changes $k$ by at most a factor of two, so the bound alone cannot certify superpolynomial growth from a polynomial starting size at the next budget.

**Without CF.** Take $G$ complete and $`b=\lfloor\min(m/k,\sqrt{d/k})\rfloor`$. The same proof with the [reviewed Hall inequality](https://github.com/amcnamara/research-complexity/blob/1f7b76a7351b3f6d2237da83da9786727c558f1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-hall/review.md) forces more than $`b^{\lfloor b^{1/16}\rfloor/200}`$ gates for sufficiently large $b$. This already excludes the unrestricted greatest extension at $`j+c`$ on the original scales where $`m^{1/16}(\log m)/\log N\to\infty`$. It leaves a gap for smaller caps.

## Checks

[Lean](Rails.lean) proves `evenBox`, `projection` and `children` on the supplied order and exposure hypotheses. `signed` checks the two inequalities in the [signed substitution test](result.md#signed-substitutions). `rowGap` and `andOfOr` prove the rank costs given monotonicity in the needed directions and failure of exact odd cuts on each block. All six used only subsets of `propext`, `Classical.choice` and `Quot.sound` on Lean 4.19.0. Gate implementation, the matching restrictions, coloring, the history induction and asymptotics remain hand arguments. I inspected the external statement and earlier build record without rebuilding CF.

[Finite checks](rails.py) verified 52,826 parity trials including 30,986 with extra ports. For $`m=u=2`$ they propagated all 531,441 switch boxes, distinguished 25 local states and tested 225 bottom combinations. The next four levels gave 17, 43, 107 and 259 summaries of endpoint and parity information. A separate side-five board with two side-two squares and a spare row gave 256 bottom tests and 65,536 combinations across an ancestor. These checks target the completion identities. They give no estimate of minimum gate count.

```sh
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-one-fall
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Rails.lean")
python3 -B "$d/rails.py"
```
