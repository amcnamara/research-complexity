# Rank of separating readings on equivalent required words

**Confirmed for both assigned assertions.** Take the [registered grid and corner promises](../../../../MODEL.md#the-registered-test), with $`N=2dw`$. Let $a$ be the ordinary rank of the matrix of differences of simultaneous affine readings on pairs of required encodings of the same array. Each reading is nonnegative on the projected polytope and strictly rejects its designated forbidden word. For absolute $`c,\eta\gt0`$, all sufficiently large integers $m$ and $`4m\le r`$,

```math
 a m^3(\log_2 m)^2\le cN\quad\Longrightarrow\quad s+1\ge 2^{\eta m}.
```

For polynomial $s$ this forces $`a=\Omega(N/((\log_2 k)^3(\log_2\log_2 k)^2))`$. These are bounds for arbitrary real lifts with $s$ inequalities, free equations, affine projection and possibly unbounded fibers. The proof uses no approximation, coefficient bound or charged random resource. Other corners remain free.

**Separate finding.** The [alternative derivation](signed.md) replaces the cubic factor in the hypothesis by $`m^2`$ with the same two logarithms. This gives a corresponding square on $`\log_2 k`$ in the polynomial consequence. This additional estimate is a reviewer's derivation, pending its own independent review. The pinned result can be checked without it.

## Scope and exposure

I reviewed [cc-adversary, slots.md](../cc-adversary/slots.md), equations (1) and (2), and the steps it uses in [reservoir.md](../cc-adversary/reservoir.md) at `ab3707738a9c7303175a653134b6c06bdcc4baf1`. The 22 files of the pinned parent directory and result record matched their hashes. The SHA-256 digests for `slots.md` and `reservoir.md` are `3454759db0346533b43d5acb73b95694b2d7020950c39e7e55e3e31f2b04e3c6` and `d86de0486e8c5b89cc1a22fa835a09a08ce90ccebf882786e175d49c07270f3c`. The [model](../../../../MODEL.md) at that revision has digest `8a44bb0aca026336d09dd6d348f00e4dceab0cfcbfefc7059cd048aaa67ac79b`. Other claims in that directory are outside this verdict.

This is a reused reviewer. I previously handled the moment, scale and [common-space dimension](../cc-check-dimension/review.md) checks. I knew earlier carry, reflection, table and grid arguments, and had seen filenames, links and commit subjects. I had no known prior reading of this precise proof when recording the statement-only test. The frozen record in the [result](../../results/cc-check-equivalent.json) gives the exposure and plan. I tested the lowest and highest carries, arbitrary decoded terms, parallel changes, large padding ratios, shared witnesses and high polynomial degrees. For the separate proof I use [table.md](../cc-check-dimension/table.md) at `9e6269f1dd4ebb3900026e54c5b1d29103d9796e`, digest `5f9fc7427114e0365e63fad2c327c823f7967cacc0748b74e2b77c0c35c85338`.

## Audit of the pinned proof

**Rank and choice of readings.** Fix all readings together first, with any offsets or scales. The [decoder calculation](kernel.md) identifies $a$ exactly with the dimension of the simultaneous response to the real decoding kernel. A matched pair of bits on zero gives one generator. A scaled clique and a change to just one of its edges give every adjacent carry, including the bottom one. Thus the case $a=0$ leaves arbitrary decoded affine readings while all switch errors vanish. Many parallel columns contribute only their common dimension. No separation margin is used.

**Selecting positions.** In each round, for a position left over, failure of spanning permits appending its vector. An expansion coefficient of magnitude above one permits replacing the corresponding family member and strictly increasing volume. Both changes respect distinct positions. No such inference is needed about unused vectors at an already taken position. In the parent's notation $`R=8g(t-b)`$ and $`B_0=\lfloor w/W\rfloor`$, with $`g=\binom{4m-1}2`$. Because $`t-b,W=O(\log m)`$ and $`w\ge d`$, some block loses at most

```math
 \frac{Ra}{B_0}=O\left(\frac{a m^2\log^2 m}{w}\right)
         =O(c k^2/m)
```

positions. Choose $c$ to make this at most $`k^2/(16m)`$. With $`k\ge12m`$, the random-order independent-set bound is at least $`(1/(12m)+1/(8m))^{-1}\gt 4m`$. This works even when $r$ is arbitrarily large relative to $m$.

Each of at most $`2g(t-b)`$ switches gets four distinct rounds. For each sign, orient two rounds by that signed expansion. A switch of measured value $z$ with coefficient $c'$ in the expansion can decrease the reading by at least $`c'z`$ because $`|c'|\le1`$. This holds simultaneously for every row at the chosen starting endpoints. Only the alternative endpoints used to bound the starting value may depend on the row.

**Genuine encodings.** The filler construction uses at most $`78+24m+\binom{2m}{2}`$ cliques. The mate of one of two labels from different pairs forces one hit, with at most one more. The marker supplies the first hit in the other cases. Every edge has positive low background. In the compensated sum each variable occurs once, including those absent from the variable mask. Edges between a variable and the padding are fixed at one. The helper and marker group has internal and padding multiplicities $`2m`$, while padding pairs have $`2m+1`$. A fixed addition at bit $t$ can use the odd bit on the negative side and the next even multiple on the positive side. Even the carry ending at positive bit $t$ leaves these digits clear. This accounts for all edges without enlarging the block to depend on $k$.

**Price and normalization.** The trade has loss one by cancellation of all terms affine in membership. The added tight masks cover its two positive edges. The new entries on changing edges lie between zero and $`T+1`$, with no error at the top digit. The other entries agree with the compensated fixed bits. The whole forbidden array has negative homogeneous loss. If $`x_h`$ is a positive price minus its scaled top price, then $`x_t=0`$ and

```math
 2|x_h|\le |x_{h+1}|+|(E_h)_y|+|(D_h)_y|.
```

Summing over lower levels and changing edges bounds the total error by the sum $`w_y`$ of absolute switch readings. The anchor has initial value at least $`2w_y`$ by validity on all discounted variants. Thus strict rejection gives the parent's positive trade reading and tight-list inequality. In particular $`q\le g+5`$ and $`T\ge4(g+4)L`$ imply $`T/2-qL\ge L`$. Dividing by the maximum reading on disjoint and tight masks is safe since the trade reading is positive and uses only these masks. In this normalization the trade reading is at most two.

The augmented tight basis includes the affine coordinate. Maximal volume gives coefficients bounded by one, so every tight reading is below $`2/L`$. For adjacent disjoint masks, swap two other common labels to different variable hits. The three independent swaps give a quadratic with zero third mixed difference. Six of its eight values are tight, bounding the adjacent difference by $`12/L`$. At most $m$ steps connect any two disjoint masks. For $`L=100m`$ the maximum must occur on a disjoint mask and the minimum there is at least $`0.88`$.

**One table.** Use $`l=\lfloor(m+1)/4\rfloor`$ and first-label choices on $`4l-1\le m`$ pairs. Pad columns by neutrals. Each column is the same word across all rows, with a single fixed preimage. Farkas applied to the nonempty lift gives at most $`s+1`$ nonnegative products on the table including the nonnegative constant. Equation residuals vanish. Every product is at most one on the disjoint and singleton events. With their uniform means $`E_0,E_1`$, half the former mean of the table minus the latter is at least $`0.44-2/L`$.

[Braun, Fiorini, Pokutta and Steurer, v3, 16 May 2014, Lemma 4, equation (5), p. 10](https://arxiv.org/pdf/1204.0957v3#page=10) at parameter one half bounds this difference for each product by $`2^{-\Omega(l)}`$. Extend the factors by zero outside the specified subset size if necessary. The norm only involves the two events. Alternatively, the [elementary partition argument](../cc-check-dimension/table.md#an-elementary-check-of-the-exponential-estimate) bounds $`E_0-18E_1`$ for each product by $`4(2l+1)2^{-l/32}`$, while the table gives at least $`0.88-36/L`$. Either argument proves the pinned exponential bound.

Finally if $`s+1\le Ck^D`$, choose $`m=\lceil B\log_2 k\rceil`$ with $`B\eta\gt D`$. Since $`n=\Theta(k)`$, this covers every fixed polynomial in $n$. Eventually $`4m\le r`$ and $`2^{\eta m}\gt Ck^D`$. Contraposition gives the claimed rank lower bound with the allowed polynomial-dependent constant.

## Comparison and next decision

The [published product inequality](https://doi.org/10.1287/moor.2014.0694) prices a table once constructed. [Awerbuch and Kleinberg, Proposition 2.2](https://www.cs.cornell.edu/~rdk/papers/OLSP.pdf#page=4) supply the determinant exchange for a spanning set. The restriction to exchanges at surviving positions is essential here. [Hrubeš and Talebanfard, v1, Theorem 1](https://arxiv.org/pdf/2105.11996v1#page=3) concern general upper and existential lower bounds for complete Boolean colorings. Here the coloring is partial and fixed, with an additional parameter measuring responses to equivalent words. The earlier [common-space check](../cc-check-dimension/review.md) charged the full observation dimension. Taking differences now leaves all affine decoded prices free.

I searched program and historical records on equivalent encodings and common readings, the semantic paper index, academic title and citation data, and public primary sources. I checked references and citing records under the arXiv and journal identifiers of the product and separation papers and the conference and journal DOIs of the exchange argument. The local history index reported staleness. The academic graph has partial computer science coverage through 10 November 2026, arXiv metadata through 29 December 2026 and Crossref links through July 2026. Some reference lists were empty and a broad title search hit a memory limit. The narrower identifier searches succeeded. I used the linked versions without reconciling all editions. Priority remains open.

**Decision.** Retain the pinned rank bound. Check the scheduled signed version separately, especially simultaneous deadlines and the four-class count. Even a rank near $N$ is polynomial. The missing implication is a cost for implementing those many responses with the same physical inequalities. A useful further test is to require that the rows arise from nonnegative combinations of the same slack coordinates on every equivalent-word pair, then try to force more coordinates than ordinary rank detects. There is no unrestricted separator lower bound here.

## Verification and replay

The pinned Python checks passed 7,920 compensated readings, 9,072 padded switches, 1,452 discounts and 15 budgets. [The fresh stress test](padding.py) uses $`m=4`$ and $`r=16,64,1024`$. It checks every background edge, including 4,717,056 at the largest size, and 84,645 multiplicities per size with identical outside signatures grouped. It tests 1,224 collinear switches with rapidly growing prices, two signs and a row with only decoded terms. The starting orientations of 4,896 disjoint blocks are fixed across these rows. This tests the local price and discount implications without assuming the synthetic rows separate the whole promise.

The [additional finite checks](verify.py) and [their counts](signed.md#separate-verification-limits) test the tighter budget. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound` for the four pinned and seven new theorems. The pinned Lean file covers scalar padding, orientation, marker and anchor calculations. The additional proofs cover the [kernel inclusion](Kernel.lean), [round assignment](Schedule.lean) and [digit expansions](Digits.lean) under explicit hypotheses. Realization of the masks, volume selection, global bounds, Farkas transfer and final table argument remain mathematical proofs by hand or cited results.

Run from the repository root.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-check-equivalent
p=${d%/*}/cc-adversary
rev=ab3707738a9c7303175a653134b6c06bdcc4baf1
git show "${rev}:$p/slots.py" | python3 -B
python3 -B "$d/padding.py"
python3 -B "$d/verify.py"
node graph/github_math.cjs "$d"/*.md
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Kernel Schedule Digits; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1
  done
  git show "${rev}:$p/Slots.lean" |
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
)
```
