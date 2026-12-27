# Verification and receiving record

These are author checks. [CHECK's review](https://github.com/amcnamara/research-complexity/blob/b3c8fa95c74fdef8fd069aaaa712569ae5ebe260/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-bases/review.md) confirms the **earlier** two inequalities for the fixed matrix. The [shared prefix price](price.md), [public restriction](dense.md), [short relation construction](local.md), [exchange](exchanges.md) and [removal](remove.md) deductions here require their own review.

## Reproduction

From the checkout root run

```sh
ticket=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-basis-gap
python3 -B "$ticket/replay.py"
python3 -B "$ticket/prefixes.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$ticket/Prefixes.lean")
node graph/github_math.cjs "$ticket"/*.md
```

* [replay.py](replay.py) checks 24 swaps in the two-private-bit example with one retained sum column. All 29,212 binary kernels on the seven positions are considered. Of 66 preserving the bases, two reject both circuits at full threshold, and both agree with the unrestricted two-column test after substitution. The tag example checks 144 private deletions on fundamental circuits. In the actual sparse graph at index eight, $`M=992`$, the source has columns $`(e_1,e_2,e_2,e_2)`$. Of 256 tags, 96 are onto on the negative relations. The script follows coefficients through all trees, checks the normal on every outside position, and checks the prescribed half of the common block in 192 positive cases and half the block in 288 nonzero negative relations.
* [prefixes.py](prefixes.py) enumerates 5,944 independent prefixes and 1,172 first failures in its small parameter range, with all completion rows for one representative of each of 24 dimension patterns. It checks 20,160 guard instances from four-column lists and separately tests rank counts including 15,997 positive guard indices and 13,060 nonpositive ones. It checks modifications on all subspaces of the three-dimensional binary space with a fixed nonzero target, 40,376 selector cases through 49 inputs, and 896 block literal checks. Under the **hypothetical** price $`B(P,g)=P^5`$, at $`P=2^{32},2^{64},2^{128},2^{256}`$ and $`g=\lceil\log_2\log_2 P\rceil`$ the rounded-up logarithms of (1) in [price.md](price.md#finite-budget) are respectively $`261,487,937,1835`$. The caps have logarithms $`256,512,1024,2048`$. These are finite arithmetic comparisons, with no assertion that the assumed circuits or specified graph exist at those four orders.
* [Prefixes.lean](Prefixes.lean), pinned Lean 4.19.0 with `Std.Tactic`, checks cumulative AND through the first failure, both branches of the nonconstant guard, correctness given a successful positive list or one failed variant per negative list at the indicated prefix, and the integer threshold gap. `#print axioms` reports `propext` and `Quot.sound` for `through_iff` and `vacuous`, with `Classical.choice` also for `dual_guard`, `trial_exact` and `threshold_gap`. This does not formalize the probabilities of obtaining those events, the linear algebra, the host, the graph substitution or the gate count.

## Separate uptake of the serial comparison

The [SYNTH translation](https://github.com/amcnamara/research-complexity/blob/0626987868d40e0a871bebfb91e6a13a032091fa/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-serial/transfer.md) gives $`m=2k-1`$ parallel producers from $k$ direct-predecessor serial NOTs for $`k\ge1`$. The [count identity](https://github.com/amcnamara/research-complexity/blob/16b1922af0091953e50aa68cc10e87c3a61b9a87/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-serial/margin.md#forward-implication-with-a-cut-for-every-count) survives incomparable transcripts. If $`r=\sum g_i=j`$, then $`[\sum_{h\ne i}g_h\ge j]=1-g_i`$ simultaneously, including the extreme counts. Substitution into the positive continuation gives $`F_j`$ correct at that count. Interleave

```math
 [r\ge j+1]\lor([r\ge j]\land F_j),\qquad [r\ge j+1]
```

starting at $`j=0`$ and ending with the first expression at $`j=m`$. These are precisely the $`4k-1`$ ordered thresholds of $`2r+F`$. The replay checks all 174,762 producer vectors for $`1\le k\le9`$ and both possible values of $F$. The deletion tables and continuations still cost gates, as priced in the SYNTH calculation.

For a concrete test take $`z_1=\neg a`$, $`z_2=\neg(b\lor(z_1\land c))`$, output $`z_2`$. The flattened producer list is $`(a,b,b\lor c)`$. Inputs $`100,001`$ give incomparable producer words $`100,001`$ at count one with outputs one and zero. Input $`010`$ has the same raw weight but producer count two. This shows the missing step in deducing a **port weight** interval from the nested count tests alone. It does not rule out redesign.

A sufficient extra condition is that the **count** be a function of port weight on the cube. Its monotonicity then gives at most $m$ cuts, and on each plateau the corresponding positive continuation works on every word. A count can be symmetric without each producer being symmetric. For $`1\le u\lt n`$, with $`w=|x|`$, use $`[w\ge u+1]\lor([w\ge u]\land x_1)`$ and $`[w\ge u+1]\lor[\sum_{i\ne1}x_i\ge u]`$. Their sum is $`[w\ge u]+[w\ge u+1]`$. The replay checks this through nine inputs. Global weight comparisons in particular supply the needed condition. There is no change to the raw Hamming window target for arbitrary producers.

## External comparison and status

The [unrestricted binary full row rank lower bound, arXiv:2512.19515v1, Theorem 4.16 and proof](https://arxiv.org/pdf/2512.19515v1#page=30) concerns all words. It is an external premise for the numerical [cover](exchanges.md#completing-the-scalar-count) and [removal](remove.md#quantitative-meaning) consequences only. The reductions to any given hard total rank function are finite hand arguments. [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) is the interval recursion baseline. Its direct subset count has a width-dependent polynomial degree. The previous [two-endpoint reduction](https://github.com/amcnamara/research-complexity/blob/b4a855b667c831804812cc37fd76022e6a57308a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-windows/bases.md) gave an unspecified absolute polynomial overhead with up to $`O(2^g(n+1)^8)`$ scalar calls per interval. The new bound uses $`O(2^g n^2(g+\log_2 n))`$ such calls for all selected intervals together. It implies a numerical sufficient cap without assuming a positive answer for the scalar problem.

I compared the program and academic indexes for binary matroid bases, exchange, rank tests and Hamming windows. The partial sources include S2AG CS v2 of 10 November 2026 with citing years from 2020, Crossref to arXiv from July 2026, arXiv metadata through 25 December 2026 and selected OpenAlex updates of 26 December. Citation and reference checks under `arXiv:2512.19515` and [the publication DOI](https://doi.org/10.1145/3798129.3800911) resolve the same corpus record, with three S2AG citations and 66 references. For `arXiv:2612.00464` there is no resolved S2AG record and the OpenAlex snapshot has five citing records. The [span program lead](https://doi.org/10.5281/zenodo.25224352) remained unavailable for a primary-text comparison here. The cited preprint versions are the ones used. Index coverage and version matching are incomplete. Priority is open.
