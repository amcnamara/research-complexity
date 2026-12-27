# One charge per list and the remaining cost of a common product

**RANDOM · [saving](../../../../../../OBLIGATIONS.md) · candidate.** The list prices can be charged once for arbitrary $t$. Only the common product price retains a linear factor $t$. A second bound removes $t$ entirely at normalized exponent $`4/3`$. The requested exponent one for arbitrary prescribed lists on total bits remains open. The two probability estimates in the assignment cannot settle it on their own.

## Decision for the exact total bit

Let $h$ be nonconstant and increasing on $m$ raw inputs. Use exact nonuniform circuits with one output. Binary AND, binary OR and unary NOT cost one each, including input negations. Constants, inputs, wires, depth and fan-out are free. Put $`M=S_0(h)`$, $`a=S_1(h)+1`$ for the positive size and the one-NOT size plus one, and $`d=m+1`$.

Prescribe $`t\ge1`$ lists of positive tests with nonnegative weights. For each list $i$ require weighted winner-minus-loser gap $`g_i\ge1`$ on every minimal winner versus maximal loser. Let $`B_i`$ count weight accepting just the loser. Charge each test $P$ at $`a+S_0(P)`$ per unit and denote the total in list $i$ by $`T_i`$. For $`b\ge1`$ set $`T=(1+b)\sum_i T_i`$. Let $R$ be the largest minimum positive gate count for separating the two sides of a product satisfying $`B_i\gt b g_i`$ throughout for every $i$, taking zero for no nonempty product. Each separator may use new gates and any original input.

The [previous estimate (6)](https://github.com/amcnamara/research-complexity/blob/48d53f07b999a61fd8c664b6237402c3bf741ce0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-common-box/proof.md#statement) had a factor $`t^6`$ on $`T+R`$. The [new combination (2)](bound.md#model-and-estimate) and [elimination (20)](power.md#the-price-inequality-for-actual-lists) give

```math
M\le O(d^{11})(T+tR),\qquad
\frac{M}{a}\le O(d^{11})\left(\frac{T+R}{a}\right)^{4/3}.
```

The first bound can replace $t$ by the [fractional cover budget (1)](bound.md#model-and-estimate) with a separate budget at each input. It implies the desired linear estimate for polynomially bounded cover budget or $`R\le T/t`$, even for superpolynomial $t$. If $`M/T`$ grows faster than every polynomial, one product eventually costs at least $`\Omega(M/(d^{11}t))`$ by the first estimate. The same product satisfies [the lower bound (23)](power.md#the-price-inequality-for-actual-lists), which is independent of $t$. In particular it costs more than $`\sqrt{aM}`$ by a superpolynomial factor in that regime.

**How the charge changes.** On a small hard set peel large outgoing neighborhoods one list at a time after preparing the shared gates. Discard high-degree losers with a clause per loser. When a loser has at most one neighbor among a set of winners, [query (4)](bound.md#separating-with-bounded-degree-on-just-one-side) uses a raw differing bit to reject it. Binning and repeated coloring make this rule sufficient with a number of products linear in the degree up to length factors. The queries need correctness only on products avoiding every exceptional edge. Combining the resulting estimate with the [earlier single-list lower bound](https://github.com/amcnamara/research-complexity/blob/a33ddcf932b8f380013be616967ee01561fd107b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-reverse/rank.md#model-and-estimate) eliminates $t$.

## Why the two probability estimates stop short

On the [source-charged tag promise](tags.md), the [matching test](graphs.md) preserves the two inequalities [previously numbered (13) and (14)](https://github.com/amcnamara/research-complexity/blob/48d53f07b999a61fd8c664b6237402c3bf741ce0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-common-box/distribution.md#rare-exceptions-for-every-list), the hard distributions, a free ordering wire per graph and cheap positive corrections at every center. At the reference list budget it leaves products costing only $`M/t`$ up to polynomial length factors. A second choice of the number of matchings [rules out every fixed exponent below four thirds](power.md#a-sharp-exponent-for-the-graph-argument) from these properties. The diverging sequence uses the [dense matching input and interval deduction](https://github.com/amcnamara/research-complexity/blob/a33ddcf932b8f380013be616967ee01561fd107b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-reverse/tags.md#a-sequence-on-which-the-losses-diverge).

**The same graphs are too expensive to realize.** Real lists provide [one small circuit comparing two words](comparison.md), accepting all exceptions and rejecting every reversed pair. On this tag promise it forces [a bound within every remaining block](tags.md#the-result-for-actual-lists) after a small deletion of tags. Whenever the exception union depends only on the two tags, the desired linear bound follows there. Covering the matchings by any real lists requires [price at least of order the base positive size up to length factors](graphs.md#the-cost-of-actually-causing-these-exceptions). The graph experiment is therefore a limitation on a proof method. It gives no counterexample for actual lists or full total functions.

## Fixed scope and next decision

The two displayed upper bounds hold also on arbitrary promised sets at their own separator price and any fixed $`a\ge1`$. Only the complete extremal sets imply correctness everywhere without a separate extension. The lists precede product selection. After seeing a product, a new choice can target a winner there with its minterm. Adding weight $`W_i/b`$ to this minterm in one list of mass $`W_i`$ raises the gap at that winner by $`W_i/b`$, preserves every other unit gap, and leaves $`B_i\le W_i`$ there. This defeats strictness at cost at most $`(a+m)W_i/b`$. The construction changes the family.

**Next test.** For actual comparisons (6), test whether price can be retained after removing the individual exceptional pairs scattered within surviving blocks. The existing bound controls the mass inside every block. A positive answer needs an eligible product of high separator price despite that residual incidence. An adverse example must supply the lists giving those incidences at the charged price. A graph satisfying the two mass bounds is insufficient.

[Sources and reproduction](checks.md) and [the additional Lean check](power.md#formal-scope) separate the hand proof, formal coverage and experiments. Priority and independent mathematical review are open. No general deletion or penalty comparison follows.
