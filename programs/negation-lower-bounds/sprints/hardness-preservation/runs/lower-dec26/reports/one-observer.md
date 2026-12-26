# One high leaf must compute all rows on a subcube

**Supervisor · residual · candidate.** Consider the [fixed subtree condition (23)](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/result.md#exact-model). Even with unrestricted joint polynomial positive preprocessing, there is a necessary test for **one** high leaf. For every fixed positive integer $d$, on a typical sample of sufficiently many seed witnesses, a single high leaf must compute the OR of $d$ disjoint conjunctions exactly on their whole cube. It must also accept the $d$ original sparse winning witnesses selected for those rows. The choice of leaf and rows may depend on the sample.

The [witness comparison](https://github.com/amcnamara/research-complexity/blob/bdb9ab915d78211d5c8872329be3f49667c19f48/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-thresholds/colors.md) asks for simultaneous comparisons on one loser. Here each observer failing the new test can supply a different loser on **several** rows. This allows an obstruction even if every observer is correct on all the individual rows tested separately. The price is that the observers themselves must be increasing.

## A finite extraction

Fix integers $`t,d\ge1`$. Take a background $C$ and $`a\ge td`$ pairwise disjoint nonempty sets $`K_i`$ outside $C$. On the interval from $C$ to $`C\cup\bigcup_i K_i`$ the target is

```math
H(x)=\bigvee_i [K_i\subseteq x].
```

For each $i$ choose a winning word $`W_i\subseteq C\cup K_i`$, possibly missing some background bits. Let $`F_1,\ldots,F_t`$ be increasing Boolean answers on the full cube. Assume just that for each $i$ and each losing word $N$ in the interval there is some $j$ with

```math
F_j(W_i)=1,\qquad F_j(N)=0. \qquad (1)
```

In particular an exact increasing decoder on the specified inputs implies (1). There are an observer $j$ and a set $I$ of $d$ rows such that

```math
\begin{aligned} F_j(W_i)&=1 &&(i\in I),\\[0pt]
F_j(x)&=\bigvee_{i\in I}[K_i\subseteq x] &&\left(C\subseteq x\subseteq C\cup\bigcup_{i\in I} K_i\right). \end{aligned} \qquad (2)
```

All other private rows are empty. No restriction is imposed on the size of the decoder or on sharing among the observers.

**Proof.** Keep a list of remaining rows and a nonempty pool of winning witnesses which includes those rows' witnesses. Initially use all rows for both. Maintain (1) using the remaining observers, winners in the pool and losers supported on the remaining rows above $C$. Keep at least $d$ rows per remaining observer in total.

Consider any remaining observer $j$.

* If it accepts fewer than $d$ of the remaining rows' witnesses, discard those rows and reset the pool to the remaining rows' witnesses. At least one row remains by the count. Remove $j$. It could never separate the new pool from a loser, so the condition persists.
* Otherwise take any $d$ rows whose witnesses it accepts. On their subcube $`F_j`$ is one on every winner by monotonicity. If it rejects every loser there, we have (2). Otherwise fix a loser $Z$ on those rows accepted by $j$. Remove $j$ and these $d$ rows, keeping the **entire current pool**, even if no rows remain. Any loser $N$ on the remaining rows gives a loser $`N\cup Z`$ on the old rows because the variable rows are disjoint. The old condition separates each pooled winner from this union. Observer $j$ is one on the union, so another observer separates, and by monotonicity it rejects $N$ as well.

Either removal preserves the count. With no observers the condition is impossible for a pooled winner and the loss $C$. This proves (2).

**Limits.** At $`a=td`$ split the rows into $t$ groups of $d$ and take the OR within each group followed by an OR decoder. No observer works on $`d+1`$ rows. If monotonicity of the observers is dropped, split the winners by parity of the input weight into two answers with an OR decoder. With four two-bit rows and empty background neither answer works on two rows. The two-bit rows permit opposite parities among winners there.

## Consequence on the fixed seed

Use the parameters of [the residual model](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/result.md#exact-model). Fix the subtree with $B$ bottom leaves and use $`t=2B-1`$, padding the list of high answers by zeroes. Take $`a=td`$ independent uniform polynomial images at the prescribed degree, with union $U$. The [common minimization](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/rows.md) gives, with probability $`1-o(1)`$, a set $`X\subseteq U`$, sparse witnesses $`W_i`$ and private sets of size at least $`k/3`$. Use $`C=X\setminus\bigcup_i K_i`$. Each witness avoids the other private sets, so $`W_i\subseteq C\cup K_i`$. The seed agrees with $H$ on this interval.

To justify (1), assume exact computation on the full cube and base score on every loser. The indicator $`g=[S>S(0)]`$ is increasing, bounded by the seed and computable by polynomially many binary positive gates using unary counts. By the [positive transfer estimate (11)–(12)](https://github.com/amcnamara/research-complexity/blob/bd5d61b1c8e2339ef3d33c1a06221582cefdad72/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-full/transfer.md), for sufficiently small fixed density $z$ and its product mask $`R_z`$,

```math
\Pr[g(U)=1]\le\Pr[g(R_z)=1]+O(m^{-2})
\le m^c z^s+O(m^{-2})=o(1).
```

Indeed $`\log n=o(c)`$ meets the density requirement for each fixed polynomial price and $`c\log m=O(k)`$ permits this choice of $z$ since $`s=\lceil k/2\rceil`$. Thus the score is at base everywhere below $U$ with probability $`1-o(1)`$. [Erasing low answers at base score](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/line.md#applying-it-to-an-arbitrary-fixed-projected-subtree) leaves an increasing expression in the high answers alone at all these inputs. This supplies (1). Dummy answers cannot meet (2).

Consequently, for every fixed $d$ and all large lengths some **fixed** high leaf and fixed $d$ row indices satisfy (2) with probability at least $`(1-o(1))/(t\binom{td}{d})`$ over the original samples, by a union bound. Use a single fixed convention for choosing witnesses and private sets on a successful sample. The leaf and indices may depend on length and circuit. This converts a simultaneous obstruction into a sufficient test on individual high leaves. It would suffice to show that for some fixed $d$ every eligible high leaf passes (2) with vanishing probability for every fixed choice of rows. The test includes the sparse positives as well as the complete subcube.

The unresolved step is to prove such a rarity bound for actual high words. A circuit specialized to one already revealed subcube could hardwire the row conjunctions cheaply. Both the transfer and the row estimate are used for fixed sample size. No growing subtree, new gate lower bound or larger negation budget follows here.

## Verification and attribution

[OneObserver.lean](OneObserver.lean) proves the finite selection of an observer accepting the selected witnesses and rejecting every supported loss. The hypotheses on response vectors express restriction to fewer rows and simultaneous domination on disjoint unions. Instantiating these by the Boolean functions above, extending acceptance by monotonicity and applying the seed estimates are hand arguments. Lean 4.19.0 at trust zero with warnings fatal reports only `propext`, `Classical.choice` and `Quot.sound`.

[one_observer.py](one_observer.py) checks all 1,048,576 ordered pairs in one four-row family. Each observer can use any list of full rows and any list of pairs of positions from different rows, taking the first position in each row for one observer and the second for the other. The test found 2,699 pairs satisfying (1), including 602 where both accept some loser. All passed (2). Both boundary controls passed. This is a finite check on that family. The general proof uses only elementary induction and the linked local results. Independent review and priority are open.

```sh
# From the repository root
reports="programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports"
(cd lean && LEAN_PATH='' "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true --stdin) < "$reports/OneObserver.lean"
python3 -B "$reports/one_observer.py"
```
