# Removing positions that cannot change in the middle

The loss of randomized map-bit depth goes beyond the particular clock wiring. The following condition uses only the two sets of essential dependencies at each output. It allows arbitrary binary tables on distinct named coordinates within a record, with at most two listed uses per name across the maps. Nonessential arguments still count toward the budget. Keep public arities and ordered tables and the source conventions of the [forced endpoint problem](../../../../../../CONTROL.md).

Let $`F_i`$ and $`G_i`$ be the essential input sets of the successor and predecessor outputs at index $i$. Start with $`U_0`$ equal to all positions and set

```math
U_{d+1}=\{i:F_i\cap U_d\ne\varnothing,\ G_i\cap U_d\ne\varnothing\}.
```

These sets decrease by monotonicity. Only $`U_1`$ is immediate from the tables. The test below **pays** for determining all later sets. Take any integer $`r\ge1`$ and any bound $`|U_r|\le u`$. Write $`\ell=\lceil\log_2(m+1)\rceil`$. For $`0\lt\varepsilon\le1/3`$, $`A=\log_2(1/\varepsilon)`$ and at most $R$ seeds, the worst-case map-bit depth for the source sink, hence also for a common colour, is at most

```math
O\!\left(\min\left\{m\ell,\ mr+u\ell+\frac{m\ell}{1+\varepsilon R}+A\right\}\right).
```

No bound on path length is assumed. The first term is the deterministic distinguishing list. With unlimited randomness drop the fraction. This is a model of query cost with free computation and no claims about time or space on the printed input.

## How to test one hidden name

Discard ignored slots for the purpose of evaluating a record. A single essential name can be tested for membership in any set by one probe on its indicator, decoding the copy or its negation. For two essential names use the following preliminary experiment separately for each such record.

1. Partition all positions into two parts by independent fair bits. Query the record on the four assignments constant on each part.
2. Accept if the resulting table in the two part variables depends on both. This holds exactly when the names are separated, so the chance is $1/2$ each trial. Otherwise try again.

Upon success, label the two inputs by part. The four replies give the complete ordered function in these labels. To test the first name for membership in an arbitrary set, fix the entire other part to a value witnessing essential dependence on the first variable. Supply the set indicator on the first part. Decode the bit by the known table. The same rule with the parts interchanged tests the other name. These labels need no relation to the printed order. The procedure requires no hidden name to generate its mask.

