# A whole rectangle with independently selectable replies

ONLINE · Structural extension of the [SYNTH split construction](../tape-synth-split/split.md) at `4c6461f711cbfba32c0c569660e43146856f762e`

## Precisely which circuit information is preserved?

Set $`m=2^h`$, $`s=\lfloor m^\nu\rfloor`$, $`0\lt\nu\lt1`$ fixed rational, and $`L=s\log_2 s`$. Address order is increasing binary, the leading bit is $t$, and the remaining bits are $z$. Write $`c(f)`$ for the minimum number of gates at the indicated arity, with binary AND and OR and unary NOT, free inputs, constants, output choice and fan-out. Let $`Y_j(v)`$ denote the truth tables at arity $j$ of cost at most $v$. Write $A$ for the indicator of the genuine $`Y_h(s)`$. A split on a coordinate takes the two truth tables on the remaining bits in order. In particular the leading split gives two consecutive halves.

For all sufficiently large $h$, put $`D=1+b`$ as in [(4)](sweeps.md#query-format). In fact any positive integer $`D=o(s/h)`$ works here. There are two fixed tails $`R_h,S_h`$, each of length $`m/2-D`$, with the following property. For **every** Boolean table $`B_h(u,v)`$ on two $D$-bit addresses, one can change $A$ to a predicate $`P_m`$ with

```math
P_m(u R_h\,v S_h)=B_h(u,v)
\quad\text{for every }u,v .
\qquad (8)
```

Juxtaposition denotes concatenation. The entire displayed rectangle is originally **genuine YES**. The tails can be chosen before any of the prescribed replies. In particular addresses are literal prefixes, with no lookup to translate a payload to some favorable index.

The resulting predicate satisfies the following conditions.

* Its positive count is exactly $`|Y_h(s)|`$. On the leading split, for **each individual row** the number of positive entries with each exact opposite cost agrees with the genuine count. The same is true on every column. This includes both the row and column sums and the joint cost counts.
* On every one-coordinate split, any accepted word has both halves of cost at most $s$, and unequal halves have cost at most $`s-1`$ each. A duplicated half is accepted exactly when in $`Y_{h-1}(s)`$. Every pair with $`c(f)+c(g)+4\le s`$ is accepted. These are the restriction, diagonal and selector tests. The projected sets are precisely $`Y_{h-1}(s)`$ by duplication.
* One may first prescribe a protected set $E$ of at most $`m^a`$ words per leading row for fixed $`a\ge0`$. All replies there, including negative replies, are retained. Only $`4\cdot 2^{2D}`$ entries at most need change in the entire table.

The second bullet holds for the original catalogue by restricting a circuit, ignoring an unused variable, and selecting between two circuits. When the halves differ, the address bit is essential. At least one gate incident to it in a pruned nontrivial circuit can be eliminated on restriction. If the output is a wire, both costs after restriction are zero. We impose these tests using the **actual** smaller catalogues at threshold $s$, irrespective of how an oracle at the smaller length is defined. No agreement of all margins on other coordinates or realization by small circuits is claimed.

## Building a population of genuine tables

This proof uses the shared and private grids from [SYNTH](../tape-synth-split/split.md#packing-data-with-balanced-restrictions), with **constant** slack for rewriting prefixes. The aim here is to expose many prescribed addresses with the same two tails. There is no factorization norm calculation.

For reference the elementary circuit count gives

```math
\log_2 |Y_j(v)|\le(v+1)\log_2(j+v+2)+O(v+1).
\qquad (9)
```

After pruning, keep one incoming use of each non-output gate when walking from the output toward the inputs. The chosen uses form a rooted tree with two ordered slots at each gate. Slot patterns and gate types cost a constant per gate. Among $`2v`$ slots at size $v$, at most $`v+1`$ are left to name wires. Include smaller sizes and the case of wire outputs. Thus the log counts at budgets $s$ and $`\lfloor s/2\rfloor`$ and arities $h$ or $`h-1`$ are at most $`L+O(s)`$ and $`L/2+O(s)`$.

Use budgets $`T=\lfloor s/8\rfloor`$ and $`U=\lfloor 5s/12\rfloor`$. For either $`V=T,U`$, put $`l=\log_2 V`$ and

```math
r=2^{\lfloor l-3\log_2 l\rfloor},\qquad
g=\lfloor V/r\rfloor,\qquad
d=2\lfloor(l-9\log_2 l)/2\rfloor .
```

Use $`\log_2 r`$ row bits, and $`\lceil\log_2(gd)\rceil`$ column bits. Choose $`gd`$ column strings in complementary pairs and group them into $g$ groups of size $d$. On the $`r\times gd`$ grid choose arbitrary independent bits, setting everything else to zero. This gives $`rgd=V\log_2 s-o(L)`$ bits using $`\log_2 s+O(\log\log s)`$ coordinates. Indeed $`r=\Theta(V/l^3)`$, $`g=\Theta(l^3)`$ and $`rg=V-O(r)`$.

All row and selected column indicators use $`O(l(r+gd))=o(s)`$ gates. Preparing all subset indicators within groups takes at most $`gd2^d=o(s)`$ more OR gates. For each row OR the $g$ selected indicators and gate the result by the row. Finally OR over rows. This costs at most $`rg+r`$ more gates, for a total at most $`V+o(s)`$. If only half the rows are needed, the cost is at most $`V/2+o(s)`$.

Let $W$ and $P$ denote the numbers of data bits at budgets $T$ and $U$, respectively. Use the following three grids on $z$, leaving three spare coordinates. They fit since $`\log_2 s=\nu h+O(1)`$ and the number of column coordinates is $`O(\log h)`$. Coordinates may be reused across grids.

* One shared function $w$ uses $W$ bits. Supply its grid inputs by XORing each of its chosen coordinates with one extra nonspare coordinate. This map stays onto after fixing any one coordinate of $z$.
* Two private functions $p,q$ use $P$ bits each. Their column coordinate sets are disjoint. In each private grid mask the function to zero unless every coordinate outside its grid equals its first row bit. This includes the spare coordinates. Each private data bit now occurs at one physical address. Every coordinate bisects these addresses exactly, by row bit, complementary column choice, or equality to the first row bit. Fixing a noncolumn coordinate permits omission of half the rows in that grid, also when the coordinate is outside it. All masks and input XORs add $`O(h)=o(s)`$ gates.

Choose a triple $`\alpha=(w,p,q)`$ of independent uniform grid data. Its two leading halves are

```math
f_\alpha=w\oplus p,\qquad g_\alpha=w\oplus q .
```

Either half reveals all shared bits by setting two spare coordinates oppositely, then all its private bits by removing the shared function. After any single fixing within $z$, two spare coordinates remain for this argument, and the shared map still covers its grid. Hence on any coordinate split of the full word each half reveals exactly $`W+P`$ independent data bits. For a split in $z$ these are $W$ shared and half the private bits from each side. The opposite half has $P$ further independent bits conditional on the first. Thus

```math
W+P=(13/24+o(1))L,\qquad
W+2P=(23/24+o(1))L .
\qquad (10)
```

For a single triple the full word costs at most $`T+2U+o(s)=(23/24+o(1))s`$ by selecting the private branch and adding $w$ once. In particular there are at least $`2^{W+2P}`$ genuine words. This exact-size comparison **replaces** (1) of the sweep note. Eventually the genuine count far exceeds $`2^{m^\nu}`$.

## Simultaneous control of every address

Write $`f_\alpha[u]`$ and $`g_\alpha[v]`$ for the respective halves with their first $D$ bits overwritten. Arbitrary changes of at most $`2D`$ physical entries cost $`O(Dh)=o(s)`$ extra gates, by a disjunction of address indicators XORed into the old output. The same estimate holds on restrictions. Thus every matched pair $`(f_\alpha[u],g_\alpha[v])`$ stays genuinely positive.

For arbitrary triples $`\alpha,\beta`$ the mixed pair $`(f_\alpha[u],g_\beta[v])`$ passes all the individual restriction upper bounds. On the leading split its halves cost at most $`T+U+o(s)`$. On any other coordinate split a fixing saves half the row cost in at least one private grid, because the column sets are disjoint. Recompute the two shared functions separately and select between the resulting branches. This costs at most $`2T+3U/2+o(s)=(7/8+o(1))s`$ per restricted half. All these bounds are strictly below $s$ for large lengths.

The following estimates concern any **fixed** address pair. Replacing at most $j$ specified bits by constants can increase the largest point probability by at most $`2^j`$.

1. For a matched pair the chance that some coordinate has a restricted half of cost at most $`s/2`$ is at most $`2h\,2^{L/2+O(s)+2D-W-P}`$ by (9) and (10). The chance of some duplicated half is at most $`h\,2^{2D-P}`$ by conditioning on the original first half of that split. The transformed second half must then equal a specified word. Both probabilities are $`2^{-\Omega(L)}`$. Outside these events deleting the matched pair violates no selector or duplication condition.
2. For independent $`\alpha,\beta`$, the chance that a mixed pair is genuine YES is at most $`2^{L+O(s)+2D-2(W+P)}=2^{-\Omega(L)}`$. The original halves here are independent. A genuine NO with the stated restricted costs cannot be a duplicate on any coordinate, since ignoring that coordinate would certify it. Its insertion therefore respects the tests.
3. For a matched pair, condition on $w,p$ before overwriting. The column still has $P$ independent private bits. Thus the chance of hitting $E$ is at most $`m^a 2^{D-P}`$. For independent triples this bound also holds by conditioning on the row and the column's shared data.

Draw

```math
J=2^{2D}(s+1)^2+1
\qquad (11)
```

independent triples. There are $`2^{2D}`$ address pairs. Since $`\log_2 J=o(L)`$, a union bound over addresses, triples and ordered pairs of distinct sample indices still gives total failure probability $`2^{-\Omega(L)}`$. Fix a successful pool. For each address pair the genuine predicate on its $`J\times J`$ array is exactly an identity, with all entries outside $E$. In particular its rows and columns are distinct, since collapsing two would contradict opposite replies. All diagonal entries are deletable and all off-diagonal entries insertable under the specified coordinate tests.

## One template for all commands

Label each sampled triple at address $`(u,v)`$ by its ordered pair of actual restricted costs

```math
(c(f_\alpha[u]),c(g_\alpha[v])) .
```

There are at most $`(s+1)^2`$ labels at each address. If each triple had an address where its label was unique, assigning it that address and label would inject the pool into $`2^{2D}(s+1)^2`$ slots, contradicting (11). This argument is [checked in Lean](Blocks.lean) as `common_template`. Fix one triple $`\alpha`$ having a **distinct matching partner at every address**. The partners need not be the same. Use its two tails after dropping the $D$ prefix bits as $`R_h,S_h`$.

For any address with desired reply zero take its matching partner $`\beta`$. On the two rows belonging to $`\alpha,\beta`$ and two columns belonging to them, at this address, replace the two by two identity by the exchange matrix. This is the elementary [interchange of Ryser, §3](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/4BE766CCFDF1704C196AA182C0C5EC88/S0008414X00044734a.pdf/combinatorial_properties_of_matrices_of_zeros_and_ones.pdf). Each affected row trades one positive column for another of identical cost. The same holds for columns. Diagonal deletions and off-diagonal insertions are legal by the pool properties. Leave the address untouched for a one.

All four words in a switch have exactly the same ordered prefix pair. Distinct address pairs therefore give disjoint **entries**, even when they use the same row, column or partner. Every prescribed change is simultaneous and the margin equalities add. This proves (8) and the count and protection assertions. No matching partner or circuit description has to be written onto the work tape. Access to the two common tails is a separate issue.

## Finite checks

Run `python3 -B switches.py` in this directory. [The audit](switches.py) checks all ten coordinate splits of a 1,024-entry toy grid with eight shared and sixteen private labels. In every half it checks separate visibility of each shared label and exactly eight private labels, with complementary private sets. It exhausts 1,024 label assignments in a two-address case of `common_template`. Finally it programs all sixteen possible tables on two one-bit prefixes in a seventeen-template identity array. Four distinct partners are necessary in that example. The audit compares every cost-refined row and column count before and after each set of switches. These are synthetic labels, independent of the circuit count and asymptotic existence proof.
