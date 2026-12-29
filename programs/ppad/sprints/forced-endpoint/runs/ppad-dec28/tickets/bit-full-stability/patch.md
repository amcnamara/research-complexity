# What the full correction costs without further reuse

Here are unconditional constructions for the [two full-promise tests](full.md). They also locate the part of a possible improvement that the dense example does not decide. Use $`m=2^w`$ and $`N=2w+1+2m(2w+6)`$ as in [the dense comparison](dense.md).

## A patch that also handles the other ordinary rows

Use the region $R$ of [the earlier directed correction](https://github.com/amcnamara/research-complexity/blob/90fcafbbd474108f2c84d584852fa9257830e2a2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-guards/comparison.md#passing-the-directed-test) inside the full promise. There is precisely one nonnullary predecessor at a noncolour index $i$, all other predecessors are nullary zero and at most one noncolour successor is nonnullary. The colour successor is unrestricted. In particular $`E\subseteq R`$. The arity and truth tests, including finding the unique exception with a seen bit and a repeated bit, cost $`O(m)`$ on legal prints. Outside the promise all answers are free.

The following $`4w`$ signals allow an additional $`O(m)`$ gates to give the colour on $R$. For each list, slot and digit use the OR of the name bits at **all noncolour indices**. The words recover exactly the possible exceptional names by zero padding. For completeness, let $`z=S(0)`$, read directly as first truth entries. Only zero and $`e_i`$ can be mutual tails. If $`z\ne e_i`$, give $`z_0`$. Otherwise evaluate $`y=S(e_i)`$. The colour is $`y_0`$ if $`P_i(y)=1`$ and $`z_0`$ otherwise. In the former case $y$ is distinct from the source and its first head by the source conditions. There is no other mutual edge.

To implement this test read the colour names directly. Keep the one-hot arity flags and select the constant number of exceptional truth tables. Only the colour and possible exceptional noncolour successor entries of $z$ can change when forming $y$. Evaluating these and the predecessor needs a constant number of word-addressed bit selections from vectors of length $m$. Use binary multiplexer trees, with $`m-1`$ constant-size multiplexers apiece. The noncolour successor case also allows no exception. All work beyond the specified name ORs, including selecting changed entries, is therefore within the stated budget.

Start with any full ordinary separator and the shared $`m+1`$ token copies of [the sufficient condition](full.md#a-sufficient-condition-with-shared-changing-signals). Give the original branch a guarded output interface. Use a protected wrapper to test $R$, return the bank-based answer there and otherwise use the original branch. All these added computations outside the bank ORs take $`O(m)`$ gates even with a guard after every binary. Every computed input at the wrapper boundary gets a guard. No local hit occurs in the wrapper off $`T'`$, so its result is its ordinary function of the current inputs.

There are two ways to supply the name ORs.

1. Use the [switched bank circuit](trees.md) with no targeted arrays, including the selector between row and column ORs and the remaining raw positions. Its ordinary ORs work everywhere. They stay correct on $E$ in every freezing order and there are no hits off $`E\cup T'`$. Its size is $`3k+O(m)=3N/2+O(m)`$. All changing outputs from the original branch are masked on $E$. This gives

```math
C_N\le U_N\le C_N+3N/2+O(m). \qquad (5)
```

2. For the [additional constant substitution test](full.md#a-stronger-test-on-the-entire-promise) instead use raw ORs and protect every binary before use. The name ORs need $`4w(m-2)`$ binary gates and at most that many more guards. The branch on $R$ has no flipping gate, and its selection masks the entire original answer on $E$. Even replacing every flipping gate there by arbitrary bits cannot hurt it. Thus the stronger test costs at most $`C_N+2N+O(m)`$ in total. This uses the fixed physical classifications of the test.

The separate bank strategy in (5) has a matching leading cost **if** it is required to provide the correct label independently throughout every prefix on $E$. Then that branch alone is a stable circuit there and [the parent bound](https://github.com/amcnamara/research-complexity/blob/7c3f5f6942f802cd198987d3fc1de3dc20031d41/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-output-guards/switch.md#what-changes-when-only-the-error-rows-are-required) costs $`3N/2-O(m)`$. This argument prices only a separate branch under this requirement. It gives no additive lower bound if that branch can reuse the original circuit.

## Delay the original answer and compute only the final one

Let $f$ be the number of distinct wires needed in condition 2 of [the split test](full.md#a-sufficient-condition-with-shared-changing-signals) with $A$ just the token copies. Condition 1 then holds automatically. When starting with an ordinary optimum this gives the further unconditional estimate, with $f$ measured on that chosen normalized optimum,

```math
U_N\le C_N+\min\{3N/2,N+f\}+O(m). \qquad (6)
```

For the second term, construct only the column half of the bank circuit. Use $k$ raw pair ORs and $`k-k/s`$ binary gates in the alternating column trees. They supply every covered bank OR on $E$ after complete freezing, using the protected $`O(m)`$ completion and label calculation. This is a decoder of size $`q=N+O(m)`$ in (4). Its ordinary values never need to be read. The cost of inserting a dependence in the original computation is one gate per chosen wire even if that wire has many uses. There is no charge for an order supplied externally because the required order constraints are physical edges of the construction.

This yields a reduced price when few sources suffice. Even for $`f=o(N)`$, paying separately for the frozen name scan still contributes $N$ to the bound. To reach the target by (4), the original graph must itself contribute the bulk of the final computation while remaining usable before the switch. [Inequality (3)](full.md#what-a-separate-readout-must-retain) identifies which portion of that computation cannot all be discarded.
