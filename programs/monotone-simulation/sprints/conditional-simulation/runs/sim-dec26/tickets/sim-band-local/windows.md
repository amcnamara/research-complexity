# Extracting a positive window from a local signed circuit

**BAND · sim-band-local · [partition](../../../../../../OBLIGATIONS.md)**. Assume ordinary size $`n^A`$ eventually for one fixed [K3 family](../../../../../../../negation-bounds.md). Below, the local circuit is an extra hypothesis. The finite extraction itself uses no ordinary bound for the large target. Ordinary size enters when choosing a smaller K3 as the ballot.

**Result.** Let one circuit of size $S$ with at most $q$ NOTs answer K3 correctly on **all words** of weights $`L,\ldots,L+d-1`$ in $`[\lceil n/3\rceil,\lfloor 2n/3\rfloor]`$. Use $`k=2^q`$ and $`w=\lfloor\sqrt{n/8}\rfloor`$ at a sufficiently large length. Fix an increasing bit $g$ on $m$ inputs of ordinary size $s$. Write $`h=m+1`$. Sufficient conditions for a positive circuit on **any specified** $`\ell`$ consecutive weights of $g$ are

```math
k\ell\le d,\qquad 4s+2h+2+2\sqrt{kh}\ \le\ w/2. \qquad (1)
```

Any one requested window gets one exact circuit of size at most

```math
T S+T(T-1),\qquad T=8(m+1)k^4. \qquad (2)
```

Here $`1\le\ell\le m+1`$. Size counts binary AND, binary OR and unary NOT, including input negations, once per gate, free constants, wires and fan-out, arbitrary depth and nonuniform choice. Positive circuits have no NOTs. No error or auxiliary outputs are allowed in the result. The extra size condition is an actual issue for disjoint copies. The consequences below separate the ambient degree from the degree in the smaller length.

## One NOT and the comparability problem

Read the bits **entering** the NOTs in topological order as a number $R$ with the first bit most significant. Pad missing leading bits with zeros. On the entire cube $R$ is nondecreasing. At the first disagreement the earlier NOT outputs are equal, so only increasing gates act before that disagreement. For the actual answer $C$ and any fixed $`0\le j\lt k`$ each test

```math
O_j=[2R+C\ge 2j+1],\qquad E_j=[R\ge j] \qquad (3)
```

has positive size at most $S$. Freeze every NOT output at the complement of its guessed input bit in $j$. Starting at the frozen answer for $O_j$, or one for $E_j$, sweep backward, OR with the frozen incoming wire for a guessed zero and AND for a one. The first incorrect guess in forward order settles the comparison. Earlier correct guesses pass it through. Padded bits cost no gates. This uses at most one binary gate per removed NOT. This is the fixed-address method of [Fathi v1, Lemma 7](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8). It works off the promise as a test of $C$.

