# Can independent ports replace a shared guard?

**SIGN · reuse · candidate.** There is an unconditional obstruction to a common conversion, even with extensive choices after inspecting the source. There is also a sufficient condition using the two actual branches that goes beyond replacing the guard by a formula on its live inputs. The implication for **unrestricted source-dependent compilation** remains open.

Use one total increasing Boolean output on independent bits. The source has binary positive gates, arbitrary sharing and depth, and a single charged NOT on a positive DAG guard $G$. Freeze that wire simultaneously at every use to get $`A\le B`$, so $`F=A\lor(B\land\neg G)`$. A successful lift must be increasing on the full port cube, use just one NOT with a positive formula guard, and recover $F$ by simultaneous positive DAG substitution. A positive redesign for the lifted output can be entirely different from its source. Only its size plus the substitution cost is charged upon return.

[BAND's test family](../neg-band-readonce/balanced.md#equivalence) at `3b4f6568519e8c4dbeac6cf641c254ea595445f4` supplies the intended destination once the formula guard is available. The issue here is getting to that input model.

## Decision for a common conversion

Suppose a template can use any positive wiring chosen for the guard and size cap. It can query the two supplied branches on arbitrary words computed positively from its inputs and earlier answers. This includes queries **inside the substitution** as well as in both frozen lifted computations. It includes a port for each reused gate and arbitrary positive DAG preprocessing of the guard. There is no restriction on what the receiving simulator may do after the lift.

For any nonconstant increasing $H$ on $d$ bits with a polynomial positive DAG, [replace every input by a square array of thresholds](barrier.md#constructing-the-guard), getting $`N=4d^9`$ inputs. For these guards a polynomial common lift exists **if and only if** $H$ has polynomial positive formula size. The lower bound already holds when all positive processing outside the queries is free. A shared reachability DAG violates the condition by the monotone formula lower bound for undirected connectivity. A [shared control with two consumers per step](barrier.md#the-shared-guard-and-a-control) satisfies it despite exponential literal expansion of the given DAG.

A stronger statement allows an arbitrary choice of wiring from a menu after full source inspection. The choice is made once before the data. The menu and the choice can use an input-independent random seed. Require each chosen lift to be increasing everywhere and require only pointwise two-thirds correctness after substitution. With $d$ extra address bits, at most $R$ menu entries, $p$ ports and $T$ leaves at the negated formula, the following is necessary for a common polynomial source cap described in [the proof](menu.md).

```math
\mathrm{Formula}_+(H)\le (2dRpT)^{O(1)}.
```

This allows up to $`(3/2)^{d/3}`$ calls in the encoder and in each frozen lifted computation. For the [generation function](menu.md#generation-gives-a-power-lower-bound-on-the-selection-bits) with polynomial $p,T$, **the bits naming the entry must grow as a positive power of the input length**. The [two-sided estimate](menu.md#the-selection-cost-on-the-tests-themselves) determines the order of the selection cost on the address tests through a corresponding range. All the test outputs have polynomial positive DAGs when their descriptions can be used without these restrictions. This is a barrier to the conversion. It gives no size lower bound for unrestricted positive circuits for the tested outputs.

## Why the formula at the NOT matters

A first reversal of two ordered computations can require guessing many hidden letters. That fact on its own would only obstruct a common **positive** simulator. Here the receiving source may still invert a formula of the new ports. An additional step is needed to control that formula.

* [Port interpolation](ports.md) gives small positive formulas in the outer variables lying between the two encoded test words with high probability for each outer input. The port functions themselves may have arbitrary complexity. The two encodings may even fail to be ordered on a small fraction of the pairs.
* [Endpoint comparisons](barrier.md#turning-the-lifted-formula-into-a-formula-for-the-outer-function) show that the lifted guard on the interpolated words must predict $H$. A wrong zero forces a reversal with the lower endpoint unchanged. A wrong one keeps the upper endpoint unchanged. Total monotonicity at the intermediate words is indispensable. Substituting the formulas and amplifying gives a formula for $H$.
* [Conditional resampling](menu.md#conditioning-without-input-dependent-formulas) handles the menu. Fix a template serving conflicting tests on a set of positive probability. Price the joint event of failure and successful template selection before conditioning. Two independent completions of the same revealed letters give the second-moment bound needed to select a distribution of formulas independent of the outer input.

## A route using the actual branches

I predicted failure of the global retraction and tested separate low and high reconstructions. The previous projection obstruction persists even with [only singleton and co-singleton recovery](lift.md#what-a-retraction-would-force). A four-bit example already breaks the naive replacement on an inconsistent word.

For a different lift, expose reused gates as independent ports. When a port is low, clear a set of positions forcing that gate low in a lower evaluation. When a port is high, fill a set forcing it high in an upper evaluation. The [two-branch criterion](lift.md#a-sufficient-condition-with-an-exact-test-for-its-output) needs no full left inverse. It yields an increasing lift unconditionally and gives an exact recovery test solely at $`A=0,B=1`$. It permits overlapping supports. An [explicit example](lift.md#example-beyond-formula-agreement-on-the-live-set) works with a single connectivity port even though no polynomial positive formula agrees with the original guard on the live set.

**Reopening condition.** A universal implication needs a mechanism outside the common access model, or a direct simulation bypassing it. One concrete next test is to derive the clearing and filling lists from internal gates of the two supplied branches with a polynomial total cost. Neither their universal existence nor their impossibility is proved here. An independent review should attack the order of conditioning in (2), (16) and (17), including queries that change the address.

[Verification, sources and prior work](checks.md).
