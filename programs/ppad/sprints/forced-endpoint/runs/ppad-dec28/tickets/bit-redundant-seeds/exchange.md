# The deletion exchange on redundant prints

[Width estimate](width.md) · [Control graphs](../bit-three-to-one/exchange.md) · [Error model](../bit-bad-seeds/replay.md#model)

The following bound uses the actual address fibres of the [earlier printer](../bit-three-to-one/bits.md), including the two-input projection. With source validity at every seed and at least two-thirds probability of one correctly reporting answer on each promised print, we obtain

```math
p+(4q+e)(\log\log N)^2=\Omega(N).\qquad (1)
```

In particular, the logarithms need not be charged on shared preprocessing. This is a bound on observations for checking a given name. On its own it leaves open whether $`p+4q+e=\Omega(N)`$ on this image. There is no bound on the number of wrong or right answers on failed seeds.

## Printed model and witness

Use [the address layout](../bit-three-to-one/bits.md#put-many-encodings-on-each-row) at `2b89cf0f1af9475c1a7ffc09e79913031baa5163`. The vertex width $k$ is a sufficiently large multiple of 32, $`2^k=4n`$ and $w=k/16$. A row contains two proposals. Each of their four $k/4$-bit fields is specified by a $k$-bit address $x$ with $Dx$ equal to that field, over the binary field. The fixed matrix $D$ has full row rank and its nonzero row combinations have weight at least $w$. The proof works for every such matrix. Independently uniform addresses from all the prescribed fibres give the uniform filling of a table.

Here are the only further properties of the printing used.

* At every reciprocal table with self defaults used below, the one-hot selector for an outgoing edge at $z$ picks the distinct $j$ whose backward proposal equals $z$. This is unique if present, and the default is $z$. The incoming choice is symmetric. The fixed gates realizing these tests see the varying names by aligned banks with offset $x$. The original circuit has order $`2^k`$ wires.
* [The ordered circuit projection](../bit-map-cost/transfer.md) at `487445313c539bb2e769e060594e1c6f533e2ac6` preserves every genuine nonzero endpoint, orientation and colour, and validity of the distinguished source. Its fixed initial state does not reveal the computed circuit values. The wire slots are aligned, so each printed bit is constant or copies one address bit. All tables, names and repeats are charged in the printed length $`N=\Theta(nk)`$ at locality two.

We use that existing projection as a premise for the final layout. Before projection the same argument applies directly to the ordered circuits. The only records altered below are the addresses of the specified rows. Nothing in the argument replaces an address by a new encoding or varies the matrix after seeing the transformation.

An independent seed fixes the transformation. Shared setup may read $p$ **bits**, a whole target proposal after setup may read $q$ more bits and the report at any candidate may read $e$ more. The worst-case bounds include every observation of a name or table. Repeated positions can be remembered. Internal computation after observing bits is free.

As in [the two-control argument](../bit-bad-seeds/deletion.md#tests-and-controls) at `bc7001e4d538ad971160ce8515ce900324c2311b`, check each proposed nonzero target name by testing its two incident directions using four proposals and reporting its bit. Set $b=4q+e$. We can use finite deterministic tests for each seed. Complete the trees on histories with no promised continuation by default, retaining the setup and post-setup budgets. For invalid setup or failed source equations, let one additional name accept with a fixed report. The source check uses at most three proposals. Otherwise some nonzero endpoint exists by the finite path argument. Source-valid promised targets never accept the extra name. Thus **one or more** names accept on every control filling. On a successful promise filling exactly one accepts and reports the right bit. The argument charges no search for a name and does not assume uniqueness, correctness or even source validity on the controls.

## Transport across at most six rows

Fix a seed, a set of monitored rows, and a set of at most six changed rows among them. A test is light if each monitored row has fewer than $a$ distinct address bits read in setup and at most $h$ additional distinct address bits read by the name test. Take

```math
a=w/2,\qquad d=\lfloor w/4\rfloor,\qquad
h=\left\lfloor\frac{d}{6\cdot 65536(1+\ln d)^2}\right\rfloor .
```

Use the event that **some** light name accepts, optionally requiring a specified report. Compare its probabilities on two tables agreeing outside the changed rows, with uniform fillings. The absolute difference is at most $`\eta=1/48`$.

First condition on all outside addresses, identically distributed. In any changed field, any fewer than $w$ bit positions of the address have uniform joint marginals for any prescribed field value. Indeed, deleting those columns of $D$ leaves full row rank by the weight hypothesis. After $j$ such bit values are fixed, the conditional law on the remaining positions still has uniform marginals through order $w-1-j$. Different fields are independent.

Each light setup leaf fixes a partial assignment by determinism, hence has the **same probability** on both sides. Leaves violating the setup threshold cannot contribute. Conditional on a light leaf, at most $a-1$ positions in any changed field have been fixed and the remaining changed bits are jointly uniform on any $`2d\le w-a`$ positions. This uses only the assignment of that leaf. No conditional independence of the original probes is needed.

Now take the union of all accepting post-setup transcripts satisfying the chosen conditions. With the outside words and leaf fixed, each compatible transcript fixes at most $6h$ more changed bits. Its report, its name and the indices it reads are determined by the path. Consequently this union is a DNF of width at most $6h$ in those bits even when the names were never chosen by a short computation. If $h=0$ the event is constant at that leaf. Otherwise [the width estimate](width.md#estimate) applies with $s=6h$. Since $`H_s\le1+\ln d`$ and $`s/d\le 1/(65536(1+\ln d)^2)`$, its parameter satisfies

```math
\rho\le\frac{2}{256(1-1/65536)}\lt\frac{1}{100},
\qquad \frac{2\rho}{1-\rho}\lt\frac1{48}.
```

Average the comparison over the common leaf masses and the fixed outside filling. The event is a union throughout. This is why an unbounded number of transcripts at a bad input is harmless here.

## Formal boundary for the filling comparison

[Observation.lean](Observation.lean) and [Fibres.lean](Fibres.lean) connect the address premise to the [formal width estimate](width.md#checks-and-proof-boundary). Encode each row of the binary matrix by its set $R_j$ of ones. With $`\chi_R(y)=\prod_{i\in R}(-1)^{y_i}`$, the weight of a word $y$ before division by the size of the ambient cube is

```math
\prod_j (1+(-1)^{v_j}\chi_{R_j}(y)).
```

This weight is constant on the fibre for prescription $v$ and zero off it. A combination indexed by a nonempty set of rows acts with a minus sign on a column precisely when an odd number of those rows contain it. The condition `Address.full` for a set of observed bits says that each nonempty combination has such a column outside the set.

* `Address.mass` proves equality of the total weight in any such cylinder to its ambient cardinality. It pairs terms in the product expansion using a flip in an unused column. `Address.replay` derives equal acceptance probabilities for a single adaptive tree with this condition on every accepting path. It permits repetitions and arbitrary cost on rejections.
* After fixing setup, remove its observed columns by zeroing them, adjusting the right sides by the fixed contributions. Ignore the new dummy bits during all further tests. Uniformly filling these dummy bits multiplies every number of completions by the same factor. For a block diagonal matrix, any nonempty combination uses at least one field with nonempty row combination. This supplies a witness set of size at least $w$ on which the sign is minus and with fewer than $a$ positions observed. `Address.after_setup` gives `full` after any $2d$ further probes from this witness condition and $`a+2d\le w`$.
* `Address.low` proves vanishing of a nonempty Walsh moment under `full` for that set of sites. `Address.names` applies `Assembly.discrepancy` to the event that **any** tree in a family accepts, provided each accepting path uses at most $s$ distinct sites and `full` holds for all sets of size at most $2d$. The name type need not be finite. `Address.error` concludes $1/48$ when the ratio above is at most $1/100$, for $`0\lt s\lt d`$.

The block interpretation, adjustment of prescriptions, restriction of the name tests to the remaining variables, choice of thresholds and averaging over the setup are hand steps. The two additional files give 18 axiom reports using only `propext`, `Classical.choice` and `Quot.sound` on Lean 4.19 at trust zero. Run [check_assembly.py](check_assembly.py) for all six files in this chain.

## Two controls, two promised tables

Use the active set $R$ of $n$ red vertices from the earlier printing, the blue source $s_0$, $n$ red spares and $2n-1$ blue spares. Take all derangements $f$ on $`R\cup\{s_0\}`$, a subfamily of the original controls. Put $`t=f^{-1}(s_0)`$. The control $I_f$ keeps all arrows but $`t\to s_0`$. Spares loop and missing ports are self. The sole nonzero answer is $t$. For each $`r\in R\setminus\{t\}`$ with $`u=f(r)\ne t`$, exchange rows $r,t$ to get $g$. We have $`g(t)=u`$ and $`g(r)=s_0`$, and $g$ is a derangement. The map $`(f,r)\mapsto(g,t)`$ is an involution. Each control admits at least $n-2$ choices.

* Deleting $`r\to u`$ from $I_f$, or $`t\to u`$ from $I_g$, gives the same red table $J$. Its nonzero answers are sinks $t,r$ and source $u$. Only rows $`r,u`$ change from the first side and $`t,u`$ from the second.
* Use any $n-1$ blue spares in cyclic order. Index them for each $f$ by the ordered list of $`R\setminus\{t\}`$, including any ineligible position. Take three successive spares $`v_1,v_2,v_3`$ beginning at the position for $r$. Add $`t\to v_1`$ and $`v_2\to v_3`$ to $I_f$ to obtain the blue table $L$. These spares are exactly its three nonzero answers. A spare appears in at most three choices per $f$.

In particular these are the original kind of completions, on the full $4n$ vertices with the red spares unused. They are fixed before the seed is drawn. Only $J,L$ receive the promised success guarantee.

## Counting the three applications

For a fixed seed choose any accepting name on each filled control, once before choosing the deletion. Mark its rows with at least $a$ setup reads or more than $h$ additional reads. Each filling has at most

```math
D_*=\frac{p}{a}+\frac{b}{h+1}
```

marked rows. Let $H_f$ be the probability over the filling that some marked row is in $`S_f=\{r,u,v_1,v_2,v_3\}`$, and $H_g$ the analogous probability on the second control for $`S_g=\{t,u\}`$. They depend on the ordered choice and seed.

1. On $J$ the event that some accepting name is light on $S_f$ has probability at least $`1-H_f-\eta`$, by transport from $I_f$.
2. On the **same law** of fillings of $J$ the corresponding probability for $S_g$ is at least $`1-H_g-\eta`$. On their intersection and success on $J$, uniqueness forces the two names to coincide. All reads of that name and the shared setup coincide too. The common name reports red and is light on the union.
3. A red accepting name light on the union thus exists with probability at least $`1-H_f-H_g-2\eta-\Pr[\text{failure on }J]`$. Transfer this event from $J$ to $L$ using all six monitored rows. It forces failure on $L$.

Thus for each ordered choice and fixed seed,

```math
1\le H_f+H_g+3\eta+
\Pr[\text{failure on }J]+\Pr[\text{failure on }L].
```

All probabilities here are over fillings. On averaging over seeds each failure term is at most $1/3$ by the pointwise guarantee. Each active mark is charged at most twice on the first side, as $r$ or $u$ by injectivity, and twice on the second by the involution. A blue spare mark is charged at most three times on the first side only. No common filling across the two controls is required. Sum, averaging each control over its own uniform filling. With $C$ controls and at least $`(n-2)C`$ ordered choices we get

```math
4D_*C\ge(n-2)C(1/3-3\eta),\qquad
\frac{p}{a}+\frac{4q+e}{h+1}\ge\frac{13(n-2)}{192}.\qquad (2)
```

As $`a=\Theta(k)`$ and $`h+1=\Omega(k/(\log k)^2)`$, this proves (1). The same method gives (2) with $`(1-2\epsilon-3\eta)/4`$ in place of $13/192$ for failure cap $`\epsilon`$ when that coefficient is positive. Shrinking the constant in $h$ allows any fixed $`\epsilon\lt1/2`$.

## Checks and proof boundary

[Exchange.lean](Exchange.lean) checks leaf averaging, merging two events under the common-name implication, the three probability comparisons, the sum of incidence charges and the last averaging and constant in (2). The graph involution, the cap of four per item, the hypotheses on matching names and the application to the specified graph layouts are hand arguments. All five Lean 4.19.0 reports list `propext`, `Classical.choice` and `Quot.sound` at trust zero.

[check_exchange.py](check_exchange.py) enumerates 84,636 ordered choices for four through seven active red vertices, including auxiliary sizes that are not powers of two, with the original numbers of red and blue spares. It checks the changed rows, answer sets and charges including the reversed side. For [the coupling tests](coupling.md) it checks 819,200 pairs of addresses and destination prescriptions on adaptive toy trees, the exact deficits of three block selectors and 16,384 distinct positions in one last-field slice of the spare construction at $k=32$. The slice uses a legal direct sum matrix, exercising the stated minimum-weight hypothesis. The tests do not instantiate an exponential pointer table at that width.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-redundant-seeds
python3 -B "$d/check_exchange.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Exchange.lean")
```
