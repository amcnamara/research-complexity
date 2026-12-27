# A genuine cover gap, a matched control and a check on small weights

The [upper bound](proof.md) is sharp in $b$ at any fixed $`0\lt\delta\lt1`$. We give two tasks with identical alphabets, identical complete legal domain and identical separate optima $`0,b`$. At $`p=\lfloor\delta w\rfloor`$ the exact private report costs are $`\Theta(b^2)`$ and $b$. The integral cover number divided by fractional weight tends to infinity. One can take the weight arbitrarily large relative to $b$.

## Incidence and covers

Use integers $`d\ge3`$, $`t\ge1`$, and $`n=2^{8d}`$. The supplier holds $`x\in[n]^t`$. Every question contains a row $`u\in[t]`$ and a $d$-subset $`S\subset[n]`$. The incidence is $`x_u\notin S`$. Every such question occurs. Additional fields below make copies with identical incidence. For the minimum fractional weight $w$ and integer count $m$,

```math
td\le w\le4td,\qquad
m\ge t\log_2\binom nd\ge td\log_2(n/d). \qquad (1)
```

Visit rows in order. In each row take the values $`j=2,\ldots,d+1`$ in turn with all other rows fixed at one. For the supplier with value $j$ ask about this row using a set containing $`1,\ldots,j-1`$ and avoiding $j$, filling to size $d$. This gives a triangular list of length $td$, charged by disjoint rectangle weights.

For each row select a random subset $B$ of the symbols, including each independently with probability $`1/(d+1)`$. The rectangle uses $`x_u\in B`$ and questions in that row whose $S$ misses $B$. A legal pair belongs with probability
$`(d+1)^{-1}(d/(d+1))^d`$. Scaling this finite distribution by its reciprocal gives a fractional cover of the row of weight at most $`\mathrm e(d+1)\le4d`$. Sum over rows.

For each tuple $`(S_1,\ldots,S_t)`$ choose a question per row with the indicated exclusion set. The union of their supplier supports is $`[n]^t\setminus\prod_u S_u`$. All $`\big(\binom nd\big)^t`$ such unions differ, since projection of the nonempty product recovers each set. Each union is a union of some of the $m$ rectangle left sides. This proves the integer lower bound. The last inequality in (1) follows by the product formula for binomial coefficients.

## Two outputs on exactly the same domain

