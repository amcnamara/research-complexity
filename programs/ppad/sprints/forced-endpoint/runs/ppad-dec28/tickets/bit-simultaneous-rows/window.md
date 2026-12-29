# An obstruction at arbitrary delay scales

**Claim.** With the [parent assumptions and reductions](../bit-four-excess/verify.md) at `1932fa7f68727426b99c404ea509650bd02dae5e`, the last predecessor case also has

```math
 L\lt N^{16},\qquad N=100(M+1).
```

Take two explicitly printed maps on $M$ bits, arity at most two, at most three reads of each coordinate across both maps, and at most four coordinates read three times. The valid zero source is required. The claim covers the predecessor with one active XOR and one active nonaffine binary row. Joining it with the parent gives the same bound for every input meeting these assumptions, on both promises and on mixed inputs.

The proof uses the physical reduction up to the existence of a starting row. It excludes even a relaxation that drops the other forward equation from the subsequent local tests. This handles a second row that repeats the XOR as well as one that adds restrictions. No bound on the reduced delays is needed.

## Reduction to signs

Suppose there are at least $`N^{16}`$ edges. The parent's [phase argument](../bit-four-excess/phase.md) uses the joint charge of the two proposals. Each direction has precisely two binary rows on the active face. No inactive output reads a varying input. By the [depth argument](../bit-four-excess/tracks.md) every varying coordinate is a translate of one of the two predecessor root signals. There is one forward binary row at each of the two maximal depths. In each group of length $k$ the depth multiplicities $`n_i`$, the uses $`h_i`$ at the four binary rows and the third reads $`e_i`$ satisfy

```math
 n_{-1}=n_k=0,\quad n_0=n_{k-1}=1,\quad
 n_{i-1}+n_{i+1}+h_i=2n_i+e_i,\quad
 0\le e_i\le n_i,\quad \sum_{\text{both groups},i} e_i=4 .
```

In particular the proof does not assume unit multiplicity at the other depths. Each repeated copy has its own charged name.

Use the [first-one alignment and sign table](../bit-four-excess/xor.md). Both normalized signals $U,V$ vanish through time zero and equal one at time one. The predecessor equations extend to the zero past because the predecessor fixes zero. The XOR equation is

```math
 U_t=V_t\oplus Y_{t-h},\qquad Y\in\{U,V\}.
```

The predecessor AND defining $`U_t`$ has first input $`V_{t+p}`$ and second input one of $`V_{t+q},\neg V_{t+q},\neg U_{t+q}`$. The forward row for a group $W$ that starts at word time one uses two literals at delays $m,n$ and has value one on raw zeros. If both groups start then either may be used. In these equations

```math
 1\le h\le M,\qquad 1\le p\lt q\le 2M,\qquad
 1\le m,n\le 3M,\qquad Y=U\ \Longrightarrow\ h\lt p .
```

These are normalized shifts. For instance, at depth $j$ of a group of length $k$ whose first maximal-depth one occurs at word time $c$, the delay into the starting row is $k-j+c-1$. It is strictly positive. The starting equation applies only for $`t\ge1`$.

The parent sign filter excludes implication cycles on the four literals and a starting row driven only by its own group. This leaves 24 choices before choosing $Y$. For identical starting literals, order the delays $m\lt n$. Equal delays on identical literals would give a signed copy and on opposite literals a constant. Both violate the parent's signal tests. For opposite literals we simply impose $m\ne n$.

[Translated counts](runs.md) exclude the NOR of two delayed $U$ inputs starting $V$ when the backward input is negative $V$, in both orientations. They also exclude three specified coincidences of delays. The remaining 46 cases are checked below. Each case is a theorem about symbolic delays.

## Sampling the first change

Instead of bounding any delay, look at positions close to the origin in the five **coefficients**. For an integer vector $x$ put

```math
 \tau(x)=x_1h+x_2m+x_3n+x_4p+x_5q,\qquad
 t(x)=1+\tau(x),\qquad S(x)=[\tau(x)\ge0].
```