The [GLOBAL interval extraction at the requested revision](https://github.com/amcnamara/research-complexity/blob/e2cb00848c107b77aa7779027dfb5d8b8e990921/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/sum.md#extracting-the-intervals) uses a pivot with one sibling high and one low. To push a lower-rank upper bound to the first sibling, it suffices to bound the ranks of that sibling's **no** words by the rank at the pivot yes, with the other blocks fixed. For the other sibling it suffices to bound its **yes** ranks from below by the pivot no rank. The whole-cube construction compares entire faces. On a promise the extremal faces themselves may be too expensive.

For example take majority of two ballots and zero, equivalently their AND. Suppose the first ballot is $`x_1\land x_2`$ on $m$ bits and its requested weights begin at $`2\le a\le m-1`$. Its no words of weight $a$ have union $`1^m`$. A common upper sibling word dominating those no words must have weight $m$. With a fixed pivot yes the weight difference is at least $`m-a`$ under any comparable padding. Both points cannot be tested within $d$ weights if $`d\le m-a`$. Trying to compensate by putting more ignored ones on the lower word fails. A changed ignored bit reading one below and zero above can itself be a NOT input and reverse the intended rank comparison. Positive padding along an ordered pair can only increase its weight difference. An off-promise rank alone still exists but loses the promised answer at a pivot test.

Instead embed two copies as

```math
g(x)\lor(e\land g(y)).
```

This is a majority tree with constant leaves for AND and OR. Let $x$ run over no words in the selected window, $y$ over yes words. For $`q=1`$ consider the matrix $`R(x,0,y)`$. Each zero is useful for the first copy. Each one propagates to $`R(x,1,y)`$ and is useful for the second. Only the **same pair of data words** across a single enable step must be comparable.

* As long as possible, choose a column containing zeros on at least half the remaining rows and remove those rows. If exhausted, AND the tests $O_0$ on the first copy with enable zero and with those fixed columns. Every yes passes every test and every no fails some test. At most $`m+1`$ columns suffice.
* If rows remain and no such column exists, each column has ones on more than half the remaining rows. Some $`m+1`$ rows together hit every column by independent sampling and the union bound over at most $`2^m`$ columns. OR the tests $O_1$ on the second copy with those rows and enable one. Every no fails every test and every yes passes some test.

If a class is empty, use a constant. This gives size at most $`(m+1)S+m`$ when $`2\ell\le d`$ and the graph fits. It uses neither a distinguished witness common to all negatives nor a test for membership in the yes/no classes.

## A graph for many ballots, with one edge per data bit

Use [Kardeş v1, Theorem 3.2, equation (6)](https://arxiv.org/pdf/2612.00464v1#page=7) with $`\varepsilon=1`$ throughout, retaining all original seeds. Fix the two recursive children high and low. They preserve their endpoints, so what remains is HALF-CLIQUE on $w$ vertices with threshold $`b=\lceil w/2\rceil`$. Write $`Q=\binom w2`$. Each recursive child has length at most $Q$, so at most $`3Q\le3n/16`$ positions are designated active. There are at least $`13n/16`$ genuinely ignored positions.

Implement the following increasing function in that **one** graph ballot.

```math
\bigvee_{i=0}^{k-1} (e_i\land g(x_i)),\qquad e_0=1. \qquad (4)
```

Thus each AND and OR could use majority with a constant, and only one enable per later ballot is needed. This is an embedded tree of increasing tests. No alteration of the physical recursive seed tree is made.

Use $`B=\lceil\sqrt{k/h}\rceil`$ columns and $`A_0=\lceil k/B\rceil`$ rows. Assign the $k$ slots injectively to cells. Each cell has $h$ flags, its $m$ data bits and an enable. Give unused cells all zeros. Use the following independent vertex parts with no edges within parts.

* A row part has one vertex per row.
* An enable part has one vertex per column. Its edge to a row vertex is labelled by that cell's enable.
* For each input position make a part with a value-zero vertex and one value-one vertex per column. A zero vertex sees every row. A one vertex sees a row by the corresponding cell's data flag for that position.
* For each ordinary gate of $g$ make a part with at most four possible assignments to its incoming wires and result satisfying that gate. Include consistency on repeated and constant wires. Add a singleton demanding output one. A constant output can be handled directly before the construction.

Between different parts enforce consistency on shared Boolean wires, including input and output values. Also require equality of column labels whenever both vertices have such labels. Other pairs are joined, subject to the flag edges. There are at most

```math
A_0+hB+m+4s+1\le 4s+2h+2+2\sqrt{kh}
```

vertices since $`A_0\le\sqrt{kh}+1`$ and $`hB\le\sqrt{kh}+h`$. A transversal chooses one enabled cell. All value-one choices there use just that column, even when only one data bit is used. The local records witness $`g(y)=1`$ for a subword $`y\subseteq x_i`$ in that cell. Increasingness gives $`g(x_i)=1`$. Conversely use $`y=x_i`$ in an enabled accepting cell. Omitting the common column condition would allow manufactured inputs.

If the number of parts is $p$, join $`b-p`$ new singleton parts completely and isolate all remaining vertices. By (1) this fits and a clique of size $b$ requires a transversal. Every data flag occurs on **one distinct edge**, even across different ballots, regardless of its number of uses in the ordinary DAG. The same holds for every variable enable. No wiring depends on a negated bit. Compare [LIMIT's one-copy graph](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/layers.md#keeping-one-edge-per-bit) and its [independent check](https://github.com/amcnamara/research-complexity/blob/431647dec11bdb30d7b8823c15a903dfa3833dff/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-layers/review.md).

## A single fixed padding and exact extraction

Let $c$ be the constant active weight with data and variable enables zero. Let $`[a,a+\ell-1]`$ be the requested window. Fix exactly $`L-c-ka`$ ignored bits high, with the others low, in **every** call. This is legal because $`c+ka\le3Q\le L`$ and $L$ fits among the ignored bits. For stage $`0\le i\lt k`$ enable precisely positions zero through $i$. All data words are in the requested window. Total weight is

```math
L+\sum_{j=0}^{k-1}(|x_j|-a)+i
\ \in\ [L,L+k(\ell-1)+k-1]\ \subseteq\ [L,L+d-1]. \qquad (5)
```

The promised tests thus work for every choice of the pivot in the whole requested window. The padding uses constants alone. Even for a **specified list** of $d$ distinct middle-third weights one may route the first $`k\ell`$ in order. At total base offset $z$ from (5), add the extra ignored ones equal to the selected weight at index $z$ minus the first selected weight minus $z$. This is nondecreasing, so use positive thresholds of the data and enables, charging at most $`(kh)^2`$ more gates per test. The total ignored count stays between zero and the largest selected weight. The comparable pairs below remain comparable. All prices in (1)–(2) refer to consecutive weights.

Draw an arbitrary distribution on ordered pairs $`(y,z)`$ of a yes and a no word of $g$ in its window. Draw $k$ independent pairs. At stage $i$ use the no words from earlier pairs, the yes words from later pairs and either word at position $i$. The answer (4) equals the current ballot. Let $`u_i,v_i`$ be the transcripts on the yes and no alternatives. The no input at stage $i$ and the yes input at stage $`i+1`$ have identical data, and the latter raises a single enable. Consequently $`v_i\le u_{i+1}`$. No order between the yes and no alternatives at one stage is assumed.

At any input the sum of all $k$ odd tests (3) is $`R+C`$. For **each tuple**, the summed advantage of all $k^2$ stage and test pairs is

```math
\sum_i(u_i+1-v_i)
= k+u_0-v_{k-1}+\sum_{i=0}^{k-2}(u_{i+1}-v_i)\ \ge\ 1. \qquad (6)
```

Average, then fix one stage, one odd test and the data from all other pairs. Independence leaves the prescribed law at the pivot. Thus for any such law there is a positive test of size at most $S$ on $m$ bits with expected yes-minus-no gap at least $`\gamma=1/k^2`$. Only constants and single wires have been substituted into that test. The disjoint data across stages protect this conditioning argument.

Here is an elementary exact rounding, following the separation principle in [Fathi v1, section 10 after Theorem 13](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=12). Start each pair with weight one. At each round apply the gap conclusion to the normalized pair weights. If the selected bit differs by $`D\in\{-1,0,1\}`$ on that pair, multiply its weight by $`(1-\theta)^D`$ for $`\theta=\gamma/2`$. The ratio of total weights is

```math
1-\theta\,\mathbb E D+\frac{\theta^2}{1-\theta}\Pr[D=-1]
\ \le\ 1-\gamma^2/4,
```

since $`\Pr[D=-1]\le1/2`$ and $`\theta\le1/2`$. After $T$ rounds from (2), total weight is at most $`2^{2m}\exp(-2(m+1))\lt1`$. Every pair has positive integer cumulative difference. Threshold the number of yes votes at the least score on any yes word. This one fixed threshold rejects **all** no words. A shared prefix table for the $T$ votes costs at most $`T(T-1)`$ gates, using $`2(j-1)`$ AND/OR gates when inserting vote $j$ for $`j\ge2`$. There is no cost assumption about finding the nonuniform choices. No random inputs, class labels or pair weights enter the final circuit.

## What grows and what stays open

Suppose $`S\le n^B`$ eventually for fixed $B$ and $`d/k\to\infty`$. These statements hold along the lengths of that hypothesis.

* At every such scale one obtains a **growing** window for a smaller K3, with a polynomial in the **large** length. For example, with $`A\ge1`$ increased if necessary, take the following parameters.

```math
m=\left\lfloor\min\left\{(w/64)^{1/A},\ w^2/(1024k)\right\}\right\rfloor,\qquad
\ell=\min\{\lfloor d/k\rfloor,\lfloor m/4\rfloor\}.
```

Both grow since $`k=o(n)`$. Then $`s\le m^A\le w/64`$, $`h\le2m`$ and $`2\sqrt{kh}\le2w/\sqrt{512}`$, sufficient for (1). Any middle window of that length works. One can also take any increasing bit fitting the same size bound.
* If $`k\le n^{1-\delta}`$ eventually for some fixed $`\delta\gt0`$, then $`m=n^{\Omega(1)}`$ and (2) has **one polynomial degree in the smaller length**. To obtain every sufficiently large smaller length $m$ under an all-large-length hypothesis, use $`n=m^D`$ for a fixed integer $`D\gt\max(2A,1/\delta)`$, then take the indicated minimum for $`\ell`$. This includes fixed $q$ and $`q=o(\log n)`$. It gives a positive window from a signed **local** implementation. No full-cube implementation at that small $q$ is assumed.
* The disjoint insertion argument cannot in general keep the two lengths polynomially related from $`d/k\to\infty`$ alone. Each of the $k$ free copies consumes $m$ distinct edge positions, giving $`km\le Q`$ even before charging enables. More generally a faithful encoding of their entire product of central layers needs $`k\log_2\binom m{\lfloor m/2\rfloor}\ge k(m-\log_2(m+1))`$ bits just by counting. Take $`q=\lfloor\log_2(n/\log_2 n)\rfloor`$ and $`d=\lfloor n/4\rfloor`$. The ratio diverges while such a product forces $`m=O(\log n)`$. Even the full positive truth table expansion is then polynomial in $n$. This is an obstruction at a parameter schedule, with no assertion that those local circuits exist. It leaves open extraction polynomial in a power-related smaller length in the near-linear regime by an argument allowing greater reuse. Compare [COPY's incidence bound](https://github.com/amcnamara/research-complexity/blob/8f0fca45466c5466577b0726366cbe46143717f8/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy/copies.md#capacity-before-testing-the-signals).

## Comparison and verification

[Sheshadri v2, Theorem 17 and Lemma 18](https://arxiv.org/pdf/2608.07611v2#page=30) already compare product laws and densely pack disjoint copies into HALF-CLIQUE for polylogarithmic arity. [Fathi v1, Lemma 12, Theorem 13 and Corollary 14](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=12) supply the alternating laws, odd-cut telescope, exact separation and the last unit of rank. See also [the earlier joint recovery proof](https://github.com/amcnamara/research-complexity/blob/894672ab87f60cce13e9f095bff15c6f40f9cb3b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-coins/monotone.md) and [LIMIT's full-copy control](https://github.com/amcnamara/research-complexity/blob/392ace1af4a608dcfb609b3a6eee47ef0a6e9af8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/caps.md#allowing-internal-nots-on-a-set-of-layers). The changes here are the enabled ballot placement **within the promise**, obtaining the exact local-width ratio for arbitrary ballot windows, and a two-index graph with a shared ordinary description in (1). The graph test avoids induced matchings by using one row vertex against all positions at once. Priority is open.

[Windows.lean](Windows.lean) proves the weight interval from the sum bounds, the increasing subword test for a selected cell, pivot logic, the odd sum and the strict surplus given the bridge inequalities. Lean 4.19.0 with trust zero reports only subsets of `propext`, `Classical.choice` and `Quot.sound`. The graph construction, averaging, exact rounding and asymptotics are hand arguments. [windows.py](windows.py) checks all 65,536 four-by-four rank matrices in the one-NOT test. It checks all 65,536 flag settings for four three-bit cells, finding 7,416 false positives when column agreement is omitted. It verifies 16,337 rank paths and 21,364 weight tests, and tries exact reweighting on four finite examples. These simulate the fixed parts and truth tables, without instantiating a K3 circuit.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-local
python3 -B "$dir/windows.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Windows.lean")
node graph/github_math.cjs "$dir/windows.md"
```
