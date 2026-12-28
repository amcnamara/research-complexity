# Two mixed lengths of one table suffice for the rate implication

PRIOR · [Decision](../../../../../../OBLIGATIONS.md) · [Pinned rate claim](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/rates.md) · Conditional source comparison

**A language simulation plus a clock suffices for the implication from mixed counts to fractions.** The construction here changes the physical deadline and uses the same description at two lengths. It needs the local short loader. It gives no fixed slowdown valid at every word length for a given source and deadline. That stronger property belongs to the [two-table lemma](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/gate.md). This comparison concerns the implication and leaves independent review of that lemma to CHECK.

## The observable

Use the [CLOCK syntax](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language). Let $`A_e(j,a)`$ count distinct $j$-bit words with a legal path of $e$ accepting through tick $`H=2^a`$, including time zero. For a table $E$ of actual bit length $K$ put

```math
 T_E(\ell)=\sum_{2K+2j+h+2=\ell} A_E(j,h),\qquad
 W(\ell)=2^{\ell/2}/\sqrt{\ell}.
```

Indices are nonnegative. Assume $`M_\beta`$ for some $`\beta\gt0`$. One deterministic machine on $`(1^\ell,E)`$ returns an integer within $`O(W(\ell)\ell^{-\beta})`$ of the total in time $`2^{O(\ell+1)}`$, uniformly over valid tables at all sufficiently large lengths. We seek the [fraction guarantee](grid.md#what-the-procedure-receives) on $`(1^r,1^a,e)`$. Fix rational $`0\lt\epsilon\le1`$, put $`R=r+1`$, and take $`k=|e|\le\epsilon\log_2 R`$ and $`1\le H\le R^{1+\epsilon}`$.

Set

```math
 f=\lceil(1+\epsilon)\log_2 R\rceil+
    \lceil\sqrt{\lceil\log_2 R\rceil}\rceil,\qquad B=2^f .
```

Integer powers, bit lengths and integer square roots compute $f$ exactly. We only need sufficiently large $r$, so take $`f\ge3`$. Then $`B=R^{1+\epsilon+o(1)}`$ and $`(R+H)\log^c(R+2)=o(B)`$ for **every fixed** $c$. This avoids guessing the log power hidden in a simulation theorem.

## Make every shorter input settle

Apply [Gurevich and Shelah, Nearly Linear Time, §3 Theorem 2, p. 113](https://shelah.logic.at/files/130101/277.pdf#page=6) to **one** nondeterministic nearly linear time random access language. The cutoff on $k$ in the [grid application](grid.md#uniform-simulation-from-one-published-language-theorem) could exclude short words here when $`j=|w|`$ and $H$ are small. Use instead the self-delimiting input

```math
 (e,w,1^H,1^{(k+1)^2(j+H+1)}).
```

Require correct padding, a valid table, $`H\ge1`$ and some legal acceptance of $w$ by tick $H$. For length $N$ first check field lengths and padding with bounded scans and arithmetic saturating at $`N+1`$ before allocating anything large. Correct padding gives $`N=\Theta((k+1)^2(j+H+1))`$.

* Parse the unary rows including all head fields. Initialize at most $k$ tapes with $`j+H+1`$ slots each. A fixed random access program can afford $`O((k+1)^2)`$ operations per tick up to polylogarithmic factors in $`N+2`$. This covers scanning for one joint row, checking the state, reading **all** pre-move symbols and validating every move before writing and updating. A left move from zero invalidates even a row entering the accepting state. All positions and field values use $`O(\log(N+2))`$ bits. Test for success initially and after each legal step through $H$. Stop before any step $`H+1`$.
* The theorem gives a fixed nondeterministic multitape acceptor in time $`O(N\log^c(N+2))`$. Use the [same fixed clock cap and one-sided normalization](grid.md#uniform-simulation-from-one-published-language-theorem) with a possible increase in the log power. We need a language guarantee on words with some accepting path. Reproducing the number or timing of such paths would be another requirement.
* The wrapper forms this padded input internally by scans and binary counters, including writing the unary deadline from $a$. It also prepares a dummy string of $`f-1`$ zeros for the clock below. For all $`0\le j\le r`$, all this work, payload loading, simulation and phase changes together cost $`O_\epsilon((R+H)\log^{c'}(R+2))=o(B)`$. This bound includes $`j=0`$ and $`a=0`$. No padding is passed as an external word or as a longer unary argument to the deterministic estimator.

## A clock with an explicit endpoint

On a successful verification, run [José Félix Costa, Turing Machines as Clocks, Rulers and Randomizers, §5.3, Figure 12, pp. 144–146](https://revistas.rcaap.pt/boletimspm/article/download/3873/2912#page=26) on that dummy string with two fresh work tapes. Only its final halt can accept the wrapper. The figure gives the required transition count on $`0^n`$, $`n=f-1\ge2`$. There is a discrepancy in the [printed equation (2), p. 145](https://revistas.rcaap.pt/boletimspm/article/download/3873/2912#page=25). The sum beginning at $`i=1`$ would give $`1+2+\sum_{i=1}^{n-1}2^i+1=2^n+2`$. Use the diagram itself.

Three transitions consume the first two input symbols and place both work heads on marked origins, with a block of size one on work tape two. Starting in $`q_1`$ at those origins with block size $s$, the next zero costs

| Part of Figure 12 | Ticks | Effect |
|---|---|---|
| Enter $`q_2`$ and loop | $`1+(s-1)`$ | Consume the zero and scan the block, copying to tape three |
| Enter $`q_3`$ and loop | $`1+(s-1)`$ | Append $s$ symbols to tape two and return tape three to its mark |
| Return to $`q_1`$ and loop | $`1+(2s-1)`$ | Bring tape two back to its mark |

The block doubles and no head crosses its origin. Finally the first input blank costs one transition. The total is

```math
 3+\sum_{i=0}^{n-3}4\cdot 2^i+1=2^n=B/2,
```

with an empty sum at $`n=2`$. This corresponds to starting the printed power sum at two. Each diagram transition translates to literal joint rows by enumerating the fixed ordinary symbol combinations, holding unused heads stationary and adding the dedicated stationary blank triples. This adds no timer ticks. Finite interface work is already in the preparation allowance.

## Pay for the description and subtract

Use the [linear loader](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md#paying-for-the-payload-in-unary-syntax) based on the [address construction](https://github.com/amcnamara/research-complexity/blob/9b415c08615df37e88165c6129bac9bae40ccdfd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide/fields.md#a-linear-table-in-clocks-unary-syntax) as a premise. It preserves the input and writes a framed payload $`(e,a,f)`$ using binary numerals for both exponents. The fixed verifier, timer and loader use a single final accepting state. Charge **all** header counts, state fields, moves and stationary triples. For an absolute constant $`C_M`$ depending on these fixed programs the literal table $E$ has

```math
 K\le C_M(k+\log_2(a+2)+\log_2(f+2)+1)
 \le C_M\epsilon\log_2 R+O_\epsilon(\log\log(R+2)+1).
```

There is no field for $r$ and no copy of the unary padding in the listing. The compiler measures $K$ after listing. Neither cited machine theorem implies this description bound. A bound only of order $`k\log(k+2)`$ would allow $`2^K`$ to exceed every fixed power of $R$ near the longest admissible source.

For **all** lengths $j$ there is no acceptance by $`B/4`$. For $`j\le r`$ the words accepted by $B$ are exactly those counted by $`A_e(j,a)`$, and this set never grows thereafter. Indeed verification is sound independent of physical time, and a successful verification fits with the timer before $B$ uniformly on this range. Put

```math
 \ell_x=2K+2x+f+2,\qquad x\in\{r,r-1\}.
```

At $`j\le x`$ the physical budget is $`B4^{x-j}\ge B`$. At $`j\gt x`$ the term is absent or has budget at most $`B/4`$. Consequently

```math
 T_E(\ell_x)=\sum_{j=0}^x A_e(j,a),\qquad
 T_E(\ell_r)-T_E(\ell_{r-1})=A_e(r,a).
```

The logical deadline for **every** contributing word is $H$. For example let $`R=2^t\ge4`$, $`j=r-1`$ and $`H=R/2`$. A fixed scanner moving right on each letter and accepting on reading the first blank takes $`j+1=R-1`$ ticks, strictly more than $H$ and at most $`4H`$. It would contribute to a shorter term using logical deadline $`4H`$ in both sums of the parent. Here it contributes to neither. At length $r$ and $`H=R`$ the same scanner succeeds exactly on the inclusive final tick. Simply mapping its time $t'$ to $`P+Dt'`$ with positive setup $P$ and budget $`DH`$ loses that success. The internal language test retains it.

For $`i=0,1`$ the conversion of one mixed error unit is exactly

```math
 \frac{W(\ell_{r-i})}{2^r}
   =2^{K+1-i}\sqrt{\frac{2^f}{\ell_{r-i}}}.
```

Take the difference of the two estimates, clip to $`[0,2^r]`$ and divide by $`2^r`$. Both lengths are $`2r+O_\epsilon(\log R)`$, so the common accuracy onset applies and the two absolute errors add to at most $`O_\epsilon(R^{-\beta+(C_M+1/2)\epsilon+o(1)})`$. This gives $`F_\epsilon`$ whenever $`(C_M+3/2)\epsilon\lt\beta`$. The coefficient can differ from the parent's. Cap input fields as in the [rate statement](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/rates.md#start-with-uniform-mixed-totals) and stop outside $`\ell_r\le4R`$, an eventually inactive test. Listing, both complete calls, reading the integers and dyadic output fit $`2^{O(R)}`$.

## Coverage

[Cutoff.lean](Cutoff.lean) checks the timer recurrence and the two-length identity for arbitrary counts under the stated lower and upper timing hypotheses. Its zero budget for an absent term is harmless because the wrapper cannot accept initially. Lean 4.19.0 with the [same Mathlib revision](grid.md#checks-and-limits) reports only `propext`, `Quot.sound` and `Classical.choice`. [cutoff.py](cutoff.py) checks the diagram arithmetic for $`2\le n\le120`$, the excess in (2), exact rounding and 2,240 adjacent-length cases. It also tests failure at first success exactly $`B/4`$ or one tick after $B$. The diagram reading, machine compilation and asymptotic comparison are hand deductions.

```sh
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-rates
python3 -B "$D/cutoff.py"
node graph/github_math.cjs "$D/mixed.md"
(
  cd lean || exit
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$D/Cutoff.lean"
)
```