Take $`b=24d`$, $`M=n^2`$, and a family $`\mathcal V\subseteq[M]^n`$ of $`N=n^{d+1}`$ tables, any two agreeing on at most $d$ positions. Such a family follows by the [earlier distance packing](https://github.com/amcnamara/research-complexity/blob/334664b7673381040ed5daff4fd39aa21c23e341/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-cover/proof.md#tables-and-separate-codes). For a maximal family, every word agrees with a member on at least $`d+1`$ positions. Counting choices of those positions covers at most $`\binom n{d+1}M^{n-d-1}`$ words per member. Thus at least $`M^{d+1}/\binom n{d+1}\ge N`$ members exist. Keep $N$.

The observer holds the row $u$ and one of two tags with a payload. The reader question has its own row, exclusion set, tag and question field. Define $Q$ to require matching rows and tags, with the following additional rule.

* **Table tag.** The payload is $`V\in\mathcal V`$ and the question field is $`G\in\mathcal V`$. Require $`V=G`$ or that $V$ and $G$ differ everywhere outside $S$. In the hard task answer $`[V=G]`$. In the control answer zero.
* **Index tag.** The payload is any $b$-bit string and the question field is a bit position. Allow all such choices and ask for that bit in both tasks.

Legality is exactly $`P\land Q`$. The observer and reader together know all required answers. On the table tag the separate label can name $`(x_u,V_{x_u})`$ in $`\log_2(nM)=b`$ bits. The reader compares the transmitted value with $G$ there. On the index tag send the string itself. The control needs only the latter field, using an arbitrary label on table inputs. The tag is already in the question, so the same alphabet serves both tags. At a fixed supplier, row and legal exclusion set, all $`2^b`$ strings are distinguished by index questions. Thus the separate label optimum is exactly $b$ in both tasks, as is the control report cost for any first budget.

## Exact private cost for the table task

For any first map at $`p=\lfloor\delta w\rfloor`$, a largest class has size at least

```math
n^t2^{-p}\ge 2^{4dt}\gt d^t.
```

Its projection on some row contains more than $d$ symbols. For any two different tables $V,G$ choose an exclusion set $S$ of size $d$ containing every agreement. On this row a supplier of the class lies outside $S$. The question naming $G$ distinguishes the two table inputs in this same class. This works for every pair, hence the report needs at least $`\log_2 N=8d(d+1)`$ bits under **every** first map.

Sending the table index on the table tag and the string padded to that length on the index tag achieves equality. No row or tag field is needed. At the larger first budget $`\lfloor\delta m\rfloor`$ the supplier can eventually send the entire word, since (1) exceeds its $`8dt`$-bit cost by a factor tending to infinity. Then the optimum is $b$.

This changes the parameter balance of [the earlier family](https://github.com/amcnamara/research-complexity/blob/334664b7673381040ed5daff4fd39aa21c23e341/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-cover/proof.md). The first message is charged at a fixed fraction of the actual weight, the row count is free, and the index tag fixes the separate optima exactly. For arbitrary sufficiently large $b$ one can take $`d=\lfloor b/24\rfloor`$ and pad the separate table labels to $b$ bits, using the given $b$ for the index tag. The table cost still dominates.

## Small exact instance

[checks.py](checks.py) uses one row, $`n=7`$, $`d=2`$, $`M=7`$ and all $`7^3`$ polynomials of degree at most two evaluated at the seven residues modulo seven. Two distinct words agree at most twice, also checked by enumeration. Now $`b=\lceil\log_2 49\rceil=6`$ and the index tag uses all 64 strings.

There are 105 incident pairs before copies. A rectangle with $j$ suppliers covers at most $`j\binom{7-j}2\le20`$ of them. Fix one copy per question for this count. The 21 choices of a two-element supplier side with questions excluding neither element, weighted $`1/4`$ each, cover every pair to weight one. Thus $`w=21/4`$. The 21 column supports are an antichain, so the corresponding subcollections of any covering rectangles must form an antichain as well. Six rectangles allow at most $`\binom63=20`$ incomparable subcollections. Indeed a uniformly ordered chain of subsets hits a fixed size-$j$ set with probability $`1/\binom6j`$ and can hit at most one antichain member. Seven singleton rectangles suffice. Hence $`m=7`$.

At $`\delta=1/3`$ the first budget is one bit. Every largest class has at least four symbols. The preceding argument gives the exact hard and control report lengths **nine and six**. The replay checks all 128 first maps, 7,507,584 table-pair separations, 5,870,445 legal table triples and 40,320 legal index triples.

## Why tiny weights need a different argument

Take even $`n\ge4`$, suppliers and questions in $`[n]`$, and incidence $`x\ne z`$. Use every balanced cut $`B\times B^c`$ with weight $`1/\binom{n-2}{n/2-1}`$. Each edge is covered exactly once in weight. Total weight $`4(1-1/n)`$ is optimal since a rectangle covers at most $`n^2/4`$ pairs. The distinct rows require at least $`\log_2 n`$ integral rectangles.

Give the first supplier probability $`1/2`$ and spread the rest uniformly. The simultaneous miss condition of [the main proof](proof.md#1-live-weight) holds at every price at most $`1/2`$. A single question uses weight $`2(1-1/n)`$ and is missed with probability at most $`1/2`$, and two different questions cannot both be missed. Give only the first supplier label one, and all others label zero. Permit just question one, using the identity predicate there. The exact two-position vote list has one copy of each label and needs repair. Its exceptional question uses $`\binom{n-1}{n/2}`$ distinct rectangle left sides, despite live weight less than two. At $`n=16`$ the count is 6,435 and the single weight is $`1/3432`$.

This is a local test of the inference from weight to count. The general construction may use its bounded-weight shortcut here. The answer on the displayed promise is constant, so the example gives no communication lower bound. The replay also checks the two weighted intersection estimates on 7,680 small cases and the two-list decoder on 31,322 required answers. In 4,608 of those answers choosing the first constant rectangle mask alone would be wrong.
