# The marked-tuple construction

**Confirmed under `chain`.** For the family in the question, the optimum fractional cover weight is $`w=K^6`$. The first separate optimum is $`\Theta(\sqrt w)`$, the second is exactly one bit, and the minimum larger chain message is $`\Theta(w^{2/3})`$. The lower bound below uses a different distribution on suppliers. On that distribution a short list for each column can use the entire observed tuple. It still misses too many of the requested positions.

**Scope.** I read the seven default pinned files of `sb-distinguish` with `git show` at `a47ffca4c18d68c417503767e23d35c703e4234e`. The verdict concerns the [specified family](https://github.com/amcnamara/research-complexity/blob/a47ffca4c18d68c417503767e23d35c703e4234e/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-distinguish/proof.md). The parent's other comparisons and any optimum universal upper bound remain outside review.

**Prior exposure.** Reused CHECK session. I reviewed the deterministic opening, public-coin table, fractional, noisy allocation, weighted, total-query and permutation statements, and saw related program and sprint records and searches. I knew the table prediction and matched-query methods. At freeze I did not recall a proof of this tuple construction. The conversion to short lists was in my frozen test. After reading the pin I developed the alternative count below to test the dependence across columns and the choice of a message after seeing all rows.

## Model, weight and separate costs

For powers of two $m$ growing sufficiently large, let

```math
K=2^m,\qquad t=K^3,\qquad s=t/m,\qquad n=K^5.
```

The supplier has $K$ sets $`S_j\subseteq[n]`$ of size $s$ and $t$ marked tuples, with repetitions allowed. Each mark meets each corresponding set in exactly one element. For an arbitrary observer tuple $G$, column $j$ and binary table $V$, a reader $`(j',i)`$ is legal precisely when $`j'=j`$ and $`i\in S_j\cap G_j`$. The answer is $`V_i`$ for a marked tuple and zero otherwise. The public tape follows a fixed input. Work and maps are free. Fixed binary lengths include all control. The first cut and chain require success at least $2/3$ on each legal input. The second cut is exact. At the first cut the decoder knows the observer and reader inputs. At the second the sender knows the supplier and observer inputs. In the chain the observer alone gets $`A(x)`$, then the reader gets only the observer's report, its own input and the shared tape. There are no other channels.

**Weight.** Use one rectangle per reader position. Conversely, choose independent uniform selections, extend each to a supplier by repeating a tuple of singletons, and pick a uniform one of the $Ks$ incident reader positions. If a rectangle inside $P$ has $v$ reader positions, every supplier in it must contain all $v$. Sampling without replacement within columns bounds its mass for $`v\ge1`$ by

```math
\frac{v}{Ks}\left(\frac{s}{n}\right)^v\le\frac{1}{Kn},
```

since $`s/n\le1/2`$ and $`v\le2^{v-1}`$. Integrating the fractional coverage constraints gives $`w=Kn=t^2`$.

**First cut.** Assign tuples independent uniform public labels in $`[4t]`$ and send the $4t$ occupied-bucket indicators. A mark always passes. On a fixed unmarked query the false positive probability is at most $1/4$. On a pass the decoder reads $`V_i`$. For the converse fix the selections and a common selected singleton in each column. Form $t+1$ distinct tuples by adjoining a different unselected element in column one to each. Use one as a filler. For a word of $t$ bits, mark the tuple for each one and pad with the filler to length $t$. Each bit can be tested at the same legal reader in column one with the all-ones table. The table estimate below gives a first length of at least $`t/(24\ln2)`$.

**Second cut and chain upper bound.** The second sender returns the bit at the unique intersection on a marked query and zero otherwise. The reader returns the message. Varying that bit at a fixed reader rules out zero length. For the chain, only the observer receives the first message. Include in it the bucket indicators and each sorted set, representing elements by their value minus one. This costs $`4t+Ks\log_2 n=4t+5Kt`$ bits. On a bucket hit with a unique intersection in the requested column, send the table bit at that position. Otherwise send zero. This uses one bit even on unmarked tuples with many legal readers. Only a false positive can cause error.

## Table prediction and the lower-bound test

For a uniform binary table and a fixed report strategy, let $`g_i`$ denote the mean sign of agreement with bit $i$, using signs $`+1,-1`$. For any fixed set of positions $H$ and any $q$-bit report,

```math
\sum_{i\in H}\left(\frac{g_i}{6}-\frac1{72}\right)\le q\ln2.
\qquad (1)
```

Indeed for each fixed candidate report its guesses are fixed. The agreement signs are independent and fair. The exponential of the corresponding sum of scores has mean at most one by $`\cosh(1/6)\le e^{1/72}`$. For the actual report bound the exponential by the sum over all $`2^q`$ reports, then apply Jensen. This also proves the first-cut estimate above. Fix a seed of average signed agreement at least $1/3$ on the uniform word and uniform requested bit and apply (1) on all $t$ positions.

Suppose a chain uses first and second lengths $p$ and $q$ with

```math
p\le 2^{-26}Kt,\qquad q\le Kt.
\qquad (2)
```

We test only marks. Pick a uniform original row and column and a fresh independent uniform table. Use the unique legal reader in that column. The supplier distribution is given below. This entire law precedes the public coins. Fix one seed with mean signed agreement at least $1/3$.

For each possible first message $u$, full tuple $G$ and column $j$, apply (1) to the second report and reader with this column. Extend unused protocol inputs arbitrarily. Take $`L_{u,j}(G)`$ to contain the positions in $`G_j`$ with $`g_i\ge1/6`$. Its size is at most $`72q\ln2\le C=72Kt`$. A hit means the unique intersection is in this list. Since the mean sign is at most one on hits and at most $1/6$ off them, the expected hit fraction on the original rows is at least $1/5$. Call a row successful for $u$ if at least $`r=K/16`$ columns hit. We will show that even after the supplier chooses the header the expected successful fraction is less than $`1/5-1/16`$.

## Two ways to insert a target

Use $`m\ge512`$ in the independent argument. Put $`d=n/4`$ and split the universe into an active half of size $2d$ and a reserved half. Define a joint one-row experiment independently in each column.

1. Draw a uniform $d$-element background $`Z_j`$ in the active half. Write $`D_j`$ for its active complement of size $d$.
2. Draw $s$ slot values $`X_{j,1},\ldots,X_{j,s}`$ independently and uniformly from $`D_j`$. Pad the distinct values to a set $`S_j`$ of size $s$ using the first available reserved positions.
3. Choose an independent uniform slot and insert its value $`I_j`$ into $`Z_j`$ to form $`G_j`$. This meets $`S_j`$ exactly at $`I_j`$ even if slot values repeat.

For the actual supplier, draw the whole array $X$ **once from its marginal** and draw $t$ independent rows given $X$, using the conditional law just defined. Given $X$, each background is uniform among $d$-sets avoiding the column's slot values. All compatible backgrounds have the same likelihood $`d^{-s}`$ for that ordered column of slots. Conversely, given a fresh row's backgrounds $Z$, all slots are independent uniforms on their respective $`D_j`$. Both directions refer to the same joint law. Every actual mark is legal for the same padded selections. The supplier sees only its stipulated input.

Write $`\rho(X,u)`$ for the probability of success on a fresh row conditional on the array and a fixed header. We bound

```math
\mathbb E_X\max_u\rho(X,u)\le 2^{-K/128}.
\qquad (3)
```

### First count in the full product

For fixed backgrounds $Z$ and header $u$, let $`E_u(Z)\subseteq\prod_j D_j`$ be the set of target vectors yielding a successful row. Its density in that product is $`\delta_u(Z)=|E_u(Z)|/d^K`$. This event is defined for every inserted symbol, using the analytical lists, even when the resulting query would be illegal.

Test that density by inserting independent uniform elements of $`D_j`$ in place of the slot values. Fix $X,u$ before drawing the backgrounds. In column $j$ the insertion falls in the slot support with probability at most $`s/d`$. Otherwise, conditional on the resulting component, the inserted symbol is uniform on its $d+1$ elements. Indeed any one can be removed to give a compatible background of the same likelihood. In the exceptional case the insertion is the only support element present.

Given the array and the **entire** observed tuple, the possible insertions factor by column. All lists are now fixed. For any prescribed $r$ columns, bound each hit probability by one in the exceptional case and by $`C/(d+1)`$ otherwise. The upper bounds depend only on the individual components, which are independent given $X,u$. Averaging and counting subsets gives

```math
\mathbb E_{Z\mid X}\delta_u(Z)
\le 2^K\left(\frac{s}{d}+\frac{C}{d+1}\right)^r
\le 2^K(2^9/K)^r\le2^{-3mK/64}.
\qquad (4)
```

Select a maximizing header $`u_*(X)`$ for (3) with fixed ties. Markov's inequality gives probability at most $`2^{-mK/64}`$ that $`\delta_{u_*}(Z)\gt2^{-mK/32}`$. This costs no union over headers, since (4) is uniform for each fixed array.

### Then count on the product of the sampled slots

Now fix only $Z$. For a fixed event $`E\subseteq\prod_j D_j`$ with density at most $`2^{-mK/32}`$, write $`F_X(E)`$ for the fraction of the $`s^K`$ slot vectors whose values belong to $E$. The coordinates of the event may depend arbitrarily on one another. We claim

```math
\Pr_{X\mid Z}[F_X(E)\ge2^{-K/64}]
\le 2^{-mH/128},\qquad L=s/2^{16},\quad H=KL.
\qquad (5)
```

Make $L$ independent draws of a uniform slot vector. Count as a repeat each use of a slot already drawn in its column. A repeat concerns the slot label, regardless of whether several slots have equal contents. Let $R$ be their number. For $`h=H/256`$, specifying $h$ repeat positions and a previous occurrence for each gives

```math
\Pr[R\ge h]\le\binom{H}{h}(L/s)^h
\le (2^{10-16})^h=2^{-3H/128}.
\qquad (6)
```

One may refer to the first use, which is outside the specified repeat positions. In (6) we use $`L/s=2^{-16}`$. The binomial estimate uses $`256e\lt2^{10}`$. The integer choices of $`L,h,r`$ are valid since $m$ is a sufficiently large power of two.

For every array in the event on the left of (5), the probability of all $L$ draws succeeding is at least $`2^{-H/64}`$. By (6), all succeed with $`R\lt h`$ with probability at least $`2^{-1-H/64}`$.

In the reverse count fix the drawn slot labels with $`R\lt h`$. Exactly $`H-R`$ distinct entries of the array have been visited. Record the $L$ successful vectors of values and the contents of all unvisited slots. These determine the whole array, including every repeat. Since all $`d^{Ks}`$ arrays are equally likely conditional on $Z$, the probability of all successes at these labels is at most

```math
\frac{|E|^L d^{Ks-H+R}}{d^{Ks}}
\le 2^{-mH/32+5mH/256}.
```

Comparing the two counts gives (5), since $`1+H/64\le mH/256`$. The fresh-row argument now pays for the number of headers. At fixed $Z$ take a union over those $u$ with small ambient density. By (2) its failure probability is at most

```math
2^{p-mH/128}\le2^{-Kt/2^{24}}.
```

Thus when the density in (4) is small for the maximizing header, (5) applies to it outside this exceptional event even though the maximizer depends on $X$. Combining with (4),

```math
\mathbb E_X\max_u\rho(X,u)
=\mathbb E_{X,Z}F_X(E_{u_*(X)}(Z))
\le 2^{-K/64}+2^{-mK/64}+2^{-Kt/2^{24}}
\le2^{-K/128}.
```

### Returning to the original marks

For fixed $X$ put $`\rho_*=\max_u\rho(X,u)`$ and let $`N_u`$ count successful rows among the $t$ original ones. For each fixed $u$ the rows are conditionally independent. Take $`a=(K/128)\ln2`$. Then

```math
\mathbb E[e^{a N_u}\mid X]
=(1+(e^a-1)\rho(X,u))^t\le\exp(t e^a\rho_*).
```

For the actual message $M$ chosen from the rows, $`e^{aN_M}\le\sum_u e^{aN_u}`$. Jensen conditional on $X$ and then (3) give

```math
a\,\mathbb E N_M\le p\ln2+t e^a\mathbb E\rho_*\le p\ln2+t.
```

A row outside the success event contributes fewer than $K/16$ hits. Thus the expected fraction of hits is bounded by

```math
\frac1{16}+\frac{\mathbb E N_M}{t}
\le\frac1{16}+\frac{128p}{Kt}+\frac{256}{K}
\lt\frac15.
```

This contradicts the table test. The construction and (2) therefore give optimal larger length $`\Theta(Kt)=\Theta(w^{2/3})`$. The protocol only has to answer one requested bit. Simultaneous hits enter solely in bounding the density of an analytical event.

## Check of the pinned argument

I also checked the parent's different distribution with uniform selections and half-universe backgrounds. Its equations (5)–(11) address three distinct conditioning steps.

* **Posterior.** Given the message and the outside columns of a fresh row, each compatible selection has the same likelihood for the inside backgrounds. Restricting and renormalizing the conditional law therefore gives (7). The target membership factor is joint. Multiplying its marginal probabilities would be unjustified.
* **Many heavy targets.** For (8)–(9), condition on the outside data and the backgrounds alone. The selections in the tested columns are then independent uniform sets in the corresponding complements. For a fixed hypothetical message and target vector the heavy sets are fixed. Union over both before revealing the real targets. The good event now depends only on the selections, backgrounds and outside data. Conditional on those and the message, the fresh targets still give independent uniform slots. The sequential product bound works because each next heavy predicate uses only earlier targets. With the parent's symbols, $`p\le\epsilon mrs/16`$ follows from $`r=K/16`$ and $`ms=t`$. The relaxed exponent per $rs$ in (9) is at most $`2-3\epsilon m/16`$. For $`\epsilon m\ge256`$ it is below $-14$.
* **Few heavy targets.** The successive test bounds the joint mass by the chain rule. The marginal test retains at least half the avoiding mass when the light targets are added. With the heavy locations and their symbols specified, the enlarged tuple fixes every list, including lists that use other columns. The remaining choices cost at most the product of their list sizes. The exponent in (11) satisfies $`3d-(r-d)/4\le-3r/64`$ in that proof's notation. The ratio of consecutive background counts is at most one. The unions over heavy sets and tested columns fit the claimed exponential rate for sufficiently large $m$.

In the transfer to actual marks, the parent applies its fresh estimate to the conditional message law given the selections. For each fixed low-success message the independent-row count precedes the union over messages. It never requires conditional independence of the original rows given their chosen message. I found no failed step. The threshold $`m\ge512`$ above applies to the alternative proof only.

## Reproduction and limits

* [Grid.lean](Grid.lean) proves the double count for an arbitrary event, including the unused-slot encoding, the power count for successful draws, the first-use bijection and the binomial bound on repeat patterns. Identify each $`D_j`$ separately with a common alphabet of size $d$.
* [Insertion.lean](Insertion.lean) bounds the sum of products of allowed insertion counts over entire observed tuples. The lists can depend on all coordinates. Use the support-hit views as the exceptional fibers and $`C/(d+1)`$ as the ordinary fraction.
* [Selection.lean](Selection.lean) proves the score bound, table-list capacity and first-cut indexing, and the transfer `empirical` for a message selected after observing all rows. At fixed array the compatible backgrounds and slot labels give a uniform finite row space. The encoding of the input law, the conditioning identities, fractional weight, protocols, numerical estimates and assembly are hand arguments.
* [audit.py](audit.py) checks all 4,096 reader sides at three columns with two of four symbols selected, giving maximum mass $1/12$. It tests all 256 events on three binary coordinates at 9,216 combinations of event and thresholds. A second test covers 32,400 equally likely pairs of backgrounds and slot arrays with two columns, six active and six reserved symbols. Each one-element list uses both observed components. Choosing between two rules after two rows gives a simultaneous-hit rate $`6155951/51840000`$. A fresh row with the best rule for the array gives $`1069/16200`$, and a fresh row with the rule chosen from the original rows gives $`192613781/3072000000`$. Thus even a best fresh rule can underestimate observed success. The finite examples test the counting steps outside the asymptotic regime.

I ran the pinned `replay.py` and both pinned Lean files directly from `git show`. The Python assertions passed, including the correlated posterior examples. The pinned `verify.sh` also retrieves `Choice.lean` and `Lists.lean` outside the source set, so I omitted those retrievals and builds. All five checked Lean files passed with Lean 4.19.0, trust zero and warnings fatal. Printed declarations used at most `propext`, `Classical.choice` and `Quot.sound`. The nine package revisions matched the local manifest, including Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

Replay the independent checks from the repository root with the built packages.

```sh
here=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-tuples
python3 -B "$here/audit.py"
pkgs="$HOME/Workspace/math/.lake/packages"
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
for f in Grid Insertion Selection; do
    "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" --trust=0 -j 2 -DwarningAsError=true "$here/$f.lean"
done
```

## Attribution and decision

These comparisons concern priority only. [Jain, v2 Theorems 5.1 and 5.2](https://arxiv.org/pdf/1010.0522v2#page=7) and the [journal manuscript, Theorem 1.1](https://www.comp.nus.edu.sg/~rahul/allfiles/sdpdt-cc.pdf#page=2) bound success on a product relation. Here we need a substantial fraction of list hits under a particular distribution, and the sender sees the original rows. [Pătraşcu, Theorem 4](https://arxiv.org/pdf/1010.3783v1#page=5) treats deciding lopsided set disjointness. All tested components here intersect. [Du, Mitzenmacher, Woodruff and Yang, Theorem 5.7](https://theoryofcomputing.org/articles/v019a010/v019a010.pdf#page=15) assumes a product input law across parties. In this test the queried tuple comes from the supplier's list.

Metadata and literature searches covered one-way direct products, lopsided intersection, list prediction and sampling product sets. The S2AG computer science v2 snapshot was dated 10 November 2026 with citing years from 2020, arXiv 316 changes through 25 December and July 2026 Crossref links. Local and DOI semantic vectors were stale. The S2AG citation counts were one and nine for `1010.0522` and `10.1145/2699432`, 32 each for `1010.3783` and `10.1137/09075336X`, and two, two and zero for `1905.07135`, `10.4230/LIPIcs.ICALP.2019.97` and `10.4086/toc.2023.v019a010`. The reference lookups returned no S2AG links for these identifiers. Coverage and version matching are incomplete. Priority is open.

**Handback.** Accept the stated weight and message costs for this family under the stated error quantifiers. Reassess if the pin, the observer's information or the order of randomization changes. The family does not identify the tight worst-case upper bound over other factored tasks.
