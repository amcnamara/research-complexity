# A second check of the centred square on a long strip

The [pinned argument](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/scalar.md#average-the-cut) chooses another arc after seeing a start or end. I checked this step by using three fixed piecewise linear functions and the diagonal of a joint probability table. The diagonal matters because the same event can be tested twice for the cost of one reading. No positivity assumption on arbitrary squares is needed.

Work under one retained long-strip outcome of [the row experiment](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/scalar.md#choose-the-row). All equalities denoted by $`\doteq`$ are identities in conditional mass, valid also after adjoining any one of the indicated tests. Products are expanded by taking the joint law on the union of the requested names. Any comparisons between tests that neither test asks for are summed out. This convention includes the retained observations.

## Partial steps and their charges

Let $`A,U,F`$ count corners, uncovered nonisolated names and missed eligible votes. Put $`D=A+U+2F`$. A checked cell with no winning tail is bad. Denote its count by $H$. In the row of the retained strip keep cells with a good vertical strip through height $l$ and horizontal edges between such cells avoiding a target with first-column flag $X$. Here $`l=2\lceil\log_2(2^{15}n)\rceil`$. Count the cells left with no incoming edge by $S$.

I verified the following input to the calculation.

```math
 D \doteq S+J,\qquad J\text{ is a sum of indicators with nonnegative integer multiplicities.}
```

In detail, from a good source a step has a checked target, and the reciprocal port there recovers the source even when the target fails its own vote test. Hence in either direction the number of missing good incoming steps is $H$ in conditional mass. Denote these missing-target counts by $`N_v,N_h`$. Let $b$ be the retained bottom of the strip. Subtract the strict source prefix below $b$ from the weak target prefix through $b$ with weight $X$. For a good source the difference counts wrap targets. Removing the missing terms gives tied first-column mass

```math
 T \doteq A-H_f+N_g ,
```

where $`H_f`$ counts bad first-column sources strictly before $b$ and $`N_g`$ counts missing vertical targets in the first column through $b$ outside the first row. This also covers a wrap with source tied to $b$.

Let $`I_X`$ count nonintact first-column strips based in the tied row. The other starts are intact targets outside the first column with no good horizontal predecessor ($`B_0`$), or with a good horizontal predecessor whose strip breaks ($`B_1`$). Thus $`S=T-I_X+B_0+B_1`$ in mass.

For a charge in $`B_1`$, follow its predecessor to the first bad cell on its upward strip. That cell alone together with the retained list determines its height by the unique tie to the list. Every step before failure had a good source, so this includes the last step **into** the bad cell. Reverse that many steps, checking good predecessors, and take the horizontal step. Check the recovered target's intact strip, the flag and the first failure again. These two tests recover each other's endpoints on their common extension. Expanding over endpoint pairs and summing in the two orders gives $`H-B_1`$ as the mass of bad cells failing the reverse test. Mere absence of collisions in one sample would not justify subtraction between different marginals.

Substitution gives the following explicit expansion.

```math
 J=U+(2F-3H)+H_f+(N_v-N_g)+I_X+(N_h-B_0)+(H-B_1).
```

Count $F$ by owner using the root and slot incidence. Each bad owner has at least two missed eligible positions, so it pays at least four before the deduction of three. A good owner pays twice its missed count. The other differences are complements of tests, by the reverse test above and the definitions of the two missing-target terms. This proves the required nonnegative expansion even under the extra conditioning. The argument needs no approximation of a fractional count by an integer.

## Three fixed functions

Use the multiplier word of $b$. Its circle has modulus $`m\ge 2^{l/2}\ge2^{15}n`$ by the [carry identity](https://github.com/amcnamara/research-complexity/blob/d7745b2c4b805ceb92a77621c98b0bb8ec7f7f42/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-scans/strip.md#the-phase-of-a-strip). Each intact cell of this word gives an interval starting at a residue $a$ with length $d$ from one to six. Let $p$ be the first residue of the retained cell. Write the backward distance from $p$ to $a$ as $`u=(p-a)\bmod m`$ in $`[0,m)`$. Scale by $`3/m`$ and put

```math
 x=3u/m,\qquad h=3d/m,\qquad
 e={\bf1}_{x\lt h},\qquad y=x-h+3e.
```

Thus $y$ is the scaled backward distance of the point just **after** the interval. Equality $`x=h`$ puts that endpoint at the anchor and leaves the anchor uncovered. For $`i=0,1,2`$ put

```math
 f_i(x)=\min(1,\max(0,x-i)),\qquad
 z_i=f_i(x)-f_i(y)+e .
```

We have $`0\le z_i\le h`$. Off the wrap this uses monotonicity and slope at most one. At a wrap use $`f_i(0)=0`$ and $`f_i(3)=1`$ on the two pieces of total length $`x+3-y=h`$. Let $`Z_i`$ sum these terms over the word. Under every permitted additional conditioning,

```math
 0\le L[Z_i]\le 18n/m .
```

There are at most $n$ possible root names and each contributes at most $`18/m`$.

Write $K$ for $J$, plus the starts of all other words, plus the intervals of this word covering $p$ except for the retained interval. For this word set

```math
 R_i=K+\sum_{\rm starts} f_i(x)+\sum_{\rm ends}(1-f_i(y)).
```

Each kept edge cancels an ending value against the next beginning value because the new start is the old endpoint and the word is preserved. The horizontal source and target tests are reciprocal. In particular starts and ends have equal mass, since each counts all intact cells of the word less the kept edges. Summing the identity defining $`z_i`$ therefore gives

```math
 \Delta=D-1 \doteq R_i-Z_i \qquad (i=0,1,2).
```

The subtracted unit is exactly the retained interval. The same identities hold against each test used below.

## Testing the diagonal

Write $`R_1`$ as a weighted sum of indicator events with an index for each copy of an integer contribution. Split a start or end by the actual residue read, so its coefficient is fixed on that event. Call the events $`E_a`$ and their coefficients $`w_a`$. For each positive coefficient choose $`i(a)=0`$ on starts and on the common terms of $K$, and $`i(a)=2`$ on ends. The coefficient of **that same event** in $`R_{i(a)}`$ is one. Indeed

```math
 f_1(x)\gt0\ \Longrightarrow\ f_0(x)=1,\qquad
 1-f_1(y)\gt0\ \Longrightarrow\ 1-f_2(y)=1 .
```

Consequently $`L[E_a R_{i(a)}]\ge L[E_a]`$ by the diagonal term, since all other joint terms are nonnegative. Each of $`L[E_a Z_1]`$ and $`L[E_a Z_{i(a)}]`$ is at most $`(18n/m)L[E_a]`$. This bound is a conditional count after fixing $`E_a`$, including its comparisons.

Use the middle identity against $`\Delta`$, the selected outer identity against each $`E_a`$, and the middle one against $`Z_1`$. This gives

```math
 \begin{aligned}
 L[\Delta^2]
 &=\sum_a w_a L[E_a(R_{i(a)}-Z_{i(a)}-Z_1)]+L[Z_1^2]\\[0pt]
 &\ge (1-36n/m)L[R_1]+L[Z_1^2]\\[0pt]
 &\ge \tfrac12 L[\Delta].
 \end{aligned}
```

Here $`Z_1^2`$ expands as nonnegative products. The estimate is valid even if $`L[\Delta]`$ is negative. No identity was multiplied by an unobserved global random count. Each use needs only the additional test in that summand. This recovers the long-strip bound using the same simultaneous names as the original argument.

## Checks

[Potential.lean](Potential.lean) verifies the functions, endpoint cases and diagonal inequality given the joint table identities and residual bounds. [strips.py](strips.py) checks the inverse on adjacent rows of unequal widths, using partial injections with a distinguished intact strip. In 111,540 cases with widths four, three, four, three no two distinct targets could charge broken predecessors simultaneously. Widening the first two rows to five and fixing the first injection gave 98,280 cases including 288 with multiple charges. The two families included 2,736 cases with a charge at height three. These are controls of the inverse argument only. They impose no global graph or commutation assumption.

The same script checks 111,042 intervals including 1,116 with endpoint at the anchor, plus 19,440 concatenations with arbitrary erased internal joins. It uses integer scaling. The interpretation of the conditional table identities, the strip inputs and the level budget are hand arguments.

```sh
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-free
python3 -B "$here/strips.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --version
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin < "../$here/Potential.lean"
)
```
