# Inlining and the price of repeated identity outputs

**Intermediate result for lift and sharing.** At each size the attainable pairs of printed length and label width in the identity model are exactly those of **uncapped signed literal layouts**. The requirement of at most $3L$ raw contacts becomes vacuous for feasibility once a bank of at most $L$ identities is available. The same statement holds at a raw budget of $L$. The gate and input counts of the two implementations differ.

## 1. Exact scope

Use [the ordered print model](../bit-sparse-preparation/preparation.md#1-exact-model-and-cost) at `0c0889c0eea83402fe851ff5a8928613049fd24f`. There are $`s=2^k`$ ordered wires with three input bits. A source gate prints two $k$-bit names of earlier wires and four truth bits. The last six wires give $F,G$. A mutual edge $`x\to y`$ requires $F(x)=y,G(y)=x$. Require $G(0)=0$, $`F(0)\ne0`$ and $G(F(0))=0$. An answer is a nonzero label with exactly one incident direction. Require legal, valid local maps $S,P$ with every answer having the first bit of the source answer whenever the valid source is a six-edge path from zero and one isolated label. The target need not be unique. All arguments are exact and nonuniform, with no randomness in the print.

At width $m$ each output record has two $`w=\lceil\log_2m\rceil`$-bit names and four truth entries. Count both lists, all helpers, both signs, duplicates, unused entries and constants. Write $g$ for physical binary identity gates. Each gate returns one designated input bit. A gate implementing the identity by two equal pins can also be handled using the convention below. The layout is fixed before reading the $L$ positions. Signs, constants and fan-out are free.

```math
\begin{aligned}
L&=(s-3)(2k+4),\qquad N=2m(2w+4)=D+T+C,\\[0pt]
2g&=I_{\rm raw}+I_{\rm prior}+I_{\rm const},\qquad D+I_{\rm raw}\le3L .
\end{aligned}
```

Here $D,T,C$ are direct source pins, prepared taps and constant target pins respectively. The three $I$ counts are raw, earlier-output and constant gate inputs. Every pin is counted, even on the unused side of an identity. There are $2g+N$ destinations including constants, of which $`I_{\rm raw}+I_{\rm prior}+D+T`$ have nonconstant drivers in the wiring convention. This count includes all repeated uses of one fan-out. Adding a helper coordinate adds two whole records at final width and can also increase other name lengths. A separate tabulation of the identity functions would use $4g$ bits, before any routing indices. No size estimate for storing the nonuniform layout is implicit in $N$.

## 2. The two transformations

Trace the designated port of each identity in topological order, composing signs by XOR. It resolves to a constant or one signed position. A tap has the same resolution with its own sign applied. Replacing taps in place gives the same $N$-bit print on **every** source, even off promise. Thus $m$ and the entire target graph are unchanged. The resulting literal count is $`U=D+T_{\rm raw}`$, where $`T_{\rm raw}`$ counts taps resolving to source positions. There is no implication $`U\le3L`$.

Conversely, given a fixed uncapped literal print, place one identity on each distinct used raw position. Let $b$ be the number of such positions. Use a constant at the unused port. Route the $U$ signed occurrences to the resulting taps. Then

```math
g=b\le L,\quad I_{\rm raw}=I_{\rm const}=b,\quad I_{\rm prior}=D=0,
\quad T=U,\quad C=N-U.
```

This uses $b+U$ signal connections and $2b+N$ destinations with constants. Even if both inputs are required to be equal, two copies use $`2b\le2L`$ raw pins and the same $g,N$. The reverse direction also applies when each gate individually depends on at most one predecessor bit, since a unary Boolean function is a literal or a constant. The unrestricted reuse of a *computed combination* of two inputs would require a separate argument.

### Minimum raw cost with a fixed gate allowance

For the designated-port convention, fix the inlined array position by position. Let the positive multiplicities be $`\mu_1\ge\cdots\ge\mu_b`$. At most $a$ identity gates give minimum raw cost

```math
U-\sum_{j=1}^{\min(a,b)}(\mu_j-1).
```

Indeed, a tapped position has at least one raw input somewhere in its ancestry. Different positions require different such inputs and different gates, because every gate resolves to at most one raw position. Untapped positions must be direct in all their slots. Thus a tapped position saves at most $`\mu_j-1`$, even with chains. The first $`\min(a,b)`$ one-gate banks realize the maximum saving. This fixes the syntactic array after inlining. Equivalence solely on promised sources could permit further substitutions.

## 3. Adverse layouts

For each source gate put its two arguments in four target records. Use one record with the first name twice, one with the second twice and two with both. Complement either repeated occurrence if desired. Every digit has four appearances in three records. Using both names in every record instead gives four different records at the same slot cost. Two records per list per source gate fit at $m=2s$, with leading padding in each name. With $K'=(s-3)k$ the inlined count is $`8K'\gt3L`$ for $`k\gt6`$. There is a bank with just $2K'$ identities and $2K'$ raw inputs. Thus a fourth appearance within an existing record really can occur at positive density under the raw budget. Counting three distinct records does not cap the physical slots. Every record in these two arrangements has at most one Boolean output on a given input.

One can also concentrate the saving. At $m=4s$ use three ordinary copies of both names of each gate. Add a fourth signed copy of the low digit of each name in a spare leading column in its first record. In $4s$ further records across the two lists fill both names by signed repetitions of one different digit. Each name is legal since $m$ is a power of two. This one digit has $3+8sw$ uses. Moving just it to an identity suffices to restore the physical budget for large $s$. The inlined count exceeds $3L$ by a linear amount. In both examples one can use constant output zero except for the first coordinate of $S$ set to one. The resulting graph has one red edge from zero on every input. These examples test the cost inference and fail the blue requirement. They give no counterexample to the desired length lower bound.

## 4. Consequences of earlier bounds

The [unlimited multiplicity estimate](../bit-leading-length/multiplicity.md) at `0d67d8af482c7374ab8a398fc4af8a05fabf7211` gives, when $H$ inlined positions have at least four occurrences,

```math
2N\ge7L+H-o(L).
```

Thus $`H\ge(3/11-o(1))L`$ suffices for the length factor $40/11$. At the other extreme $H=o(L)$ suffices by [the aggregate argument](../bit-aggregate-uses/budget.md#5-the-tradeoff) at `511efbe4a1e339acc39bbea516fdce6ac18ecaee`, which permits unbounded reuse on a vanishing fraction. This includes concentration on a single chosen digit from each address. The same case follows by treating all those digits as the common support of prepared slots in [the sparse result](../bit-sparse-preparation/preparation.md) and counting all remaining positions at most three times. Positive density below $3/11$ requires another argument. Outside the bounded-length regime the requested inequality holds immediately.

## 5. Author checks

Run `python3 -B identity_check.py` here. [The checks](identity_check.py) cover 9,330 multiplicity profiles at every bank size and 16,384 assignments with signs, chains, constants and unused inputs. The concentrated example at $s=2048$ has $L=53170$, $N=491520$, $U=352052$, $3L=159510$ and 212,995 taps of one identity. The raw count is 139,058. There are 4,090 digits occurring four times in three records and one digit in 8,195 records. The two positive-density layouts are checked at four sizes.

From `lean/` run `lean ../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-reused-identities/Identity.lean` under Lean 4.19.0. [Identity.lean](Identity.lean) verifies resolution of signed chains for all assignments, inlined print length and equality, and evaluation of an indexed identity bank. It checks the numerical implication given a saving bound and the high-density threshold. The six reported results use only `propext` and `Quot.sound`. The wiring accounting, optimal choice of tapped positions, graph implications and earlier asymptotic estimates remain mathematical arguments.
