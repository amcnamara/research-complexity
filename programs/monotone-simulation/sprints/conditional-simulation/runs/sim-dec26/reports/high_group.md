# Paying for negative leaves with a group already above threshold

**Supervisor candidate for [reuse](../../../../../OBLIGATIONS.md).** On TABLE's fixed layout, it suffices to charge negative leaves in the data groups alone. Allow any constant times the size of **one whole group** across them. A proof can use every negative on the dummies and reserve. It can also use all zeros of several data groups. The copy needs one extra AND gate. The family conclusion still requires a successful signed entry for every subfamily. Ordinary polynomial size has not supplied these entries.

## Fixed layout and claim

Use [TABLE's fixed outside graph](../tickets/sim-table-terminal/fiber.md#the-test) at 09cc567bc1357a7ca59983b40f09c85052048c43 with [TABLE's correction](../tickets/sim-table-adversarial/reserve.md#correction-to-the-earlier-reserve-estimate) at 609420ca1f4677e205d6451dab5fbe5a19251dc8. The original estimate $`D/(r+g)\to\infty`$ fails for allowed exponents three and four. The correction uses a weight guard and the original small negative price. This argument uses the corrected dimensions and leaves the entire reserve unchanged. The separate [positive count decoder](../tickets/sim-table-terminal/decoder.md) can be used with all its gates paid. The current independent check of that decoder excludes this argument.

At old order $`v`$ let $`r=\binom v2`$ and let HC mean a clique of order $`\lceil v/2\rceil`$. Take $`V=v^p`$ for a fixed integer $`p\gt2`$, $`N=\binom V2`$, $`w=\lfloor N/2\rfloor`$, $`g=\lceil\sqrt{\log_2 N}\rceil`$ and $`q=w+g`$. Use

```math
 D=2d,\qquad d=\left\lfloor\frac{\lfloor V/2\rfloor}{2(r+1)\lceil\log_2 V\rceil}\right\rfloor .
```

These dimensions occur in the cited layout by choosing a fixed $`\gamma\gt 2/p`$. The graph has $`r`$ matching groups of $`D`$ positions. The represented edge is present above $`d`$ highs. With all other fixed links in place the physical label is HC of the represented graph, independently of the reserve and dummies. A lift of a word $`x`$ of weight $`a`$ uses $`d+x_i`$ uniformly chosen highs per group, independently across groups, the first $`r-a`$ dummies high and the reserve low. Its weight is $`w`$.

Consider any distribution on true words of weight $`a`$ and one signed entry of size $`S`$. Use binary AND and OR on genuine input rails, counting all gates including unary input NOTs. Depth, fan-out and sharing are unrestricted, constants and wires free. Require rejection on every false layout word of weight $`q`$. Let $`\rho`$ be the probability over the word and lift of an accepting proof using at most $`C D`$ distinct negative data positions, for fixed $`C\ge0`$. Choose one such proof from the lift alone whenever possible. A proof takes both children at AND, one true child at OR and uses true leaves. There is no negative limit outside the data groups beyond the size charge.

For every sufficiently large $`v`$ one positive circuit of size at most $`S+1`$ rejects every false word $`y`$ with $`\lvert |y|-a\rvert\le g`$ and accepts mass at least

```math
 \frac{\rho\,e^{-4C}}{2T},\qquad
 h=\lceil4C\rceil,\qquad m=2g+h,\qquad
 T=r\sum_{j=0}^{h}\binom{r-1}{j}. \qquad (1)
```

Here $`d-1\ge m`$ eventually. The earlier bound $`\lfloor\lfloor V/2\rfloor N^{-\gamma}\rfloor`$ is $`o(D)`$ at the stated exponents.

## One copy with fixed guesses

Choose an index $`c`$ and a set $`J`$ of at most $`h`$ other indices. These give exactly $`T`$ choices. The output is the AND of $`y_c`$ with one copy of the entry under the following substitutions, all chosen before seeing the word.

* In group $`c`$ place $`d+1`$ uniform highs. Choose $`m`$ uniform distinct marks among its $`d-1`$ zeros. Give those marks both rails zero.
* In each group in $`J`$ place $`d`$ uniform highs. Keep the whole group fixed.
* In every remaining group choose a uniform live position, then $`d`$ uniform other highs. Supply the live position with rails $`(y_i,0)`$.
* Make the group choices independent. Keep the dummies and reserve as in the lift. Give genuine constant rails to all fixed unmarked positions.

If the guard passes, the represented word is $`y'=y\setminus J`$, treating words as sets. The physical positive count is $`w-a+|y'|`$. Throughout the stated interval,

```math
 0\le a+g-|y'|\le 2g+h=m . \qquad (2)
```

Raise this many marks. The distinguished group stays above threshold. The resulting genuine rails dominate those supplied to the copy and the total is precisely $`q`$. If $`y`$ was false then $`y'`$ is false by monotonicity. Upper rejection and positivity in the rails give rejection by **each** copy. Words failing the guard are already rejected. This uses no assumption at intermediate physical weights.

## A common experiment despite different proofs

Fix a true $`x`$ and a pair of guesses with $`c\in x`$ and $`J\cap x=\varnothing`$. The positive positions in the experiment have exactly the lift law. In an ordinary group each set of $`d+x_i`$ highs has the same number of choices of the live position by symmetry. Conditional on the lift, the live position is uniform among the positions with value $`x_i`$. The marks at $`c`$ are uniform among its zeros. All choices remain independent between groups.

On a successful lift write $`z_i`$ for the number of distinct requested negatives in group $`i`$. For the fixed compatible pair the conditional chance of retaining this proof is

```math
 \frac{\binom{d-1-z_c}{m}}{\binom{d-1}{m}}
 \prod_{i\notin x\cup J}(1-z_i/d). \qquad (3)
```

Indeed all positive leaves survive. A negative in a high group outside $`c`$ is never at a live high. Even a fully read zero group causes no loss if included in $`J`$.

For the **count** of good guesses on this lift take $`J=\{i\notin x:z_i\gt d/2\}`$. Since $`\sum z_i\le2Cd`$ this costs at most $`h`$ indices. The remaining product is at least $`e^{-4C}`$ by $`\log(1-u)\ge-2u`$ for $`0\le u\le1/2`$, with natural logarithm. Also $`a\ge\binom{\lceil v/2\rceil}2=\Omega(r)`$. Thus some $`c\in x`$ has $`2m z_c\le d-1`$ by averaging, since $`4mCd\lt a(d-1)`$ eventually. The chance any mark hits that group's requested negatives is at most $`m z_c/(d-1)\le1/2`$.

For each fixed pair restrict the input sum to compatible words and integrate (3) over the same lift law there. Other words contribute nonnegative mass. Summing these lower bounds over pairs counts every success at least once with factor $`e^{-4C}/2`$. Taking the best fixed pair and fixed draws gives (1). No choice made from the proof is executed inside the circuit.

More generally (3) suffices if some compatible pair has value at least $`N^{-B}`$ on a successful event of inverse-polynomial probability, for fixed $`B,h`$. For example one can allow $`O(d\log r)`$ total negative data positions when at most $`h`$ zero groups use more than half their zeros. The product is then inverse polynomial and the same averaging for $`c`$ works since $`m\log r=o(r)`$. Without control of the number of fully read zero groups, $`h+1`$ such groups kill (3) for every compatible guess. This is a limitation of retaining that proof.

## Consequence and checks

Suppose for every weight and every nonempty subset of its true words we have an entry of size at most $`N^A`$ with $`\rho\ge N^{-L}`$ under the uniform law on that subset, with common fixed exponents and $`C`$. Apply (1) repeatedly to the uncovered words. At most $`\lceil2T e^{4C}N^L(r+1)\rceil`$ copies per weight leave fewer than $`2^r e^{-(r+1)}`$ uncovered words. OR their outputs over all weights of a band of at most $`g+1`$ consecutive weights. Every constituent rejects all false inputs there by (2). Including the OR gates the total price is at most $`(g+1)\lceil2T e^{4C}N^L(r+1)\rceil(N^A+2)`$. This gives a common degree for all starts. The [interval selector](../tickets/sim-check-intervals/review.md) would use $`\lceil\log_2\lceil r/(g+1)\rceil\rceil`$ NOTs on the full native cube. This remains conditional.

[HighGroup.lean](HighGroup.lean) verifies the finite subset restoration given upper soundness, the heavy-group bound and the averaging step given its sum inequality. Lean 4.19.0 with Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b, trust zero and warnings fatal used only propext, Classical.choice and Quot.sound. [The finite test](high_group.py) checks 307,591 upper completions, 2,586 conditional rates including 238 rescues of a fully requested zero group and 496 cases with no surviving choice of marks in the selected high group. The lift distribution, asymptotic estimates and circuit composition are hand arguments. Independent review and priority remain open.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports
python3 -B "$dir/high_group.py"
export LEAN_PATH=$(printf '%s:' "$project"/.lake/packages/*/.lake/build/lib/lean)
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/HighGroup.lean")
```

Set `project` in the shell to the absolute root of a built project using the stated Mathlib revision.
