# Noisy singleton questions with optional two-bit measurements

## Prospective comparison

I authored the earlier singleton and change-of-basis results. I know the singleton coefficient two and the two-position comparison giving $14/9$, and have worked on the three-bit question transform and backward distributions for good reports. I have read the new assignment. I have not yet tested this receiver. The receiving supervisor left the direction open, asking for a disjoint test and a test with comparisons crossing the fixed blocks.

There are $m$ arbitrary physical bits. One adaptive read of a singleton or the parity of any two distinct positions costs one, with independent accuracy $3/4$. Work and coins are free. Only public randomness and one fixed report of at most $`\lfloor m(1-H_2(1/3)+\eta)\rfloor`$ bits including control reach the late reader. Error must be at most $1/3$ for every word and index fixed before the coins. Write $`L=\log_3(1/\eta)`$. Compare maximum reads over paths divided by $mL$, first as $m$ tends to infinity at fixed slack, then as slack decreases to zero. Fixed-width concatenation adds read caps and report lengths.

My tentative forecast is **one**. The candidate invariant counts evidence about all individual flips. A pair reply can carry that evidence at both endpoints. The rival forecast is $14/9$ if the fixed disjoint comparison suffices even when crossing is allowed. Measuring only individual bits gives the control two. A lower coefficient strictly above one or a feasible code strictly below one would reject my forecast. A crossing construction below $14/9$ would reject the rival.

First test the fixed two-bit basis and its stopping and reporting costs. Then test a family of crossing comparisons against the individual flip scores, including larger sets of flips that a pair cannot distinguish. Look for an adaptive way to exploit sharing under a hard cap and check a small instance exactly. In the converse use the errors relative to one reconstruction. Near-minimum storage need not require successful recovery of the entire word. Check early disclosure of the requested bit separately.
