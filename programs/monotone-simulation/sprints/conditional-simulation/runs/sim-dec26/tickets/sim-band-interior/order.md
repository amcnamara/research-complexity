# Recounted ranks as functions of the global order

## Setup

Use [Kardeş v1, Theorem 3.2, equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7) at $`\varepsilon=1`$. Fix one globally exact nonuniform signed circuit of size $s$ at length $n$, with **one** topological order of its NOTs. Count binary AND, binary OR and every NOT, even on inputs, once each. Constants, wires and reuse are free. All results are exact at sufficiently large lengths. Positive means zero NOTs.

A key is the word entering the NOTs followed by the answer, sorted lexicographically over distinct attained keys. Rank $r$ counts strict answer drops through the key. The full order has $M$ runs, i.e. $`M-1`$ drops. Every comparison of $`2r+f`$ to a fixed threshold is a suffix and has a positive circuit costing at most $s$. Freeze at the first accepted key and fold the address comparisons backwards, one binary gate per removed NOT, as in [Fathi v1, Lemma 7](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) and [the parent proof](https://github.com/amcnamara/research-complexity/blob/8de815fd53e882ff542c7414e50b2aff6591b36c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-exterior/cylinder.md#fixed-inputs-and-cuts). In particular the even tests make $r$ increasing. Repeated copies of one score are one constant-label stretch. Deleting some and retaining others with the same score has no effect on the recounted transitions.

Fix **one** opposed cylinder. The two majority branches have fixed inputs with opposite votes of combined weight $c$. This leaves the graph $G$ on $`v=\lfloor\sqrt{n/8}\rfloor`$ vertices and $D$ ignored bits. The answer is $`y(G)=\mathrm{HC}_v(G)`$, asking for a clique of order $`\lceil v/2\rceil`$. Write $`Q=\binom v2`$. Total active length is at most $`3Q\le3n/16`$. At every middle-third weight $w$ each graph therefore occurs with the ignored prefix $`z_t=1^t0^{D-t}`$, $`t=w-c-|G|`$, in any one fixed order. Let $`r_G(t)`$ be the global rank on this prefix.

For $h$ distinct middle-third weights $`w\in I`$ let $`k_w`$ be the number of runs recounted on **all** words of this cylinder at weight $w$, including all ignored fillings. Define
```math
R=\sum_{w\in I}(k_w-1),\qquad
D_y=\max_{G:\,y(G)=y}\big(r_G(D)-r_G(0)\big),\qquad
\Delta=\min(D_0,D_1)\le M-1. \qquad (1)
```
Here $`h\ge1`$. It also suffices to recount on just the corresponding fixed prefixes, or to use upper bounds from any larger sublists containing these rows. There is no small-run requirement on the union of the sublists.

## Compressing each selected layer

For each $w$ sort the retained scores. Record the global ranks at the first zero after each one-to-zero transition. Let $`E_w(r)`$ count those ranks at most $r$. Next record the global rank of the first yes in every retained run having a yes. For each such rank $b$ take the odd test $`[2r+f\ge2b+1]`$. Write $`O_w(r,f)`$ for the sum of these tests. Each list of recorded ranks is strictly increasing. Leading yes and trailing no runs need no special test. On the retained layer,
```math
E_w(r)=\text{recounted rank},\qquad O_w(r,f)=E_w(r)+f. \qquad (2)
```
Indeed the new zero comes strictly above the global rank of the preceding one. For the odd tests, each completed run has a yes, and the current run contributes precisely when the current key has label one. There are at most $`2k_w-1`$ comparisons. The same formulas as functions of the **global** score can also be evaluated at all other inputs. For fixed label and $`r'\ge r`$, either count increases by between zero and $`r'-r`$. This follows from distinctness of the integer ranks in each list, including for odd tests at a no, where the comparison is strict.

For a graph $G$ define its reference sum
```math
P(G)=\sum_{w\in I} E_w(r_G(w-c-|G|)),\qquad 0\le P(G)\le R.
```
The corresponding reference odd sum is $`P(G)+h\,y(G)`$. These are values in the proof. Specifying the ignored prefix from the unknown graph weight would involve a decreasing map. We never use that map as a gate.

## Shifting the ignored count

For any nondecreasing sequence $u$ of range at most $d$, any distinct integers $`t_i`$ and common shift $`a\ge0`$ within its domain,
```math
\sum_i (u(t_i+a)-u(t_i))\le a d. \qquad (3)
```
Expand the differences into $a$ unit steps. At each fixed offset the starting positions remain distinct, so the nonnegative increments sum to at most $d$. In particular a graph of label $y$ pays at most $`a D_y`$ across **all** the reference layers. This applies equally when the first argument is shifted down and the second up, with $a$ the total distance. For (2) use the same underlying increments of $`r_G`$, even if the two counts are different and the layer lists change at every step.

## A signed answer at the original graph order

Take any native graph band $`[l,l+\ell-1]\subseteq[0,Q]`$. For each $w$ the two legal fixed prefixes have lengths
```math
t_w^+=w-c-l,\qquad t_w^-=w-c-(l+\ell-1).
```
The reference length for any graph in the band is between them. In the following sums use the indicated prefix in every comparison of the corresponding type for that $w$. Put $`e=(\ell-1)\Delta`$.

| Smaller variation | Sum $O$ of odd tests | Sum $E$ of even tests | On a no | On a yes |
|---|---|---|---|---|
| $`D_0`$ | $`t_w^+`$ | $`t_w^-`$ | $`O\le E+e`$ | $`O\ge E+h`$ |
| $`D_1`$ | $`t_w^-`$ | $`t_w^+`$ | $`O\le E`$ | $`O\ge E+h-e`$ |

For the first row, monotonicity helps both comparisons on a yes. On a no the increases of the odd sum and the losses of the even sum from the reference together cost at most $e$ by (3). Reverse the shifts for the second row. This proves both rows, including equality of the variation bounds.

Let $`B=h-e\gt0`$. Set $`A=e`$ or zero according to the row. Then $`O\le E+A`$ on a no and $`O\ge E+A+B`$ on a yes. Use address $`p=\lfloor E/B\rfloor`$. Its even comparisons are thresholds of $E$. The odd comparison at $`2i+1`$ is
```math
[E\ge(i+1)B]\lor
\big([E\ge iB]\land[O\ge(i+1)B+A]\big). \qquad (4)
```
When $`p=i`$ the two inequalities separate exactly. At all other addresses the guards settle the comparison. Thus on this **entire native band** we have at most
```math
K=1+\left\lfloor\frac{R}{h-(\ell-1)\Delta}\right\rfloor
\quad\text{addresses},\qquad
q=\lceil\log_2 K\rceil\quad\text{NOTs}. \qquad (5)
```
Use [the binary readout](https://github.com/amcnamara/research-complexity/blob/8de815fd53e882ff542c7414e50b2aff6591b36c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-exterior/redesign.md#setting-the-ends-before-preserving-keys), splitting all live prefixes at a depth by a common NOT on the OR of the right flags and using odd tests at the leaves. Missing keys can only reduce the actual run count. For $`J=h+2R`$ the size is $`O(Js+J\log^2(J+2))`$. Count all $J$ possible tests once, use a positive bitonic sort on each sum and $`O(K)`$ gates for (4) and readout. The [sorting argument](https://github.com/amcnamara/research-complexity/blob/8de815fd53e882ff542c7414e50b2aff6591b36c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-exterior/lift.md#one-shifted-prefix-per-piece) uses OR and AND and zero padding.

For two local runs, $`R\le h`$, so $`2(\ell-1)\Delta\lt h`$ gives **at most one NOT** on every such native band. If every layer has just one run, $`R=0`$ and (5) already gives zero NOTs whenever $`e\lt h`$. The positive conclusion for more runs uses a separate extraction with a different dimension.

## Checks

[Order.lean](Order.lean) verifies the unit slope for strictly increasing threshold lists, its extension, the full staggered sum (3) on natural-number sequences with duplicates excluded, and (4). Subtract the initial value of a rank chain and extend by constants to use the cap in the formal statement. Lean 4.19.0 at trust zero reports only subsets of `propext`, `Classical.choice` and `Quot.sound`. [order.py](order.py) checked 49,140 local comparisons and 1,555,848 shifts on four tracks, with 578,586 nonzero decoded addresses and 79,456 track sets having different variation bounds. The circuit and retained-key interpretations are hand arguments.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-interior
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Order.lean")
python3 -B "$dir/order.py"
node graph/github_math.cjs "$dir/order.md"
```
