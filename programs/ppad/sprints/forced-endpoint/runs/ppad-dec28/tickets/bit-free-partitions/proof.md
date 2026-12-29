# How much does decomposability cost for the answer itself?

**WIDTH · structure · candidate.** At fixed locality $`K\ge2`$, on $m$-bit vertices in the [explicit binary print](face.md#fields), the smallest exact DNNF separating the two promised colours has

```math
2^{\Theta_K(m)} = 2^{\Theta_K(N/\log N)}
```

physical gates. Even a free choice of output polarity by length leaves this bound unchanged. The same size bound holds even for [disjoint essential dependencies](reads.md#consequence-for-semantic-disjointness) at AND. The lower bound holds on a source-valid family with a linear-size ordinary formula at each fixed wiring, with all mixed outputs free. A single AND allowed to overlap its inputs suffices there. The family can include both colours with identical wiring, and has a uniform polynomial-size ordinary rule even when the wiring varies. This disproves the transfer **on subfamilies**. The [logical reach for full separators](#full-separators) is different.

**Prior implication.** The [published consequence without a common tree](https://github.com/amcnamara/research-complexity/blob/f90992fdf5beb8fc6144fab6c1637ee5170cade1/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-common-trees/fixed.md#a-consequence-without-a-common-tree) already gives the exponential DNNF lower bound for the positive output convention and a linear formula on its promised face. Together they already disprove the basic subfamily conversion. The additional tests here are a matching full upper bound, both output polarities and a mixed control on one cube, an exact threshold of one overlapping AND, the cost of providing extra physical copies, a bound for semantic disjointness, and quantitative read constraints on ordinary circuits. The graph-CNF lower bound is established prior work.

## Rules and costs

A DNNF is an acyclic Boolean circuit of constants, literals, OR and AND. At each AND the variable sets of its input subcircuits are pairwise disjoint. A variable is a physical position of the whole print, however many literal nodes read it. Every gate can be reused at arbitrary fan-out. There is no common tree, no determinism condition at OR, no smoothness requirement and no bound on the number or choice of partitions. Gates can be redesigned from scratch by length, with arbitrary nonuniform constants independent of the observed print. Count physical nodes including leaves. With binary fan-in, wires add at most a factor two. With unbounded fan-in, removing duplicate incoming wires and then binarizing costs $`O(L^2)`$ nodes from $L$ nodes and preserves decomposability. This loss leaves the exponent order unchanged.

The output is one exact bit, with no random coins. Mixed prints may each be answered independently, as may all other prints outside the tested promise. No hidden feature of the print is available for free. Complementing a single final output is allowed in the lower bound. Allowing **internal** NOT and imposing disjointness only at explicit AND gates would instead permit a linear simulation of ordinary binary circuits. Replace each AND by an OR of negated inputs followed by NOT, retaining the original DAG sharing. This convention would leave no constrained gates.

## Two paths are enough

Take a sufficiently large multiple $n$ of 24. Use one path on the sites in order $`1,\ldots,n`$ and a second visiting the sites in some other order, again alternating odd and even sites. Keep the $`l=2(n-1)`$ pair records even when edges repeat. The underlying simple graph is bipartite with maximum degree four. The orders can be chosen so that **every** partition with at least $`n/3`$ sites on each side has a crossing matching of size at least $`n/128`$.

For a proof, a binary membership sequence with at most $`n/64`$ transitions along one path has at most

```math
T=2\sum_{j\le n/64}\binom{n-1}{j}
\le 2\cdot 64^{n/64}(1+1/64)^n
\lt 2^{1+n/8}
```

possibilities. For each such balanced cut of the first path, the numbers $u,v$ of odd and even sites on its first side differ by at most $`1+n/64`$, by counting runs. Both belong to $`[n/8,3n/8]`$ for large $n$. Choose the second order by permuting independently within the parity classes. For that cut all $`\binom{n/2}{u}\binom{n/2}{v}\ge 4^{n/4}=2^{n/2}`$ sequences with those parity counts are equally likely. Here $`\binom{a}{b}\ge(a/b)^b`$ follows from the product, and we used symmetry and unimodality. The probability of any balanced cut with few transitions on both paths is at most $`T^2 2^{-n/2}\lt1`$. On a path with more than $`n/64`$ transitions take the larger parity class of crossing edge indices. These are disjoint.

Fix a successful order independently of all data. Randomness proves existence only. The [two-edge template](face.md#complete-graph) now has $`m=5n-1`$. Its data positions occur once each. The graph edges are encoded by **constant names** of inputs of predecessor checks. They charge $`O(n\log n)`$ bits including all other records. One can extend to all large $m$ by taking the largest such $n$ that fits, allowing also for any extra names at higher locality. Pad with registers whose two outputs are constantly zero and reprint fixed indices. The incident vertices have all padding zero.

## A bound per physical wire

First pin the colour entries to $`(0,1,0)`$, or to $`(1,0,1)`$ if the output is complemented. Pin all remaining positions except the $n$ data bits to their template constants. Every completion now has to compute the same independent-set test $I$ at its uncomplemented gate. Substituting constants cannot create an overlap. There is no identification of variables, substitution of joint functions or use of answers on mixed prints. In the following argument the restricted circuit can even be **any** binary negation normal form computing $I$.

Let $`\mu`$ be uniform on independent sets. In any nonempty rectangle contained in $`I^{-1}(1)`$ on any balanced partition, one endpoint of each crossing edge is zero throughout. Otherwise the row with one endpoint occupied and the column with the other occupied give a forbidden pair. The matching gives at least $`n/128`$ distinct forced zeros. Given any previously forced zeros, the next distinct site is occupied with probability at least $`1/17`$. Map independent sets omitting it to those containing it by clearing all its neighbours and inserting it. This respects earlier zeros and has at most $`2^4`$ preimages per image. Thus the rectangle has measure at most

```math
(16/17)^{n/128}=2^{-\alpha n},\qquad
\alpha=\log_2(17/16)/128.
\qquad (1)
```

An accepting trace chooses one true child at each OR and takes both at each AND, unfolding occurrences only for the definition. A gate's scope is the set of variables in its whole subcircuit. The root scope is full since every site has a neighbour. From the root follow the chosen OR child or an AND child of larger scope, fixing ties. Stop at the first wire from a parent of scope larger than $`2n/3`$ to a child $g$ of scope at most $`2n/3`$. We orient wires toward the inputs. Such a step exists. There is a balanced side $B$ fixed by the physical wire.

* Take the scope of $g$ if it has size at least $`n/3`$. This always holds after an AND since the parent scope is the union.
* After an OR that skips below this size, fill up to $`n/3`$ with a fixed choice of variables from the parent scope. The outside trace for this step has no contribution from the other OR child.

Count the distinct sites $H$ of $B$ read by literals in the chosen trace **outside that occurrence** of $g$. Write $`h=|H|`$. For each fixed wire, set $H$ and assignment on $H$, one sound rectangle suffices for **all** hits of this kind, over all paths to the wire. Use the rows satisfying $g$ with those pinned values and the columns of the hits. Combining any such row with a column preserves $g$ and every outside literal of the column's witnessing trace. This proves acceptance by rebuilding the trace above $g$. If the same physical gate occurred again outside, that occurrence is among the outside tests. The [formal splice](Splice.lean) handles different surrounding contexts.

Consequently for a circuit with $W$ physical wires and $`0\le t\le n`$,

```math
\mu\{\text{some accepting trace stops with }h\le t\}
\ \le\ W\,2^{-\alpha n}\sum_{j=0}^{t} 2^j\binom{n}{j}.
\qquad (2)
```

The union counts each **wire** once per set and assignment. There is no multiplicative cost for the number of traces reaching that wire. For a DNNF, $`h=0`$ since all outside literals lie in AND siblings disjoint from the descending scope, including the parent scope at a skipped OR. Thus $`W\ge2^{\alpha n}`$. The rectangle bound itself permits overlapping covers with a new balanced partition at each rectangle. It uses Boolean soundness of the rectangles, with no cancellation.

For $`t\ge1`$ the sum is at most $`(2en/t)^t`$ by weighting the binomial expansion with $`t/n`$. For any sufficiently small fixed $`\delta\gt0`$, setting $`t=\lfloor\delta n\rfloor`$ still gives an exponentially small right side when $`W=2^{o(n)}`$. Hence outside reads of linearly many distinct sites in $B$ occur on **every** accepting trace for all but an exponentially small fraction of independent sets. This holds even after an arbitrary ordinary bounded fan-in redesign expressed in negation normal form. Producing both polarities at each gate by De Morgan costs only a constant factor for a fixed binary basis. The read statement concerns that representation. The inside is a syntactic scope, possibly padded at an OR. For an actual read on both sides see [the further test](reads.md).

## Exactly what overlap buys

For the fixed pair of paths a single path test has a linear DNNF. At each position remember whether the preceding bit was one. Branch on the current bit and refer to the appropriate suffix gate or reject two consecutive ones. Each literal combines with a suffix on disjoint inputs. Reuse the two states per position. The AND of the two path tests gives $I$. Its complement has a linear DNF of offending pairs. Combining them with $a,b$ as in the [ordinary rule](face.md#the-cheap-rule) uses **one** AND with overlapping inputs in the entire circuit. On the original print the minimum number of such exceptional gates for polynomial size is therefore one.

Now suppose the input is enlarged by literal copies or complemented copies of some data sites, valid on the corresponding diagonal. If $d$ different sites occur more than once, fix all copies consistently at each of their $`2^d`$ possible patterns. Combine the resulting DNNFs by an OR of conjunctions with the appropriate patterns on the original $d$ bits. Those tests use positions disjoint from the remaining subcircuits. This gives a DNNF on the original bits of cost $`O(2^d(L+d+1))`$ for binary size $L$ on the enlarged input, regardless of the number of copies of each site. Thus $`d=o(n)`$ still costs exponential size. Conversely **one extra copy of each site** suffices for this fixed-wiring example. Use different banks in the two path tests. This explains why substituting equal variables into a DNNF without charging their occurrences could destroy the bound. Reusing a physical input gate grants no second bank.

Advice fixed by length can specify the graph, layout and polarity in advance. Even specifying the entire redesign for that graph is harmless to (2). A free data-dependent feature such as $I$ would bypass the lower bound. With no graph advice, allow all alternating path orders in the family. There is a uniform polynomial-size ordinary formula on the complete print. Each check record identifies its two sites. For each name, disjoin over the $n$ possible site indices the conjunction of the index test and the corresponding data entry. Use the resulting two values per check in the ordinary rule. This costs $`O(n^2\log n)`$ binary formula size even duplicating the independent-set test. The records are in fixed blocks of known lengths. For example use the unpadded $`m=5n-1`$ lengths and set a constant output at unused lengths. This gives a total polynomial-time constructible family with arbitrary behaviour on other inputs. The lower bound on this larger domain follows by pinning one successful order. No efficient procedure to find that order is assumed.

## Full separators

Every full separator restricts to the tested promise. In the other direction an upper bound on the minimum DNNF size for the **full** promise follows by considering existence of a red endpoint. For fixed red $v$ and proposed words $`u=S(v),w=P(v)`$, require the two word equalities defining $u,w$ and exactly one of $`P(u)=v`$, $`S(w)=v`$. Choose which equality holds and a failing coordinate for the other. At fixed choices all remaining conditions separate by output record. Group every constraint on the same record before taking the AND. A record has $`O_K(\log m)`$ bits, so a disjunction of its acceptable full patterns costs $`m^{O_K(1)}`$. Different records have disjoint names **as printed positions** even if the vertex indices they encode coincide. OR over $`O(m2^{3m})`$ choices. The resulting cost is $`2^{O_K(m)}`$, with either behaviour allowed outside the promise. This is an existence bound for representations. In particular it bounds the *minimum* over completions, while (1) and (2) lower-bound every completion.

For this fixed locality the consequent of “polynomial ordinary full separator implies polynomial DNNF full separator” is false. Thus that implication on the full domain is logically equivalent to excluding the ordinary full separator itself. The same logic applies with a uniform ordinary antecedent. The cheap formula above is only for a subfamily. It refutes any conversion valid for all such restrictions, even if the conversion can change every mixed answer and every gate. It supplies no ordinary upper bound on the full domain. Conversely the exponential DNNF cost alone gives no unrestricted time or size lower bound. Even the necessary overlap in (2) is available in small formulas.

The [earlier signed many-cut result](https://github.com/amcnamara/research-complexity/blob/0ecec05b37f139c0727e3e8fd01835c9406f0509/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-many-cuts/proof.md) priced an auxiliary probability law on labels of one graph. Its colour was a single entry. This argument changes the family and measures the decision across prints. It allows any number of cuts for exact Boolean gates. It makes no extension to signed cancellation, error in the answer, or approximation of that law. See [checks and sources](checks.md) for prior statements and verification.
