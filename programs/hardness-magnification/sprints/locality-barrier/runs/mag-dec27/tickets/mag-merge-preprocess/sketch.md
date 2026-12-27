# A limit on growth by changes of orientation

**Adverse test for [the support argument](growth.md).** Use an integer $q$ with $`n\ell^4\le q\le s`$, where $`\ell=\log_2 s`$. One block can spend $q$ direct one-bit answers to prevent substantial weight growth by the following procedure.

* Start each pair with two aligned copies of one word, zero off the selected cells in its region. Each pair has weight at most $w$ per orientation.
* Combine a left and a right projection from **any two repeated words of the same record**. Require the record to include these $q$ answers on the left block. As in the growth proof, the two repeated words may come from different ensembles, and every pair can use different representatives.
* Repeat the selected entries of the new word on both orientations. Select between the two entries in the same position pair by any Boolean mask on the left suffix computable with $g$ paid gates, with $`g\ge1`$. Allow the mask to depend arbitrarily on the two words. Repeat at most $J$ times with fixed pairs, alignments and zero background inside the tested blocks. Suppose that the **sum** of the gate budgets down any path of these operations is $`O(n)`$.

For $`J=o(\ell^2)`$, the weight per pair and orientation is at most $`(1+o(1))w`$ throughout. This applies in particular to the $`O(\log\ell)`$ stages in [the growth calculation](growth.md#put-many-pairs-on-one-translation), if its selector circuits fit the budget. It also allows different masks per pair.

## One record valid for all masks

Store the exact weight $v$ of the block. For $`v>0`$ store also a list of $`t=\lfloor(q-m-1)/m\rfloor`$ suffixes, with repetitions, chosen from its one-positions. For zero use a dummy list. For every mask $A$ of size at most $g$ we can require simultaneously
```math
 \left|\frac{|A\cap X|}{v}-\frac{|\{j:z_j\in A\}|}{t}\right|
 \le \varepsilon_g=C\ell\sqrt{g/q}, \qquad (14)
```
where $X$ is the set of one-positions. Here size means gate count. This is the small database argument of [Blum, Ligett and Roth, Lemma 3.7](https://arxiv.org/pdf/1109.2229v1#page=9) with errors graded by circuit size. Indeed take independent uniform samples of $X$. At each $`1\le g\le s`$ there are $`\exp(O(g\ell))`$ masks by writing down gate types and references on the $m$ suffix bits. A fixed test fails with probability at most $`2\exp(-2t\varepsilon_g^2)`$ by Hoeffding. Since $`t=\Theta(q/\ell)`$, summing over masks and all $g$ gives probability less than one for a sufficiently large absolute $C$. Fix one list per word. The queries are deterministic truth tables on one whole raw block and need no other answers. A test on the full address can first fix its block prefix. If constants are required, two shared constants add at most two gates.

Let $X,Y$ be the left words of two repeated inputs with a common record. Then $`|X|=|Y|=v`$. Take the left restriction of the first and the aligned right restriction of the second. Selecting $X$ on $A$ and $Y$ elsewhere gives
```math
 |X\cap A|+|Y\setminus A|\le v(1+2\varepsilon_g).
```
For $`v>0`$ apply (14) twice to the **same** list. This needs no sketch relating the different blocks. In the second repeated input the aligned right word equals its own left word. Zero weight is immediate.

Follow the path through a child of that weight at each operation. Cauchy–Schwarz and $`1+x\le e^x`$ bound the factor over the whole sequence by
```math
 \exp\!\left(2C\ell\sqrt{J\sum_j g_j/q}\right)
 \le \exp\!\left(O(\ell\sqrt{Jn/q})\right)=1+o(1).
```
Fixed gate tags and the number of raw pins fit the model. On $`O(L/q)`$ such blocks this costs $`O(L)`$ queries, $`O(N)`$ pins and one parallel layer, even if added to an existing decider of the indicated order.

In particular, consider an attempted extension starting with $K$ pairs and $`Kw\le s/\ell^2`$ as in the stage-zero minterm count. For a fixed family of pairs, a fixed final background and the above number of rounds, the log of the number of resulting tables is at most
```math
 K\log_2\!\left(\sum_{j\le(1+o(1))w}\binom Bj\right)
 =O(Kw\ell)=o(H).
```
This cannot give the final catalogue contradiction. The obstruction involves **all** recorded samples. The decider need not use extra observations for its decision, so a proof looking at a sufficient subrecord might avoid this test. Other initial ensembles, moving the sites, or a different operation need separate analysis. No membership protocol follows from the sketches.

## Checks

[Sketch.lean](Sketch.lean) checks the count comparison after clearing the sample denominator and the constant-factor iteration. Lean 4.19.0 reports `propext` and `Quot.sound` for `combine`, and `propext` for `path`. The graded choice and sum of errors are hand arguments. [sketch.py](sketch.py) tested all 256 words on eight positions against fourteen affine half-sets with error one third. Four samples give 155 records, 8,260 merges and 1,308 strictly larger resulting weights, all within the allowed increase. Weight alone violates this bound. Three samples failed already at the first word of weight seven.

```sh
P=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-preprocess
python3 -B "$P/sketch.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$P/Sketch.lean")
```
