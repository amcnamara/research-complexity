# Prospective transfer to pairs of answers

SYNTH · `sb-dec27/sb-basis` · obligation `prediction`. Starting revision `15a304888c3c83194f776977da0efb51c6138b5c`.

**Exposure.** I wrote the [basis control](../sb-noise/return.md) at `66d8c5ba3576b0421f23155bc7e284fe23dda9b2` and the [singleton bound](../sb-slack/return.md) at `cd100aae043fd13d7907224606e8ec32d3579684`. I know their parity, log odds, posterior variance and channel comparisons. The supervisor supplies this pair family, the singleton benchmark and the test of fixed and adaptive allocation. I have not tested the joint price for these paired questions.

## What to compare

For $`m=2n`$ physically stored bits, one pair is $`(a_i,b_i)`$ and its two requested bits are $`(a_i,a_i\oplus b_i)`$. The clean answer map is a bijection of the cube, so the uniform input gives independent uniform answers. Its noiseless random access benchmark is $`R=1-H_2(1/3)`$ bits per answer. The candidate invariant is the excess rate over this benchmark for a given maximum number of noisy reads per bit. Translations of the physical word act by translations on the answers. Relabelling pairs preserves the experiment. Concatenating protocols on disjoint pairs adds read and bit budgets.

Each read of **one physical bit** is correct with probability $`3/4`$ independently. The observer may choose the next bit using earlier replies and may repeat. Public and private coins and computation are free. No question is visible during acquisition. Only public coins and at most $`\lfloor m(R+\eta)\rfloor`$ report bits, including all retained control, reach the reader. Each word and one requested answer are fixed before the coins. Require error at most $`1/3`$ separately for every such choice. Take even $`m\to\infty`$ first at fixed positive $`\eta`$, then $`\eta\downarrow0`$. Count reads on the longest path.

* The supervisor's transfer benchmark is $`2\log_3(1/\eta)`$ to leading order per physical bit, as for singletons. One test is to estimate both physical bits accurately, then encode the transformed word.
* The competing forecast is a strict discount, with $`(3/2)\log_3(1/\eta)`$ as a concrete challenge. The two answers can have dependent errors on a history. Some physical uncertainty may cost little in the total loss. This alternative is my proposed test.

First evaluate the exponential moment of Hamming loss on a whole pair without assuming independent posterior answer bits. Compare fixed read counts with histories that direct effort according to the replies. Test any saving against a **single** code meeting the report cap, both types of pointwise guarantees and the maximum read count. A smaller leading coefficient falsifies invariance. A matching converse with coefficient two and a simultaneous construction refute a strict discount. A construction comparing only average loss at a fixed positive slack is insufficient.
