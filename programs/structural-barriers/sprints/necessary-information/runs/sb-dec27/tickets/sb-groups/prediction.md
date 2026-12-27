# Prospective test for groups of questions

SYNTH · `sb-dec27/sb-groups` · obligation `prediction`. Starting revision `d9d29c73ec2231f1949c6ab9392b6ed6eec24c52`.

**Prior exposure.** I authored the [paired comparison](../sb-basis/return.md) at `e8f125d1d0c22786460b53284892b51e3cc63e44` and the earlier singleton and basis controls. The pair calculation gives a saving when a physical flip preserves total answer loss and the encoder can identify the relevant positions early. I suggested testing larger groups. The supervisor's test is whether the information needed to omit a bit can really be obtained before measuring it. I have not tested the following group or the general criterion.

## Fixed experiment

Use $n$ disjoint groups of the same fixed size $g$, with $`m=ng`$. In each group the answer word is $`Mx`$ for a fixed invertible binary matrix $M$. A question requests one answer coordinate in one group. Repeated adaptive reads return one chosen physical bit, independently correct with probability $`3/4`$. Computation, public coins and private coins are free. Only the public coins and a binary report of at most $`\lfloor m(1-H_2(1/3)+\eta)\rfloor`$ bits, including all retained control, reach the reader. The word and one requested coordinate are fixed before the coins. The question is disclosed only after acquisition. Require error at most $`1/3`$ for each such choice. Count reads on the longest path. Take $`n\to\infty`$ first and then $`\eta\downarrow0`$.

Every transform gives the full clean answer cube. The candidate statistic is the presence of an even-sized column support. It is unchanged by reordering physical inputs or questions and by translating the physical word with a known correction. Concatenating protocols on disjoint groups adds read and report caps. Direct sums concatenate the column multisets.

## Competing predictions and falsifier

Take the fresh triple $`(a,b,c)\mapsto(a,a\oplus b,b\oplus c)`$. The two candidate size-two supports share one answer. No pair of physical inputs and answer coordinates is an isolated block.

* I predict a leading coefficient strictly below two for $`\log_3(1/\eta)`$ per physical bit exactly when some column has even size. In the triple, applying the pair discount once predicts at most $`2(1-(4/9)/3)`$.
* The competing explanation requires an isolated pair. It predicts two on this triple because the choice to skip may require information that is itself expensive to acquire.
* A stronger extrapolation adds both pair discounts, predicting $`2(1-2(4/9)/3)`$. Check whether two loss-preserving flips can actually be used together.

Test the full posterior loss on a group. Look for a converse when every flip changes the loss, and for a joint code choosing omissions before observing the affected bit. A coefficient of two on the triple would falsify the even-column prediction. A strict saving on the triple would falsify the isolated-pair requirement. A loss reduction that needs the question early, sends a selection mask beyond the cap or controls only aggregate distortion does not pass this test.
