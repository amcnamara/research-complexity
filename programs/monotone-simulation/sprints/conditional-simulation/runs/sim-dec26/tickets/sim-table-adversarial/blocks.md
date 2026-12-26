# Positive coverage by recovering all but a few blocks

Assume eventual polynomial ordinary HC size. This is a sufficient mechanism for [the actual lift test](reserve.md), with no requirement to supply a short list of stable clique witnesses. It works at the old length $r$ for the **physical** gap $`g=\lceil\sqrt{\log_2 N}\rceil`$. Write $`L=\log_2 r`$, so $`g=\Theta_p(\sqrt L)`$. Fix an old low weight $a$.

Partition the old edge labels into $B$ blocks. Empty blocks are allowed. Take

```math
\log_2(B+1)=O(\sqrt L).
\qquad (14)
```

An erasure is a union $E$ of at most $g$ blocks. The number of choices is at most $`(B+1)^g`$. For each choice suppose a circuit has **both signs** of the word $z$ off $E$ and just the **positive** inputs on $E$. Require it to accept the desired low words of weight $a$ and reject all false words of weights $a$ through $`a+g`$ whenever its inputs outside the erasure are genuine. It can be different for different $E$. Charge all circuits, including computation from $z$, at common polynomial size.

Then one polynomial **positive** answer accepts the desired low words and rejects all false words through $`a+g`$. It therefore lifts with zero negative leaves by (3) and the reverse construction in [reserve.md](reserve.md#in-the-other-direction). An OR over polynomially many partitions can cover different sets of low words.

## Proof and price

Use the additive labels of [ROOT at 8606f12bf, (1)–(2)](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/blocks.md#short-labels-of-count-vectors). Two changes matter here. The number of blocks can far exceed logarithmic since the **total increment** is small. Include increments of every size at most $g$ and use only low labels in the OR.

For a word $x$ let $`v(x)`$ be the vector of its block counts. There are at most $`Q=(B+1)^g`$ nonnegative integer vectors of total at most $g$, by sequences of $g$ unit or null increments. Fix a linear hash $`H(c)=\sum_i u_i c_i\bmod M_1`$ with

```math
M_1=1+(g+1)Q^2
\qquad (15)
```

injective on these vectors. For two different increment vectors, expose all random coefficients except one with nonzero difference. At most $g$ choices for it modulo $`M_1`$ cause a collision, since the nonzero difference has magnitude at most $g$. A union bound gives the required coefficients.

For each $`0\le\alpha\lt M_1`$ test the existence of a subword $`u\subseteq x`$ of size $a$ with $`H(v(u))=\alpha`$. Also test for every coordinate whether such a subword can include it and whether one can omit it. All these flags are positive. Process coordinates in order, tracking chosen size and hash. Skip a coordinate or take it in conjunction with its positive input, OR-ing arrivals. For a forced inclusion or exclusion retain just the corresponding transition at that coordinate. Initialization is at size and hash zero. There are $`O(r^3 M_1)`$ binary gates for all flags using separate runs, with all final hashes available.

On a low word the correct label has just the word itself feasible. Thus for every $E$ its two flags supply exact signs outside $E$. On an upper word of weight at most $`a+g`$ suppose any feasible subword exists. Every feasible subword removes a vector $`v(x)-v(u)`$ of total at most $g$ with the same hash $`H(v(x))-\alpha`$. By (15) the removal vector is unique, though the removed **positions** need not be. For the union $E$ of its positive blocks all feasible words agree with $x$ outside $E$. Hence all these outside flags are genuine.

For this label AND feasibility with the answers for **all** erasures using the two flags outside and the actual positive bits inside. OR over labels. On a desired low input every test at its correct label passes. On a false input at any tested weight every feasible label has at least one honest rejecting test. Below $a$ feasibility fails. If the maximum local price is $S$, the total is

```math
O\big(r^3 M_1+M_1 Q(S+1)\big).
\qquad (16)
```

No evaluation needs a test for which positions are corrupted. This argument does not charge a separate circuit for each exact vector of baseline counts.

## A sufficient local behavior

Here are two ways to implement an erasure test. The choices made on $z$ may use polynomial ordinary logic. Dualize that logic to obtain its outputs and their complements from its two supplied signs. All guarantees are required only when those two signs are consistent.

1. Choose a subset $`R\subseteq E`$. Keep the unknown bits there and set the others in $E$ to zero. On the desired lows require that this subgraph be true and that $R$ contain at most $`D_0=O(\log r)`$ zeros. On the test, compute HC of the subgraph with the additional cutoff that it is zero whenever $R$ contains more than $`D_0`$ zeros. It is increasing on $E$, is sound by containment, and has a positive implementation there by the construction below. Positions of $E$ outside $R$ can be routed as constant ones for the cutoff and zeroed inside the ordinary HC circuit by the membership flags. This permits adaptive $R$ determined by $z$.
2. Predict a word on $E$ from $z$, with ones $C$. Require that it differ from the actual word in at most $`D_0`$ positions on desired lows. Write $`u=a-|z|`$ and guard by $`0\le u\le |E|`$, $`\big|u-|C|\big|\le D_0`$ and $`|x\cap C|\ge |C|-D_0`$. At honest inputs of the tested weights meeting these guards,

```math
|C\setminus x|\le D_0,\qquad |(x\cap E)\setminus C|\le 2D_0+g.
\qquad (17)
```

Indeed $`|x\cap E|\le u+g`$. Simulate HC exactly inside (17) by the two-group construction below. If the guards fail return zero. Predictions and guards can use polynomial lists with an OR **inside** each erasure test. Soundness holds separately for every prediction.

## Why logarithmically many errors suffice locally

We give the price explicitly using [the two-sided sparse construction in ROOT](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/near.md#paying-for-both-groups) based on [the shared colour recursion in SparseWindow](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SparseWindow.lean#L763-L810). Fix the honest parameters for the argument. Start with an increasing function of the still variable bits and a polynomial signed circuit. For a group of these bits and $`D_1=O(\log r)`$ first construct the function equal to one above group weight $`D_1`$ and otherwise equal to the original. Keep the availability of all other signs unchanged.

Take $`O(e^{D_1}(r+1))`$ maps of the group to $`D_1`$ colours so every set of at most $`D_1`$ positions is injective in one map. A random map succeeds with probability at least $`D_1!/D_1^{D_1}\ge e^{-D_1}`$ for positive $`D_1`$. A union bound over $`2^r`$ sets suffices. For each map use a recursion down from $`D_1`$ with current depth $j$ and a set of cleared colours. Evaluate with their positions fixed to zero and force one if remaining group weight exceeds $j$. At zero depth use the ordinary circuit with the whole group fixed zero OR the test for any remaining one. For $`j\gt0`$ substitute for each remaining negative in the group the OR of the following tests.

* A different remaining one has its colour.
* The child with its colour cleared and depth $`j-1`$ returns one.

On a true word every required negative survives. Either there is another one of its colour or clearing that colour leaves the word unchanged. On a false word of group weight at most $j$, a map injective on its ones forces each present bit's negative to zero. Clearing its colour keeps the function false, drops the weight by one and preserves injectivity. Induction proves rejection for that map. AND over the maps. Share by depth and cleared-colour subset, at most $`(D_1+1)2^{D_1}`$ states per map. The signed circuit copy, counts, same-colour ORs and clearance wiring cost polynomial size per state.

To force zero above a bound on **missing** bits, dualize in the variable coordinates, apply this construction and dualize back. Duality replaces a function by $`1-f(1-x)`$, swaps AND and OR and constants and keeps variable sign labels. Complement every fixed parameter rail by its available partner. For (17) first cap the added ones outside $C$ by forcing one above $`2D_0+g`$. Then cap the missing ones inside $C$ by forcing zero above $`D_0`$. Both intermediate functions are increasing and the second pass preserves the absence of negative uses in the first group. Variable choices of $C$ can use two copies of the coordinate array. Route ones at inactive places in the missing group and zeros at inactive places in the added group. Use the parameter flags to take the active copy inside the signed circuit. The two passes multiply the price by $`2^{O(D_0+g+1)}r^{O(1)}`$, still polynomial. All ordinary gates and both signs of all parameters have been charged.