There are at most $m$ two-essential records. Cap the number of trials **in total** at $T$ and return arbitrarily on exhaustion. For $`T\ge36m`$ the [fair-trial bound](bits.md#upper-bound-including-full-search) gives failure at most $`2^{-T/4}`$ on each fixed input. As literal fresh randomness one may use $`T\ell`$ bits. Form the part bit as the parity of the selected digits of the name using an independent uniform $\ell$-bit selector per trial. For distinct names, toggling any selector bit on which the names differ reverses separation. Thus the trials remain conditionally fair. No joint independence across the positions in a partition is needed.

To reduce randomness use $R$ independently sampled sequences of selectors. The [same counting argument](bits.md#one-finite-random-setup-shared-across-all-records) works with $`2^{2m(6+2\ell)}`$ in place of the number of clock descriptions. Specifically take $`j=\lfloor\varepsilon R\rfloor+1`$ and require

```math
T\ge36m,\qquad jT/4\gt 2m(6+2\ell)+j\log_2(eR/j).
```

Thus $`T=O(m+A+m\ell/(1+\varepsilon R))`$ suffices, since $`R/j\le1/\varepsilon`$ and $`j\ge(1+\varepsilon R)/2`$. Some public list of $`RT\ell`$ bits works for **all** valid descriptions. The list can be chosen by finite search. Only a single uniform seed is drawn at runtime. Budget $4T$ probes before the deterministic part of the argument. There is no extra failure event for a dynamically chosen set or a later probe.

## The middle of the path lies in one face

Write $`v_0,\ldots,v_L`$ for the source path. Whenever $`d\le a,b\le L-d`$ and $`v_a,v_b`$ differ at $i$, then $`i\in U_d`$. This holds at $d=0$. To go from $d$ to $d+1$, the two preceding words must differ in an essential input of $`S_i`$, and the two following words in an essential input of $`P_i`$. Apply the hypothesis at depth $d$ separately to these two pairs. Both requirements are needed. This is [`trimmed`](Peeling.lean).

Determine $`U_1,\ldots,U_r`$ with at most $2mr$ membership probes by testing all essential names at each step. Observe the path from zero up to time $r$, stopping if continuation fails. A direct edge test at $x$ reads $S(x)$ and $P(S(x))$, costing at most $2m$ probes. At time $r$, work on the face of words that agree with $`v_r`$ outside $`U_r`$.

* Determine exactly which outputs have an essential name in $`U_r`$ by at most $2m$ further probes. There are at most $2u$ such outputs by joint use. Find all their essential names by their $\ell$ digits, spending at most $`4u\ell`$ probes. Observe both maps at $`v_r`$. Each remaining output is constant on this face and now known there.
* As long as the current word and proposed successor are in the face, the recorded information determines the entire mutuality test. A rejected proposal gives the sink at the current word. If a proposal leaves the face, read its predecessor directly to test the edge. A failed test again gives the sink.
* On a successful exit to $`v_t`$, we have $`t\gt L-r`$. Indeed $`t\ge r`$ and if $`t\le L-r`$, both $r$ and $t$ are in the interval of the lemma. The exit contradicts that lemma. This implication also handles paths shorter than $2r$. Thus at most $r$ direct edge tests remain, including the final failure. For a valid source, the path has no repetitions. No length oracle is used.

This proves the bound and recovers a full answer. The argument does not use uniqueness for the upper bound. The resource count includes all preparation that inspects the current input and includes failures. A prescribed probe cap can be enforced by halting with an arbitrary answer when exceeded off the stated domain.

## A sharp class with two rounds of deletion

For all large widths consider the **entire** class under the extra condition $`|U_2|\le m/\ell`$. With exactly one nonzero endpoint the optimal depth for the bit and for full search is

```math
\Theta\!\left(\min\left\{m\ell,\ m+\frac{m\ell}{1+\varepsilon R}+A\right\}\right).
```

At zero error it is $`\Theta(m\ell)`$. The same holds if inputs with multiple agreeing answers are also admitted. The [clock lower bounds](bits.md#lower-bounds) apply because $`|U_2|\le C+H+1`$ there. Indeed all zero positions and guard copies have left at step one. Each inactive data row and each ordinary guard then lacks a successor input in $`U_1`$. Only clock positions, the live triangle and possibly one guard remain. Since $`C+H+1=O((\log m)^3)`$, the examples fit after padding. Their deterministic depth, finite-support and error lower bounds hold on this class too. The [upper bound above](#how-to-test-one-hidden-name) with $r=2$ matches all of them.

The printed cost on the two-deletion class can still be $`\Theta(m\ell)`$ with constant error, even at joint use one. In the [aligned unary examples](../bit-bounded-unary/costs.md#printed-names) at `731db365827c149f2fdf31544c79d83bf3826cdd` one must check the deletion hypothesis separately.
Every index there has a constant successor or a constant predecessor, hence even $`U_1`$ is empty. The [one-position distribution](decision.md#the-full-class-and-path-length) inside that family gives the lower bound.

## A separate whole observation bound

At $r=2$, a whole observation returns both maps at any one word. Even without the use bound, at error $`0\lt\varepsilon\le1/3`$ with unlimited coins the bit and full search have cost

```math
O\!\left(\min\{\ell,\ \log_2((u+1)/\varepsilon)\}\right).
```

To find $`U_2`$ sample a uniform word and resample its bits in the public set $`U_1`$ independently. Observe both words. A change in a record certifies an essential input in $`U_1`$. If one exists, the chance of detection is at least $1/4$. With one input resampled, at least half the settings of the other input make the first essential and a fair resampling flips that bit with probability $1/2$. With two resampled, any nonconstant two-input table has output probability between $1/4$ and $3/4$, giving change probability at least $3/8$. Retain each position once **both** of its outputs have been certified, possibly on different trials. No false positive is possible. A union bound over just the $2u$ outputs needed at true survivors gives failure at most $`2u(3/4)^q`$ for $q$ independent trials. These cost $2q$ whole probes and at most $2mq$ fresh bits in total, with the same words shared across all positions.

After the first two edges, learn both maps on the resulting face by a deterministic distinguishing list on at most $u$ free bits. This takes $`O(1+\log_2(u+1))`$ whole probes, including when $u=0$. The exit rule costs only a constant number more. This proves the bound by taking $`q=\lceil\log_{4/3}(2(u+1)/\varepsilon)\rceil`$ or using the exact unrestricted list. On the clock family this gives $`O(\log(k+1))`$ for full search at constant error. The [constant whole bound for colour](whole.md) uses more structure.

## What a maximal lower bound would require

At fixed error with unlimited randomness, a family with $`|U_r|=o(m)`$ uniformly at some $`r=o(\ell)`$ has $`o(m\ell)`$ adaptive cost. More quantitatively, a worst-case lower bound $`\delta m\ell`$ for a fixed $`\delta\gt0`$ requires instances with $`|U_{\lfloor c\ell\rfloor}|\ge cm`$ for some fixed $`c\gt0`$ and all sufficiently large widths with that lower bound. Otherwise choose $c$ small enough compared to $\delta$ and the absolute constant of the upper bound.

On each such instance some $`d\lt\lfloor c\ell\rfloor`$ has $`|U_d\setminus U_{d+1}|=O(m/\ell)`$, by summing drops. The $`2|U_{d+1}|`$ outputs at the surviving positions each need at least one input from $`U_d`$. At most $`2|U_d|`$ such reads are available. Thus at most $`2|U_d\setminus U_{d+1}|`$ of those outputs can have two such inputs. Fixing positions outside $`U_d`$ makes all the other surviving outputs constant or unary. This identifies a necessary pattern. It neither rules out a dense set of surviving positions nor supplies the unknown wiring among them.

## A different small set

The [successor closure](relabel.md#a-separate-printed-bound-from-the-number-of-reachable-coordinates) need not agree with $`U_r`$. For a public bound $`1\le w\le m`$ on its size, replace $`mr+u\ell`$ in the map-bit upper bound by $`m\log_2(w+1)`$. After the same preliminary experiment, test the first $`p=\lceil\log_2 w\rceil`$ digits of all essential names, costing at most $2mp$. Process each included index once, testing each essential name with the same prefix for **equality** to that index. A singleton membership test costs one probe, so at most $`2w2^{\ell-p}=O(m)`$ further probes suffice by joint use. This identifies the entire closure by including every successor output with a hit. Read the essential names of the successor rows there and of the predecessor rows with hits by their digits. There are at most $3w$ rows. This takes $`O(w\ell)=O(m\log_2(w+1))`$ probes by concavity of $`\log_2(1+x)`$. The recorded information suffices by the closure argument.

This bound counts one *map output* per equality test after the experiment. A direct test in the print may inspect every remaining digit. This is why the printed estimate uses a different prefix length.
