# Two table intervals per path

[REDESIGN](../../../../../../OBLIGATIONS.md) · Candidate hand proof · [Earlier finite count](https://github.com/amcnamara/research-complexity/blob/268afee125d8b30dc3c20886c472c831c001a216/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/marked_layers.md)

Let $`n\ge2`$, $`h=2^n`$, $`D=2n`$ and $`N=h+D`$. On arbitrary $n$-bit addresses $`x,i`$ and an arbitrary table of $h$ bits indexed from zero, compute $`[x=i]V_i`$. Every layer reads one fresh wire. Every path reads every wire once with no jumps. The seed, layer and current state determine the wire, whose reply determines the next state. Charge all control in maximum width $W$ over layers and seeds. Descriptions and the layer are free. Fix each input before independent public coins and require success at least $`2/3`$ on each input.

A table interval is a maximal nonempty run of consecutive table reads. Cells within it may appear in any order. Write $`W_{\mathrm{pub}}`$ and $`W_{\mathrm{ex}}`$ for the minima with public coins and with exact deterministic answers respectively. For **at most two intervals on each path**,

```math
\sqrt{\frac{h}{216n}}\ \le\ W_{\mathrm{pub}}
\ \le\ W_{\mathrm{ex}}\ \le\ 96\sqrt{\frac hn}.
\qquad (1)
```

If instead all starts must belong to **two globally specified layers**, the corresponding bounds are

```math
\frac{h}{108n}\ \le\ W_{\mathrm{pub}}
\ \le\ W_{\mathrm{ex}}\ \le\ 176\frac hn .
\qquad (2)
```

The lower bound in (2) permits choosing the two layers separately at each seed, and paths may omit a start. The upper bound has one fixed permutation and uses both starts on every input. For $`n=1`$ constant width suffices in both cases by reading the first cell, both address bits and the last cell. A zero-bit address, if allowed, needs only its sole cell.

## Report for a short window and a table continuation

Fix a seed and a table. Pad every layer to $W$ states, completing unused gates arbitrarily. The seed's program is known to the decoder. Use a report to reproduce the program on **all** equal-address inputs $`x=i`$. No claim about its correctness at the fixed seed is needed.

For a starting layer $t$, let $`c=\min(N,t+D+1)`$. Record the following data.

1. For every layer from $t$ through $`c-1`$ and every state, give **one bit**. If the gate names a table cell, this is its value. Otherwise put zero. Pad to $`D+1`$ layers. The decoder can now simulate this window from any entering state since it knows the address and all gate descriptions.
2. For every state at $c$, follow table gates using the table until the first address gate or termination, and record the layer and state there. If $c$ itself names an address or equals $N$, record the unchanged pair. This continuation is uniquely determined without knowing the address. Call its endpoint the exit.

Each such report has at most

```math
F=2^{(D+1)W}\big((N+1)W\big)^W
\qquad (3)
```

possible values. At a given window there are only $W$ possible exits for the fixed table, since there is one per state at the common cut $c$. The first table gate within the window can occur at a different time for every address.

Send the report for $`t=0`$. For each of the $W$ states at its cut, send one more report **starting at that state's recorded exit layer**, including a padded report for terminal exits. The decoder simulates the first window, remembers its cut state to choose the second report, and enters the second window at the exit pair. The first report already determines all second starting layers. The size of the joint alphabet is at most

```math
M=F^{1+W}.
\qquad (4)
```

**Why two reports on a path suffice.** If the first exit is terminal, the simulation is done. Otherwise the first window has read at least one table bit, since $`D+1`$ consecutive address reads are impossible. The first exit names an address. If the second exit is also nonterminal, the second window includes this address and at least one later table read. The second exit again names an address. A subsequent table read would exhibit the subsequence table, address, table, address, table, forcing three intervals. Thus the rest is address-only. The decoder executes this suffix itself. It recovers exactly the original answer by induction on the individual gates in the two windows and the final suffix, using the recorded deterministic continuations in between. Any invalid report can be decoded arbitrarily.

This handles merges, windows that straddle more than one interval, and variable lengths of both the initial and the intervening address blocks. Only the actual runs need obey the path cap. The jumps occur in the description decoder alone.

## Counting and error

Take one uniform common address and an independent uniform table, with the same input law for all seeds. For a fixed prediction vector let $Z$ be agreements minus disagreements with the table across all $h$ indices. Independence gives $`\mathbb E\exp(Z/3)=(\cosh(1/3))^h\le\exp(h/18)`$. Each report at the fixed seed specifies one such vector. Summing the exponential over reports and applying Jensen to the selected report's score $`Z_*`$ yields $`\mathbb E Z_*/3\le\ln M+h/18`$. On averaging over seeds the mean score is at least $`h/3`$. Therefore

```math
h\le18\ln M.
\qquad (5)
```

This is the [read-once parent's bias bound](https://github.com/amcnamara/research-complexity/blob/2c3f0fc7d6bd03983a743dbe6257d005a9b5ea38/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-random-width/proof.md#random-access-with-error). Only average success on the diagonal distribution is necessary. For exact computation every table is recovered, giving the simpler $`h\le\log_2 M`$.

We may take $`W\le h`$, since larger widths suffice for both lower bounds. Then $`N+1\le2^{n+2}`$, so (3) gives $`\log_2 F\le(4n+3)W`$. By (4), $`\ln M\le\log_2 M\le12nW^2`$. Substitution proves the lower half of (1).

For (2), encode just two continuation maps, one per globally allowed start. Whenever the decoder enters a table run it knows which map to use and resumes at the recorded pair. The same induction works even when the two runs have data-dependent ends. Thus the alphabet size is at most $`((N+1)W)^{2W}`$. Its binary logarithm is at most $`2W(2n+2)\le6nW`$, proving the lower half of (2). This specializes the [fixed-start estimate](https://github.com/amcnamara/research-complexity/blob/a80fcf40e57379d8e75a4ec3b98e4df93cfc5f3e/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/start_layers.md#lower-bound-with-adaptive-exits).

**Comparison with the ordinal count.** The [supervisor's finite estimate](https://github.com/amcnamara/research-complexity/blob/268afee125d8b30dc3c20886c472c831c001a216/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/marked_layers.md#application-to-the-full-read-once-model) gives $`L=2n\binom{W+1}{2}`$ test slots at cap two and charges two destinations per slot. This gives $`O(n^2W^2)`$ report bits for $`W\le h`$, hence only $`\Omega(\sqrt h/n)`$ width. In a short window the public gates already specify both destinations. One reply bit per gate is enough. Only at the cut do we pay for a layer and a state. This removes a factor of $n$ from the report length.

## Exact scan with two starts chosen along the path

Use the following partition, with the most significant bit first.

```math
\begin{aligned}
\ell&=\max(0,\lfloor\log_2 n\rfloor-2), & B&=2^\ell, & m&=n-\ell,\\[0pt]
a&=\lfloor m/2\rfloor, & b&=m-a, & Q&=2^B,\\[0pt]
R&=2^a, & S&=2^b, & h&=RSB.
\end{aligned}
```

Both $a$ and $b$ are positive. We have $`B\gt n/8`$ and $`B\le b`$. Indeed for $`n\ge4`$ we have $`\ell\le B\le n/4`$, and for $`n=2,3`$ we have $`B=1`$. Thus $`Q\le S`$ and $`S\le\sqrt{2h/B}\le4\sqrt{h/n}`$.

Write $`i=(jS+k)B+u`$ in terms of its leading $a$ bits, middle $b$ bits and final $`\ell`$ bits. Carry an agreement flag $f$, initially one. For a pair, read the next bit of $i$ and then its mate in $x$, updating $f$ by conjunction with equality of the bits. The schedule ignores mismatches. The table order is increasing.

1. Read $a$ pairs and retain $j$. At layer $t$ with $`z=t-2a`$, discard $`V_z`$ while $`z\lt jSB`$. At equality read the first middle address bit immediately, forgetting $j$. The first wait consumes exactly $`jSB`$ table cells, possibly zero.
2. Finish the $b$ middle pairs to obtain $k$. Now $`z=t-2m`$ is the next table index. The leading digit's contribution is a multiple of $`SB`$. Discard table cells until $`z\bmod (SB)=kB`$. This first occurs at $`z=(jS+k)B`$. At that very gate read the first selected bit, forgetting $k$. Both digits have been used without any reread.
3. Retain the entire block of $B$ consecutive bits beginning there. The block fits before table exhaustion, even for the final two digit values $`j=R-1,k=S-1`$. Save it unchanged while reading and discarding all remaining table cells through $`V_{h-1}`$. This completes one nonempty interval, starting immediately after the middle pairs.
4. Use the last $`\ell`$ pairs to halve the saved block at each bit of $i$, keeping the indicated half and comparing the bit with its mate in $x$. After these pairs, or immediately if $`\ell=0`$, return the conjunction of $f$ and the sole remaining bit. This is exactly $`[x=i]V_i`$.

Before the middle pairs begin the layer is $`2a+jSB`$. During the middle pairs the group and partial digit suffice. At the second wait, the formula for $z$ depends only on the layer. During the final pairs all table reads are complete and the layer fixes the number of bits still needed. Hence no hidden register carries $j$, an offset, the read set or a start time.

**All labels.** To assemble a digit of radix $`P=2^c`$, keep a ready state for each proper prefix and agreement flag. A pending state has the same data and the new bit. The prefix length is part of the label. This uses at most $`6(P-1)`$ labels. A waiting state stores one full digit and the flag, costing $`2P`$. For the selected block the nonempty proper prefixes and flag cost fewer than $`2Q`$ labels, and the completed block plus flag costs $`2Q`$. The saved labels can also hold the surviving subblock during the final pairs, since the layer gives its length. Pending comparisons cost at most $`4Q`$ further labels. Terminal states can retain the flag and last bit. The total is bounded by

```math
8R+8S+8Q\le24S\le96\sqrt{h/n}.
```

At most two nonempty table intervals occur. Each input wire is used exactly once. For instance, at $`n=16`$ the parameters are $`B=4`$ and $`R=S=128`$. A leading digit of three causes 1,536 early table reads. Middle digit five then skips 20 cells and retains cells 1,556 through 1,559. The last two address pairs select one of those four values.

## Exact scan with two global starts

Put $`U=2^m=h/B`$. Use the same block length, now with one block number of $m$ bits. First read $`V_0`$, then all $m$ high address pairs, then $`V_1,\ldots,V_{h-1}`$, then the last $`\ell`$ pairs. The two starts are exactly zero and $`1+2m`$. During high comparisons retain the first cell in addition to the partial block number and $f$. On the transition completing the final high pair, use that saved bit as the first bit of the selected block if the block number is zero. In all other cases forget it and wait for the selected block. The second scan uses $`z=t-2m`$ throughout. Finish the block and suffix as before, with no extra gate for processing the saved bit.

The initial label, high comparisons, wait and all block and suffix labels cost at most

```math
1+12(U-1)+2U+8Q\le22U\le176h/n.
```

This proves (2) with exact computation even under a fixed order. The construction uses both address copies in pairs. Its correctness has no random equality test.
