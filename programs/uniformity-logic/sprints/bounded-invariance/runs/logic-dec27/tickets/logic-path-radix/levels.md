# Reading one digit per start in any fixed base

Fix an integer $`r\ge2`$. Use ordinary $`\mathrm{FO}^2`$ with equality, adjacency $E$ of one labelled simple graph and the singleton $F$ naming the actual start. For a graph of size $`n\ge1`$ write $b$ for the number of true starts. Qualification requires $`\min(b,n-b)\ge\lceil\log_r(n+1)\rceil`$, so in particular

```math
n+1\le r^b. \qquad (1)
```

The [binary prefix proof](../logic-synth-minority/prefix.md) at `f38bdbf0abce50027f38075eff4eb6259878de41` uses one edge to supply one bit per passing selector. Simply relaxing the threshold breaks its proof. For example, [its graph control](../logic-synth-minority/graphs.py) with just one level and the grid checks on has $`n=511`$ and $`b=8`$ because the selector fails. It passes the base-four threshold of five. We need to force more vertices per passing selector.

## Positions and prices

Put $`\ell=\lceil\log_2 r\rceil`$ and $`h=\ell+2`$. A digit uses $\ell$ channels. The first channel is the selector itself. The others are private neighbors, one in each of $`\ell-1`$ separate roles. Altogether the following $h$ roles are used once per level.

| Role | Purpose |
|---|---|
| $I$ | Selector, also channel zero |
| $M$ | Level marker |
| $R$ | Order column |
| $`Q_p`$ for $`1\le p\lt\ell`$ | Channel $p$ |

Set $`C=(r-1)r^{d-1}`$, where $`d\ge3`$ is a fixed overhead chosen below. Use $C$ further roles for words. There are two main roles $`A,B`$, full copy roles including $`S,H,V`$, and exactly $h$ copy roles $`D_1,\ldots,D_h`$ omitting the zero word. Take $`C\ge h+5`$. A word means a string of digits in order of selectors, least significant first. On a vertex in any word role the digit at a selector will be a binary code in the range $`0,\ldots,r-1`$.

Allow one tag from a finite set for each role. The selectors carry an axis, $X$ or $Y$. The roles $`A,S,H,V`$ carry tiles. Other roles each have one dummy tag. Let $`q\ge2`$ bound the number of tags per role, known before choosing $d$. The layout reserves **exactly** $`r^d-1`$ further vertices, of which exactly $d$ are true starts. Neither tags nor roles are new predicates.

## Reading the same layout from every start