Use unit vectors $`e_h,e_m,e_n,e_p,e_q`$ in this order. At each vector of one-norm at most six impose the three equations, with each lead or delay represented by adding or subtracting its unit vector. In the starting equation multiply the right side by $S(x)$. That is exactly the prescribed zero past when $`t(x)\le0`$. The backward equations have no such mask. At one-norm at most seven impose zero bits wherever $S(x)=0$. All bit observations have $`t(x)\le 1+21M`$, safely within the depth equalities, which hold through at least $L-4M$. The origin has $S=1$. It forces the starting bit to one since its two arguments are in the past, and the XOR forces the other bit to one.

The order information needed is finite. Let $P$ consist of the unit vectors, $`e_q-e_p`$, $`e_p-e_h`$ when $Y=U$, and $`e_n-e_m`$ for identical starting literals. Their time increments are strictly positive. The nonzero increments in `apart` of [Window.lean](Window.lean) implement the opposite-literal restriction and exactly the coincidences in [runs.md](runs.md).

* $`S(x)\lor S(-x)`$ always holds. At a nonzero increment the two flags cannot both hold.
* If $`j\in P`$ then $`S(-j)=0`$ and $`S(x)=1`$ implies $`S(-x-j)=0`$.
* Two nonnegative increments sum to a nonnegative increment. Two negative increments sum to a negative one. Use this for $x,j$ and for $x+j,-j$.

For example a forced one at offset $x$ implies $S(x)$ and therefore forces both bits at $-x-j$ to vanish for every $`j\in P`$. This couples samples on opposite sides of the source. Time coincidences among different vectors need no detection. An actual history assigns consistent values automatically. The contradiction survives allowing the sampled bits at such vectors to be separate variables.

## Verification

[Window.lean](Window.lean) defines `History` with an arbitrary additive integer time, the sign restrictions, zero past and the three equations on these two finite balls. No extra monotonicity or period hypothesis is built into its bits. For every choice of [samples](samples.txt), `sample_ok` and `formula_ok` prove that a history gives a satisfying assignment to the sampled clauses. The clause generator guards the radius and the permitted inequalities. The numbering is checked by decoding the entire formula. The theorem `checked` uses `Std.Tactic.BVDecide.LRAT.check_sound` to exclude a history if the supplied certificate passes.

[Replay](replay.py) matches the full manifest against the [parent sign enumeration](../bit-four-excess/signs.py). The first four fields are the backward AND, starting side, direct side $Y$ and starting gate. Uppercase denotes a positive literal. The other fields are semicolon-separated samples, each with a letter and zero, one or two coefficient vectors. `O` selects the origin, `P` positivity, `N` a nonzero increment, `S` totality, `A` strict translation and `T` the sum rules. `Z`, `B`, `X` and `F` select the past, backward AND, XOR and starting equations. Short lists were found by taking unsatisfiable subsets of these finite Boolean tests with Z3. Their selection is outside the proof.

For each line Lean emits the clauses. The bundled CaDiCaL supplies a text LRAT trace. The script asks Lean for the theorem `History c → False` with that exact case, using `native_decide` to check the trace and the numbering. Both channels use the same Lean definitions. Neither program's unsatisfiability verdict alone is a premise. From the checkout root run

```sh
export PATH="$HOME/.elan/bin:$PATH"
python3 -B programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simultaneous-rows/replay.py
```

All 46 instances passed with Lean 4.19.0 and its CaDiCaL 2.1.2. The total was 31,425 clauses. The largest instance had 1,543 variables and 3,661 clauses. The generated theorems report `propext`, `Classical.choice`, `Lean.ofReduceBool` and `Quot.sound`. This trusts Lean's compiled evaluation. The reduction from the maps, sign classification and its correspondence with the manifest, the translated-count argument beyond the local lemmas, and the passage from actual histories to coefficient vectors remain paper steps. The finite check has no cutoff on a delay or its ratios to other delays.
