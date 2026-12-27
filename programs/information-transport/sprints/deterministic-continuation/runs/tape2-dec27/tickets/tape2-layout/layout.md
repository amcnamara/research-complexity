# One exact machine for the two-level source and all short final blocks

**LAYOUT · [reuse](../../../../../../OBLIGATIONS.md) · candidate hand proof.** On the historical family a fixed deterministic machine can earn acceptance **before** it reads a whole final block. It pays to predict the earlier input and keeps a lossless description for every possible fallback. The time bound holds on the stated YES inputs. The decision is exact on the entire domain.

## Statement

Use the [sprint model](../../../../SPRINT.md) with no signal. One fixed finite control and finite work alphabet, a blank two-way work tape, one local work head and a pausable forward input in increasing address order with permanent marker. One answer at halt, with every step charged. Take any fixed threshold function $S(n)$ computable in polynomial time in $n$ with, eventually,

```math
N=2^n,\qquad \ell=\lceil\log_2 n\rceil,\qquad
256n\ell\le S=S(n)\le n^2 .
```

No header, length, advice or reset is supplied. The machine can depend on the threshold rule. In particular take $S=n^2$. An arbitrary changing threshold can instead be an explicit self-delimiting input before the table, at the cost of reading and storing $O(\log S)$ bits. The table-only result uses the fixed rule.