Use the guide arms of [the balance construction](../logic-symmetry-balance/stars.md#one-partition-on-the-whole-graph) at `2504539b0fd5839747ceb0fd45f75c076a105dd6` and binary codes as in the prefix proof. Choose $d$ by increasing search from three. Put

```math
p_*=\lceil\log_2(q(C+h)+r^d)\rceil,\quad
g=1+p_*,\quad L=g+3,\quad s=1+\sum_{j=3}^{g+4}j .
```

Require $`C\ge h+5`$ and $`s\le r^d-1`$. Search terminates since $s$ grows quadratically in $d$ for fixed $`r,q`$. Also $`g\ge d`$. One center and otherwise disjoint paths from it of lengths $`3,\ldots,L+1`$ account for $s$ vertices. The first steps of the first $g$ paths are attachment sites. Every vertex outside these arms and center is joined to the first site. Its optional adjacencies to the remaining $`p_*`$ sites encode a role and tag, or a distinct filler code. Require one vertex for each of $`r^d-1-s`$ filler codes, and no unlisted codes. The formula for $`p_*`$ pays for them all. Require $I$ nonempty. Check all structural edges, forbid all other attachments, and keep edges between data vertices free except for the tests below. Choose the first steps of the first $d$ arms for the bonus starts.

Here and below $`N_U(x)=\exists y\,(E(x,y)\land U(y))`$ for a unary formula $U$. One can also require adjacency to **every** member of $U$ by $`\forall y\,(U(y)\to E(x,y))`$. The formula for $`U(y)`$ may rebind $x$ in its own scope. A singleton test is nonemptiness together with $`\forall x\forall y\,((U(x)\land U(y))\to x=y)`$. These conventions use only $`x,y`$, including when the unary formulas have complicated definitions.

Parse starting at $F$. Use successive unions with the neighbor set to form balls, and differences to form distance layers. Require coverage by radius $`2L+1`$ and a singleton last nonempty layer. From this point take the singleton at distance $`L+1`$ as center if it is a singleton, otherwise require the singleton at distance $L$ as center. From that center identify the unique vertex at each prescribed depth with no neighbor in the next layer. Follow its unique inward neighbors back to the center. Check disjointness apart from the center, all prescribed and forbidden adjacencies on these slots, and the stated data conditions, including distance two from the center. All iterations and last-layer choices are finite fixed expansions.

One passing parse exhibits the specified layout. All data are two steps from the center. No arm interior at depth at least two has an external attachment. Outside the longest guide the unique farthest point is its tip. At depth $`i\ge1`$ on the longest guide, the shorter guide tip at distance $`i+L`$ beats the longest tip at distance $`L+1-i`$ and every other vertex. The center is alone at distance $`L+1`$ from the longer tip. From the shorter tip it is alone at distance $L$, with several first steps at distance $`L+1`$. Only arms reach depths at least three from the center, so the reconstruction is unique. Thus the **same** roles, tags and fixed slots are recovered at all starts. If there is no passing parse, all starts are false. Otherwise exactly the bonus positions and the selectors passing their own tests are true. A selector need never test whether another selector passes.

## Tests at one selector

Let $i$ be the singleton $F$ at a selector. Everything relative to $i$ below is a unary formula or a closed test using that predicate.

1. The set $`P_i`$ of adjacent columns must be nonempty and strictly comparable by inclusion to every other selector's column set. This defines earlier and later selectors relative to $i$. For instance a row is earlier if it has no neighbor in $`R\setminus P_i`$ and misses some member of $`P_i`$.
2. Require a unique neighbor $`u_i`$ in $M$ and one in each $`Q_p`$. Each such neighbor must have $i$ as its only selector neighbor. Words adjacent to $`u_i`$ are **at** $i$. Require every word there to have no other marker. Words are **below** $i$ if they have a marker adjacent to an earlier selector, and **at or above** $i$ if they have one adjacent to $i$ or to a later selector. These tests give the true comparisons on words at passing selectors when $i$ also passes.
3. Use $`U_0=F`$ and $`U_p=Q_p\cap N_F`$ for $`p\gt0`$. At a word $x$, channel $p$ has value one exactly on $`N_{U_p}(x)`$. For each $`z\lt r`$, let $`T_z`$ be the conjunction of these tests or their negations according to the $\ell$ bits of $z$. Require every word to satisfy one of these $r$ predicates, rejecting unused codes. For example the second bit in base four uses just

```math
\exists y\,\big(E(x,y)\land Q_1(y)\land
       \exists x\,(F(x)\land E(y,x))\big).
```

4. For every digit $z$ require a $B$ at $i$ of digit $z$, and for **every** $A$ below $i$ require a neighbor among those $B$ vertices. Every $B$ at $i$ needs an $A$ neighbor at $i$. On every $`A,B`$ edge with $A$ at or above $i$, require equal digits at $i$. For example a forbidden unequal pair can be tested by nonemptiness of the intersection of $A$, the at-or-above predicate, $`T_z`$ and $`N_{B\cap T_{z'}}`$ for $`z\ne z'`$.
5. Each $A$ at $i$ needs a same-level neighbor in every full copy role. If it has any neighbor in $I$ or any $`Q_p`$, it also needs one in each $`D_j`$. On **all** edges from $A$ to copy roles require equal digits at $i$. Require equal tile tags on edges from $A$ to $`S,H,V`$.

All the cases over channels, digits, roles and tags are finite. We may add any further selector tests, such as the grid conditions. The following argument counts only selectors passing the entire conjunction.

## Counting through failures

Order the $m$ passing selectors by their strictly nested column sets, skipping all others. There are at least $m$ selectors and at least $m$ columns since the sets are nonempty. There are at least $m$ private positions in $M$ and in **each** $`Q_p`$. This costs at least $`hm+e`$ vertices in the structural roles where $`e=|I|-m`$.

At passing level $j$ both $A$ and $B$ contain all $`r^j`$ prefixes on the first $j$ passing selectors. The first level has all digits on $B$, and copies them back to $A$. For the induction step, each preceding prefix at the last passing $A$ level is below the current selector, even across failures. It has a $B$ extension at the new level with every possible final digit. Every preceding passing selector checks its digit across that edge since its $A$ endpoint was at or above that selector. The same-level edge back to $A$ preserves all $j$ digits. Distinct words cannot use the same vertex. The private markers keep different passing levels disjoint.

Each full copy role also needs $`r^j`$ distinct positions. Each of the $h$ sparse roles needs at least $`r^j-1`$ since any positive digit has a one on some channel. Additional edges can only increase the applicable copy requirements. Therefore

```math
\begin{aligned}
n&\ge r^d-1+hm+e+\sum_{j=1}^m(Cr^j-h)\\[0pt]
 &= r^{d+m}-1+e .
\end{aligned}\qquad (2)
```

The identity follows from $`Cr^j=r^{d+j}-r^{d+j-1}`$. As $`b=d+m`$, (1) forces $`e=0`$ and equality in every lower bound. This excludes $`m=0`$ by nonemptiness of $I$. All selectors pass, each private role is exhausted by its owners, every word belongs to a passing level, and every required prefix and role has exactly one representative there. This also excludes a stray high-channel neighbor at an all-zero $A$ if it would require an extra sparse copy. At equality the false side suffices since $`r^b-1\ge2b`$ for $`b\ge3`$.

Conversely, for any $`m\ge1`$ before additional tests, assign the first $j$ columns to selector $j$, give it private neighbors and include exactly the indicated prefix vertices at its marker. Encode every digit by its channel incidences, with zeros after the prefix. Connect each $B$ to its own $A$ and to the $A$ of every shorter nonempty prefix. Connect each copy to its own $A$, with matching tags. This realizes (2) with $`e=0`$ on a simple graph. Any bijection to the physical labels works.

For $`r=4`$ one private channel suffices and $`h=4`$. For $`r=2`$ there are no private channels, $`h=3`$, and the counts specialize to the binary proof. For nonpowers of two the digit test in step 3 matters even though all required valid digits have witnesses.

## Formal check

From `lean/` run

```sh
~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 ../programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-radix/Levels.lean
```

[Levels.lean](Levels.lean) generalizes [the binary induction](../logic-synth-minority/Prefixes.lean) using quotient and remainder for the last digit. It assumes the stated extension and back-copy properties. It proves prefix coverage, (2)'s population identity with $`D=d-1`$, saturation for arbitrary surplus and the false-side inequality. Lean 4.19.0 reports `propext` and `Quot.sound` for `population` and `bothSigns`, also `Classical.choice` for `covers` and `saturation`. The graph interpretation and formula semantics are hand arguments.
