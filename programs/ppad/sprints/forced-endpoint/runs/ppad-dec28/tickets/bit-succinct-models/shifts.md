# One gate separately, a linear cost together

Use the [full printed promise](../../../../../../CONTROL.md) and the [directed test and replay inequality](replay.md). Here is a family of succinct models on the actual endpoint labels. All columns are available in every model. Each operation makes an error on a nonempty cell. Every row can be hit using one gate in each individual model. There is no fixed clean row.

At locality two on infinitely many lengths $N$, take $`t=\Theta(N)`$ models. In the first construction **each model separately has directed cost one**. For any $q$ distinct models tested simultaneously, the cost satisfies

```math
q\le H\le 5q-4,\qquad 1\le q\le t. \qquad (2)
```

In the second construction **each individual model costs at least $t$**, with $`5t-4`$ gates sufficient even for all of them. All quantifiers over witnesses and orders are as in (1) of [the replay note](replay.md#a-criterion-with-no-orders). The lower bounds even hold for an order chosen per row and model.

A related choice with exponentially many models gives $`H=\Theta(\min\{C_D(f),t\})`$ for *every* labelling. Its useful implication is exact agreement below a threshold. There is no superpolynomial lower bound here.

## One rule, many shifts

Partition $D$ into $`t=2^k`$ nonempty cells by a function $`\pi:D\to\{0,1\}^k`$. Fix $`k\ge1`$ distinct probes $`p_1,\ldots,p_k`$ in cell zero. For a column $y$ write $`a(y)=(y(p_i))_i`$. In model $r$ indexed by a $k$-bit shift, use all Boolean columns on $D$. Raw columns and constants are exact. For any AND, OR or NOT on parent columns, let $y$ be its **ordinary** pointwise result on those parents. Define the approximate result by

```math
\widehat y(x)= y(x)\oplus[\pi(x)=r\oplus a(y)]. \qquad (3)
```

When applied inside a circuit the parents are already approximate. Binary operations are symmetric, and $y$ here is formed anew at each gate. Every gate, including a NOT or a repeated-input gate, violates precisely one cell. The variant with exact NOT also satisfies all the bounds below. In that case omit unary gates from the list of places that may hit a cell. The address of a gate can depend on prior violations at other rows. The model does not read the desired label.

## A first error limits the number of affected shifts

For a fixed physical DAG with $s$ gates in one topological order, write $`e_j`$ for its ordinary gate $j$ on the probes, and $`E=\{e_j\}`$. Until cell zero is first hit in model $r$, the actual addresses in (3) equal $`e_j`$ by induction. Hitting zero at that first gate requires $`r=e_j`$. For $`r\notin E`$ no probe is affected and all hit cells belong to $`r\oplus E`$.

* Cell zero can be hit in at most $s$ models.
* Any fixed cell $d$ can be hit in at most $`s+\max(0,s-1)`$ models. A hit either uses the ordinary address and requires $`r=d\oplus e_j`$, or follows a previous hit at zero, requiring $r$ among the first $`s-1`$ ordinary addresses. A final hit at zero cannot change a later address.

For a list $Q$ of $q$ shifts, every directed witness must therefore be correct on cell zero for $`s\lt q`$. More strongly its ordinary answer must agree with $f$ on every cell in

```math
\bigcup_{r\in Q\setminus E}\big(r\oplus(\{0,1\}^k\setminus E)\big). \qquad (4)
```

These cells have at least one completely correct trace. In particular for $`s\lt q`$ there are at least $`t-s`$ such cells, and for $`q\ge 2s`$ with $`q\ge1`$ the witness is an exact separator on **all** rows. There is no need for the same shift to certify two different cells.

**Sharp count.** Suppose all $k$-bit probe patterns occur on raw columns. For $`1\le s\le t/2`$, take the first $s$ words of a Gray path through the words with top bit zero, starting with zero. Such a path is obtained by adding a bit to a smaller list, first zero in forward order, then one in reverse. Start with a gate computing zero. Each next gate updates the preceding value by OR with a singleton mask for a change to one or AND with its complement for a change to zero. Use raw columns as masks. On the probes the ordinary values are exactly the listed words.

The all-one cell is hit for shifts complementary to any of the $s$ words, since those shifts leave all probes unspoiled. For the shift equal to a listed word before the last, the first hit at zero complements that word on the probes. The next update leaves this complement unchanged because the updated bit already has the new value. Thus that next gate hits the all-one cell. The two sets of shifts are disjoint and give $`2s-1`$ in total. This is sharpness for a fixed cell, without asserting that these gates give a full directed cover.

## Printed realizations

Use [the parent's ordered format and construction](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/wiring.md#a-subcube-with-two-independent-names-per-flag). To avoid ambiguity, let $`l`$ be the low name width, $`w=l+1+\lfloor\log_2(l+1)\rfloor`$, $`m=2^w`$, $`p=m-2^l-2`$, $`n=2pl`$. The printed length is $`N=2w+1+2m(2w+6)`$ and $`n/N\to1/2`$. A public subcube $`W_d`$ for fixed data vector $d$ has independent low name bits in $p$ pairs of $l$-bit names $`a_j,b_j`$. It consists entirely of promised instances, with forced answer

```math
\bigwedge_{j=1}^p(\neg d_{a_j}\lor\neg d_{b_j}).
```

In brief the source edge goes to the blue middle vertex storing $d$. The only possible additional tail is that vertex, with a red successor, since the flag equations reduce there to $`u_j=d_{a_j}d_{b_j}\land\neg u_j`$. The displayed conjunction is precisely the condition for this edge. The all-one vector gives a constant-blue subcube $`W_1`$. The parity table gives a disjoint subcube $`W_*`$ on which every one of the $n$ bits is essential. To expose a bit set its partner to odd parity and satisfy the other clauses. Connectivity therefore costs at least $`n-1`$ binary gates. This uses only the promised rows.

Take $k$ projection positions $J$ from the first $`\lfloor p/2\rfloor`$ names of type $a$. Take $t$ distinct positions $`L_z`$ from the $b$ bits indexed by all $k$-bit strings $z$. For example use the largest power of two $`t\le n/4`$. Assume lengths large enough for these choices. In $`W_1`$, put probe $`p_i`$ at zero on all free positions except $`L_z`$, where it has value $`z_i`$. Then the raw column at $`L_z`$ has probe pattern exactly $z$.

**First partition.** Use the word in positions $J$ as $`\pi(x)`$ only for descriptions in $`W_1`$ with all $`L_z`$ zero. Else use zero. This is a test of fixed printed coordinates, with no graph or promise test. Every cell is nonempty. Cell zero contains the probes and all of $`W_*`$. Every nonzero cell has label zero and is zero on every selected column.

For shift $r$ take the single gate $`x_{L_r}\land 1`$. Its violation set is cell zero. Outside that cell its ordinary value is correct. Inside, the only step flips it, so either the final value is correct or the change has the required direction. No zero-gate terminal works on $`W_*`$. This proves the exact individual cost. Simultaneously, a witness of fewer than $q$ gates would be correct throughout cell zero by (4), contradicting $`q\le t\le n-1`$ and connectivity. For the upper bound take the XOR of the $q$ proposed one-gate circuits. It is correct outside cell zero. On cell zero, in each model, the corresponding gate flips and no XOR gate on its path to the root can yet be frozen. The other branches do not change at this step. The four-gate XOR from [the replay](replay.md#the-two-cuts) transmits the flip. If the final output is wrong, the last flip has the required direction. This proves (2).

**Second partition.** Read $J$ on every row. Each cell contains a subcube of $`W_*`$ with at least $`2l\lceil p/2\rceil`$ essential free bits. Pin the first half of the $a$ names consistently with the cell and make their $b$ partners even. The remaining pairs keep the same formula. With fewer than $t$ gates, a single model misses an entire cell, since each gate hits only one. The witness would have to be exact on that cell, contradicting connectivity. For the upper bound take the XOR of **all** $t$ one-gate circuits. For every model and every cell one of these flips. This gives $`H\le5t-4`$ even for arbitrary labels.

**Generated richness.** For either partition and fixed $r$, choose a nonzero cell outside $`\{r,\neg r\}`$, with bitwise complementation and $`k\ge2`$. Fix that value on $J$ in $`W_1`$ and set all $`L_z`$ to zero. On the remaining $`n-k-t`$ independent bits all probes see zeros. Approximate computations from these inputs and constants have constant patterns across the probes by induction, even after a hit. Their only possible violation cells are $r$ and its complement. Every ordinary Boolean function of the remaining bits can therefore be realized on this subcube by a generated column, allowing unbounded size. Thus even reachable columns have VC dimension at least $`2^{n-k-t}`$. For **each** row, other one-gate circuits still hit it in the same model.

## More shifts than raw inputs

Take $`k\le\lfloor p/2\rfloor l`$ and the second partition. Now use only $k$ distinct $b$ positions as control columns $`z_i`$, placing the $k$ unit patterns on the probes in $`W_1`$. This allows $`k=\Theta(N)`$. Give all $t$ shifts by one rule. Then for $`C=C_D(f)`$,

```math
\min\{C,\lfloor t/2\rfloor+1\}\ \le H\le \min\{C,9(2t+k)+4\}. \qquad (5)
```

Indeed the first-error bound forces exactness for $`s\le t/2`$. To prove the upper bound, build one common DAG that hits all cells in every shift. Identify patterns with subsets of the $k$ positions.

* Build every nonempty subset from zero by adjoining one member to a previously built subset with OR and $`z_i`$. Start with terminal zero. Use a separate zero gate for the empty address.
* Also build every proper subset from terminal one by removing one member from a larger subset with AND and $`\neg z_i`$. Share the $k$ negations. Add a separate one gate.

For any desired address $a$ and shift $r$, the increasing chain works if $r$ is not a proper subset of $a$. The chain begins with an exact terminal, has no earlier hit at zero, and therefore issues $a$. If $r$ is a proper subset, use the decreasing chain. Its earlier masks and all complemented singleton operands used contain $a$, so none can equal $r$. Even with approximate NOT those operands are correct on the probes. Other branches of the two trees cannot affect this reasoning. Every address is issued and hence every cell is hit. Apply (1) with a terminal as answer. Each individual cell can also be hit by a circuit of at most $`2k+1`$ gates by keeping only the relevant chain.

**Prices.** The rule uses $k$ bits per shift and a fixed program for the choice of projection and probes from the width parameters. A list of arbitrary shifts can be written in $`qk`$ bits plus its dimensions. The full list takes just the rule and dimensions, $`O(\log N)`$ bits, but imposes $`2^k`$ universal model tests. One gate at one row needs at most $`2(k+1)`$ parent-column bit queries, plus polynomial work in $N$ to form indices and apply (3). In particular no model stores the label table. A truth-table implementation can tabulate the probes first. On a row-indexed table of $D$ one can locate them by a scan. The number of models and orders is not charged as circuit gates. An exhaustive check can involve $`q\,s!\,|D|`$ row traces. These prices are distinct from the size of the common witness.

## Verification

[Shift.lean](Shift.lean) proves unchanged probe addresses before any possible earlier obstruction, the zero-cell count, the sharp upper count for a fixed cell and the bound on hit cells in an unaffected shift. It takes the first-error property and injectivity of translation as hypotheses. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound`. The gate rule, the printed subcubes, Gray path, generated richness and simultaneous constructions are hand proofs.

Run from the repository root, with `here` as in [the replay instructions](replay.md#comparison-and-checks).

```sh
pkgs=$HOME/Workspace/math/.lake/packages
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$here/Shift.lean"
python3 -B "$here/shift.py"
```

[shift.py](shift.py) uses the [parent record encoder](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/wiring.py). It verifies every mutual edge on the two subcubes for $`m=8,l=1`$, giving cell counts 500, 4, 4 and 4 on these 512 descriptions in the first partition. The all-zero data table would give red and fails the one-gate test. It checks the two address trees for every shift through ten probe bits with both NOT conventions and checks each Gray path prefix there. On two probes it exhausts 1, 24, 840 and 40,320 gate lists of sizes zero through three with all four terminal patterns, allowing repeated inputs and unrestricted sharing. A nonzero cell already admits three different hitting shifts with two gates.