Use the [historical source](https://github.com/amcnamara/research-complexity/blob/1ae9ef5f800ba2efa2b2a06691c092dcbf8a1a58/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/reports/2026-12-27-104544-chunks.md). Set

```math
\begin{aligned}
k &= \lfloor(S/(256n))^{1/3}\rfloor, &
a=2^f &= 2^{\lceil\log_2(nk/\ell)\rceil}, &
q=2^j &= 2^{\lceil\log_2(k\ell)\rceil},\\[0pt]
t &= aq, & P &=tq, &
e &=\lfloor S/(16n)\rfloor .
\end{aligned}
```

Write $d$ for the largest power of two at most $`S\ell/128`$. For each of the $t$ low pairs $s=(x,y)$ there are $q$ seed bits $`V_s[z]`$. Read the high address $u$ as coefficients of a polynomial over the field with $a$ elements, evaluate at $x$, regroup the result as coefficients over the field with $q$ elements and evaluate at $y$. Use polynomial bases, high zero padding and fixed coefficient and bit orders. Call the resulting index $`c_s(u)`$. For fixed $s$ it is binary linear in $u$ since evaluation at a fixed point is linear and the base changes here are regroupings of bits. Set $`Z(ut+s)=V_s[c_s(u)]`$, interpreting $s$ in low address order.

For **every** seed and every table agreeing with $Z$ except at at most $e$ positions before the last $d$ bits, with the last $d$ bits wholly arbitrary, the machine accepts in

```math
O(Nq)=O\!\left(N(S/n)^{1/3}\lceil\log_2 n\rceil\right)
```

steps through halt, using only $`\mathrm{poly}(n)`$ distinct work cells. This covers every seed simultaneously and both [last-bit continuations](https://github.com/amcnamara/research-complexity/blob/98b2044922641fc50fe29aaeb3e59590d0fe6f0b/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/reports/2026-12-27-114544-last-bit.md). The machine may test all monic irreducible polynomials of the two degrees. Thus it needs no advice about which such polynomials were used. The bit and coefficient conventions can likewise range over a fixed polynomial-time enumerable list of polynomial cardinality with the same gate bound.

At the cut immediately after advancing off the prefix of length $N-d$, the certificate and a row of blank marked cells are ready. From this **same configuration** all $2^d$ fillings take $d+O(1)$ steps, at most $d-1$ work moves and $d-1$ symbol changes, and no read of prefix data. From the cut before the very last bit both choices take constant time with zero work moves and zero changes. Absolute head displacement is bounded by the span of the polynomial workspace. Total moves and changes separately are bounded by the time estimate. The earlier retention alternative allows this superlinear prefix time.

## Why the certificate is sound

Use binary AND and OR, unary NOT, free input and output wires and unrestricted fan-out. Either treatment of constants works. Here are the details of the slack calculation, adapting the [selector check](https://github.com/amcnamara/research-complexity/blob/0d93f461d23574e6d8f96f8c7692c1f90ac635f3/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-check-cuts/proof.md). We have $`P\lt8nk^3\ell\le S\ell/32`$, $`f,j\le2\ell`$ eventually. Polynomial multiplication at width $b$ uses $b^2$ binary products, at most $b^2$ XORs to collect coefficients and at most $b^2$ XORs for reduction by the fixed modulus. One more coefficient addition costs at most $b$ XORs. Four gates per XOR suffice. Thus Horner evaluation at both levels costs at most

```math
13\left(\lceil(n-f-j)/f\rceil f^2+\lceil f/j\rceil j^2\right)
\le26n\ell+156\ell^2\le S/8
```

eventually. Let $`h=2^{\lfloor\log_2\ell\rfloor-1}`$, so $`\ell/4\lt h\le\ell/2`$. Both $P$ and $d$ are divisible by $h$ eventually. Prepare all $2^h$ low functions of $`\log_2 h`$ input bits by multiplexer trees, using three gates per switch after sharing the input negations. Use a library for the low selector bits of $`(s,c_s(u))`$ and, if necessary, a separate one for the low address bits of the patch. This costs $`O(h2^h+\log(Pd)+1)=o(S)`$ including two paid constants. The remaining two trees together cost at most

```math
3(P+d)/h\lt(3/8+3/32)S.
```

The first tree realizes arbitrary $V$, and the second realizes the prescribed last $d$ bits. Toggle up to $e$ exceptional prefix entries by XOR with exact address minterms, costing at most $`(2n+3)e\le3S/16`$. Select the patch when the high $`n-\log_2 d`$ bits are all one. This costs at most $n+4$ more gates. The total is at most $`(25/32+o(1))S`$. A fixed implementation may check the explicit construction cost and disable the shortcut on any small lengths where it does not fit. Thus an arbitrary prefix within the claimed distance suffices independently of the last block.

## Lossless comparison without knowing the length

For a trial parameter $m$ take the candidate projection at that length and a mutable seed initially zero. A smaller input address has leading zeros at that width. Predict each bit from its seed cell. Whenever wrong, replace the cell by the observed bit. On any interval with a fixed true seed and $E$ errors the number of mistakes is at most

```math
P_m+2E .
```

Indeed one cell contributes at most one initial difference from the truth, and each corrupt occurrence can affect the transitions entering and leaving it. Sum over cells. This holds from every starting position and permits missing, repeated or constant projections. [Predict.lean](Predict.lean) checks the bound using the distance to the closest fixed seed.

Store every maximal run of correct predictions by its interval, model and seed, and store each mistake literally. These pieces are an exact record even when the model is wrong. Stop a trial immediately after the first mistake exceeding $`P_m+2m`$. Keep its pieces and start the next trial on the **unread** part. The true model never exhausts this allowance since $`e\le n`$ when $m=n$. A trial consuming $H$ bits uses $`O(Hq_m)+\mathrm{poly}(m)`$ steps plus polynomial bookkeeping for the records. To see this apply [the batch comparison](batch.md) between mistakes, discarding any unfinished batch at a mistake. Even the extra work for every restart is polynomial because of the mistake limit. Here $`j_m\log(m+2)=O(q_m)`$ uniformly. Indeed $`q_m`$ is within a factor of two of $`k_m\ell_m`$ and $`k_m\ge\lfloor\ell_m^{1/3}\rfloor`$, so $`\log_2 q_m=O(k_m)`$.

Keep the first input bit literally. Phase $r$ covers addresses $`[2^{r-1},2^r)`$. For small phases use raw recording. For each other phase reserve the last $`d_r`$ positions for raw recording, computing this number from the threshold at $r$. On the rest of the phase run the following trials.

1. List all candidate dimensions $`r\le m\le r^2`$ in nondecreasing order of $`q_m`$, including all allowed basis choices at each. The list has polynomial size in $r$. For the fields, trying the monic polynomials and testing divisibility by smaller monic polynomials takes polynomial time because $`f_m,j_m\le 2\ell_m`$.
2. If needed, generate further dimensions $`r^2\lt m\le2^r`$ one at a time in increasing order. If exhausted, store the remainder literally. Do not generate this second list in advance.

Skip dimensions outside the enabled range. For the explicit threshold input variant, use that threshold at each candidate dimension that permits it. The true dimension is always enabled on the claimed large inputs. An unexpected marker inside a phase means a non-power-of-two length, handled by the fixed format convention.

For a fast input of actual dimension $n$, all phases except the last are entirely before the true reserved block. The last phase predicts only up to the true cut. Whenever $`n\le r^2`$, either the first list reaches the true trial and cannot pass it, or an earlier trial finishes the phase. Thus each predicted bit pays at most a constant times $q_n$ in the leading term. This reasoning allows a wrong model to finish a phase without correction. When $`n\gt r^2`$ all such phases together have at most $`2^{\sqrt n+1}`$ bits. If the true dimension is in the second list, no trial past it is needed. If $`2^r\lt n`$, literal recording even of the entire phase costs only polynomial space in $n$. Hence on the fast inputs all tried parameters, trial counts, piece counts and lengths of literal records are bounded by polynomials in $n$. The combined time bound before the certificate checks is

```math
O(Nq_n)+2^{\sqrt n+1}\mathrm{poly}(n)+\mathrm{poly}(n)=O(Nq_n).
```

The active batch workspace lies against a delimiter, separate from the log. Keep the log on the other side. Its full length can be traversed at each trial, mistake or phase change in polynomial total time on these paths. Within a trial the repeated group setups access only the active parameters and workspace. In particular they never scan the history. All arithmetic outside those repeated comparisons uses polynomially many bit operations on polynomially many cells, so even walking the full used span per bit operation costs polynomial time.

## Checking a possible end without unpacking

At the proposed cut of phase $r$, compare the **whole prefix** to each enabled target projection at dimension $r$. For each target seed cell count the zeros and ones among the visits to it. A literal piece contributes directly. For each other piece and each pair of source and target cells count addresses in the piece mapping to that pair. The stored source seed supplies the bit to add to the target histogram.

Each cell condition fixes low slot bits and imposes binary linear equations for the index at that slot. Pad or fix leading bits by zero according to the dimension on which the piece was made. Split the interval into at most $2r+1$ aligned dyadic intervals by its binary end paths. Each fixes a high prefix. The simultaneous equations have either zero solutions or $`2^{r-\rho}`$ for coefficient rank $`\rho`$, by binary elimination. All dimensions, ranks, loop counts, and bit widths of totals are polynomial in $n$ on the proposed fast inputs. The sum of the smaller counts over the target cells is exactly the minimum Hamming distance, since each cell chooses its majority independently. Missing cells cost zero. This check also works when a stored trial's slots, basis, seed or dimension disagree with the target's.

Prepare the flag saying that some distance is at most $`e_r`$ and the gate allowance holds. Finish all of this **with the last prefix symbol still under the input head**, already accounted for. For example, finish prediction one bit early and enter this symbol as one more literal. Advance onto the first reserved bit with the flag in control. For the first $`d_r-1`$ bits write one literal per marked cell and move right. At the terminal mark carry the last bit in control and advance without a work move or edit. On a marker and a positive flag, accept immediately. On a further symbol append the held bit to the raw log and start the next phase. A marker with a negative flag triggers the ordinary exact fallback, never a rejection solely for failing the shortcut.

The log, including all raw blocks and any held bit, can reconstruct the complete table in order. On fallback enumerate circuits at the exact threshold and compare their outputs at every address. This halts, for example within $`2^{O(S\log(n+S))}\mathrm{poly}(N,n,S)`$ steps for the fixed rule, since even the finite trial caps, tapes and full reconstruction are polynomial in $N$ for arbitrary valid inputs. Tiny lengths may use this procedure directly. There is no comparable fast guarantee on fallback. The successful comparison costs already include all prospective end checks, including those followed by more input.

## Boundary and replay

The only fast verdict established is YES. The historical lower estimate $`\Omega(Nk)`$, if valid, is consistent with this deterministic upper bound within a factor $O(\ell)$ on its own law. The argument supplies no such upper bound on general crossed answers, on all of MCSP or at a fixed positive threshold exponent. The gain over checking one witness by general evaluation comes from the affine structure at each slot and the ability to count intersections of the resulting address sets exactly.

[Predict.lean](Predict.lean) checks `changes` and `quota` using `propext` and `Quot.sound`, and `certificate` with `Classical.choice` as well. These concern lists grouped by cell, the number of prediction errors and the exact optimum over binary seeds. [predict.py](predict.py) compares histograms to direct counts and the decision distance to brute force for 4,096 small word and model pairs. It checks lossless reconstruction and histograms across 768 phases, including 254 with two failed models. It samples 70 gate budgets. Machine timing, gate construction, affine counting and the passage to the actual source are hand proofs.

```sh
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout
python3 -B "$d/predict.py"
here="$PWD/$d"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -j2 -DwarningAsError=true "$here/Predict.lean")
node graph/github_math.cjs "$d/layout.md"
```
