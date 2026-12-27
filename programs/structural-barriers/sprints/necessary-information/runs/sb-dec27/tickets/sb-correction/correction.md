# Executing the correction on rows that change

**Partial result for the barrier obligation.** Let $`m=2^a`$, $`k=\lfloor3a/4\rfloor`$, $`w/a\to\infty`$ and $`w\le a^2`$. Let $A,B$ be two tables with the same observations in the [fixed model](https://github.com/amcnamara/research-complexity/blob/e4180948485b2484826cf739bcfc5386f9481363/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-closure/closure.md#decision-and-observations), using this new order.

* Optimal paid gate costs differ by at most $`O(m)`$. Linear gate cost transfers between any two members.
* On **every row where any entry changes**, both entire rows can be evaluated by one fixed streaming control with $`O(m)`$ prepared work-head movement, even if the requested entry is unchanged. The same guarantee holds on all inputs when at most $`O(m/w)`$ rows stay unchanged.
* For a general source of movement $T$, a construction below and in the companion replay argument gives $`O((m+T)\log m)`$ movement with any source layout. The logarithm is necessary for a procedure that reduces unchanged queries to a local list of input positions and starts a freshly prepared evaluator after the input ends. The lower bound applies even if that evaluator need only return a verdict. **The unrestricted movement transfer is open here.**

The first two assertions about correction work for any $`k\ge(1/2+\epsilon)a`$ with fixed $`\epsilon\gt0`$ and sufficiently large $a$. We give the constants in the exponent for the assigned order.

## Exact task

Rows are named by their $a$ digits in lexicographic order. The $`c=a+1+w`$ columns are these digits, zero and $w$ further bits, distinct up to complement. Require signed one-hot fields $I,J$ of lengths $`2m,2c`$, a payload $y$ of length $m$ and fields $K,L$ reversing $J,I$ respectively. Sign zero precedes sign one within each pair. At addresses $`(x,\alpha),(z,\beta)`$ the decision for table $B$ accepts precisely when
```math
\bigoplus_i y_i=B_z(x)\oplus\alpha\oplus\beta .
```
Malformed fields reject. The total length is $`n=5m+4c`$.

Keep all ordered cut matrices up to the two coherent end transformations that can toggle only the first payload bit by the addresses, residuals with both terminals and all labels except at this pivot, and payload tables up to the left toggle. The maps remain hidden. Keep labelled counts leaving a payload bit or both copies of a whole address field free and every raw coordinate recovery bit. Give all named patterns on at most $k$ base columns including the digits, independent complements and the version with flipped row copies added. The [invariance argument](https://github.com/amcnamara/research-complexity/blob/f430184e6a5a7bd199f9913a4eda499990e6c178/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-marginals/marginals.md#exact-comparison) uses only distinctness up to complement for columns and agreement and disagreement somewhere for different base rows, supplied here by zero and the digits.

A circuit pays once per binary AND or OR, unary NOT or constant with free inputs, wiring, fan-out and output selection. A deterministic finite control reads a pausable one-way input with permanent end marker, writing at one two-way work head with fixed finite alphabet and unit moves. No clock, coordinate readout, jump or reset is available. Initial state, work contents and head position may depend arbitrarily on the decision, common across inputs. Count all work moves through halt. Require halting and wrong-length rejection with the same preparation. Input layout can be any fixed permutation of the slots. A transformed implementation may choose its own permutation. Each construction uses one control for the sequence, with constant additional states and tracks for a fixed source control. As in the parent, use sufficiently large fixed bounds before pointwise minimization.

## What the marginal counts force

Represent an address by its set $X$ of one digits inside $`[a]`$. For a nonempty set $J_0$ of $j$ data columns, put
```math
D_{J_0}(X)=\prod_{z\in J_0} B_z(X)-\prod_{z\in J_0} A_z(X).
```
Only $`j=1,2`$ will be needed. Singleton differences for the fixed columns are identically zero. For pairs involving a fixed column one can just multiply a singleton difference by the known bit. For any $`S\subseteq[a]`$ define an integer
```math
b_{J_0,S}=(-1)^{|S|}\sum_{Y\subseteq S}D_{J_0}(Y).
```
If $`a-|S|+j\le k`$ the sum compares two counts on the outside digits fixed to zero and all $`J_0`$ columns fixed to one. It vanishes. These are ordinary base counts, before adding complemented rows.

The parity twist and its inverse have the direct formula
```math
(-1)^{|X|}D_{J_0}(X)
=\sum_{\substack{S\subseteq X\\ |S|\le a-k+j-1}} b_{J_0,S}. \qquad (1)
```
Indeed first extend the sum to all subsets by the vanishing above. The multiplier of $`D_{J_0}(Y)`$ is $`(-1)^{|Y|}(1-1)^{|X\setminus Y|}`$, which leaves just $`Y=X`$. This also proves the suggested Fourier reasoning. Fixing up to $`k-j`$ digits kills the difference summed on each such face, hence kills each corresponding Walsh coefficient by signed addition. Full parity complements the frequency set. Equation (1) avoids normalization and controls the off-by-one at $`a-k+j`$.

Compute (1) modulo three. Since the true values are in $`\{-1,0,1\}`$, undoing parity and reading residues $`2,0,1`$ respectively gives the exact differences with their signs. For just the change bit, reduction modulo two already gives $`A_z(X)\oplus B_z(X)`$, with no parity factor required.

**Recovering the whole row.** If some $`D_i(X)\ne0`$, for any other data column $z$ the difference $`D_{\{i,z\}}`$ gives the value of column $z$ in the table having a one at $i$, up to sign. In detail,
```math
B_z(X)=
\begin{cases}
D_{\{i,z\}}(X) & D_i(X)=1,\\[0pt]
D_z(X)-D_{\{i,z\}}(X) & D_i(X)=-1 .
\end{cases} \qquad (2)
```
For $`z=i`$ use the sign alone. The other table has $`A_z=B_z-D_z`$. The digit and zero columns are read directly. If all differences vanish, (2) makes no assertion.

**Size bound.** Put $`d=a-k+1=\lceil a/4\rceil+1`$. The maximum number of terms per polynomial satisfies
```math
N=\sum_{i=0}^d\binom ai\le3^d(4/3)^a
=O(2^{H_2(1/4)a}),\qquad H_2(1/4)\lt0.812. \qquad (3)
```
The bound follows by weighting the binomial expansion with $`1/3`$. Here $`H_2(p)=-p\log_2 p-(1-p)\log_2(1-p)`$. Thus even with $`O(w^2)`$ polynomials, an $a$-bit mask per term and any fixed polynomial overhead in $a$, the total is $o(m)$. At the more general orders use the same weighting with $`p/(1-p)`$ for any fixed $`1/2-\epsilon\lt p\lt1/2`$ and $`0\lt p`$.

## Gate transfer

Extract the row digits by a balanced OR tree on the base row indicators formed by pairing signs. At each level OR the right-child signals. The total size is $`O(m)`$. For each data column evaluate the single-column polynomial modulo two by ANDs of the indicated digits and XORs built with a constant number of paid gates each. Gate each result with its signed pair's base indicator and OR. By (3) the polynomial and selector cost is $o(m)$. Use the resulting bit to toggle the payload pivot **before** passing the word to the source circuit. This leaves both address signs and both mirrors alone. On a valid word it changes precisely the required parity. On a malformed word toggling a payload bit cannot cure an address or mirror fault. Thus a source with $s$ gates gives a target with $`s+O(m)`$ gates. Interchanging the tables gives the other direction. Every payload bit is essential so the output cone needs at least $`m-1`$ binary gates.

## A one-head evaluator

The following layout will also permit fallback to an arbitrary source for the rows where (2) does not apply. Call a row changed if any entry differs. The set of changed rows can be marked during common preparation. All signs of a row have the same status.

1. First place the $I$ slots of changed rows in canonical order, each immediately followed by its matching $L$ slot. Next place the remaining $I$ slots and then the remaining $L$ slots. Their orders within these two segments are free for now.
2. Then place $J$ in canonical order with each bit immediately followed by its matching $K$ bit. Place $y$ last. This is one fixed input permutation. All parts may have marks on the prepared work tape, never on the input.

Prepare $G$ equal regions, where $G$ is the least power of two at least $a$. The first $`\log_2 G`$ digits index a region. Each has a strip of $`h=m/G`$ cells in local order, one cell for **every** base row assigned to that region with a presence flag for changed rows. Put the high digits of the region in its header. After each strip put a copy of the coefficient program, including a scratch area, a list of the column types and space for the checked column pairs. Include an additional strip for the two unchanged segments, with one mark per slot there. Its length is at most $`4m`$. A global sweep costs $`O(m)`$ by (3), even counting the $G$ copies.

During the first pass consume two matched pairs per present cell, one per sign. Check each equality and one-hot validity, marking the active cell and holding its sign. If a changed row is active, all remaining unchanged slots must be zero. Consume and check exactly those slots. Return to the marked cell. On the changed branch do the following.

* Mark the cells preceding it in its region's strip, **including absent cells**. The number of marks is the local binary index. Repeatedly scan just this strip. Keep every second old mark, starting at the second, and record the old parity as the next low bit, least significant first. A prepared run of $`\log_2 h`$ bit cells with a moving flag gives the number of rounds, even at index zero. Each update replaces the count by its floor half. Combine with the prepared high digits in the mask convention of (1). This costs $`O(h\log h)=O(m)`$ moves. No absolute position is queried.
* Consume the column pairs, checking both copies, uniqueness and sign. Evaluate (1) for the singletons and pairs needed in (2). For example, use a fixed order of all singleton records then all pair records. Mark the first nonzero column and the queried column on short lists. Include their binary names on records. Compare names and masks by shuttling within polynomial-size scratch areas.
* More explicitly, store a local copy of the address, selected names and flags in a workspace beside each term, initially blank. As the computation proceeds, copy this polynomial-length data **from one record to the next**, one bit at a time. Each trip is over a polynomial in $a$ cells. For a term, check containment of its mask in the saved digits by a finite scan, then add its prepared trit to the running residue if contained. Record boundaries, column changes and a final sentinel are marked. One can rescan the program a constant number of times for (2). This costs $`N\,\mathrm{poly}(a)=o(m)`$ moves. Leaving the address in a single remote header for every term could cost quadratically many moves in the program length.
* Read one payload bit per row cell on a global sweep, accumulating parity. Test the end marker, both saved signs and the requested entry. Reject any early marker, surplus input, invalid one-hot field or mirror error. All sweeps have prepared endpoints. Any rejected prefix can halt immediately.

This is a fixed finite control. It uses finite flags, bounded residues, delimited tracks and a constant number of scan procedures. In particular no table-dependent instructions are put in the control. If no changed slot is active, the untouched suffix begins at the two unchanged segments. One can reject on this branch for the decision restricted to changed rows, or use the fallback.

**Small remaining support.** If $`u`$ rows stay unchanged and $`uc=O(m)`$, pair their copies adjacently too, and store a full $c$-bit record beside each such row. Sweep these rows, check the paired bits and one-hot condition, and read the column pairs at the selected record. Finish with the same payload sweep and marker test. The changed branch can skip the added records when checking zeros. All motion stays linear. The usual [wrong-length pumping bound](https://github.com/amcnamara/research-complexity/blob/e4180948485b2484826cf739bcfc5386f9481363/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-closure/closure.md#prepared-work-head-movement) gives a matching linear lower bound for every layout.
