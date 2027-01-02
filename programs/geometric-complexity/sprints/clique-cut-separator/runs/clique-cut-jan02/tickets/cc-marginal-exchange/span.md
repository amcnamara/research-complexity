# Moving hidden cells without identifying the law

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · candidate on the [registered grid](../../../../MODEL.md#the-registered-test). Write $k=3r$, $`d=\binom k2`$, $`W=dJ`$, $`N=2dW`$, $`H=2^W-1`$. At binary inputs the following single lift accepts **only genuine arrays**. It accepts every encoding of

```math
       Y=B+R,\qquad B\text{ invariant within at most }q\text{ cells},
         \qquad \mathrm{rank}\,L(R)\le h,                           \qquad (1)
```

where both parts are genuine. Here $L$ inserts the diagonal of singleton masses, the row sums divided by $r-1$. Invariance only of the pair readings suffices, by symmetrizing a generating measure. All weights may be real. The partition, background count distribution, residual span and all mask weights are unknown. The first bound is polynomial in

```math
                k,\ W,\ (k+1)^{O(p)},\ 2^{O(qp)},\qquad p=q+h.     \qquad (2)
```

This is quasipolynomial for polylogarithmic $q+h$. The only factor here that can require more than polynomial cost at constant $q$ and logarithmic $h$ is locating exceptions in the diagonal calculation.

## What an observed space buys

Use $q$ nonempty cells by refinement if necessary, with $1\le q\le k$. Write $E$ for their indicator matrix with one unit row per label. Fill the missing diagonal of the observed pairs by the **unknown** matrix

```math
          M=E\Theta E^\top+U,\qquad U=L(R)=\sum_a w_a aa^\top.     \qquad (3)
```

Here $\Theta$ gives the background reading between cells, including the reading on distinct labels of the same cell. Put zero for a singleton cell's unused diagonal. The vectors $a$ are residual mask indicators of positive weight $`w_a`$. Thus $M$ has rank at most $p$. It can be indefinite. Its diagonal need not give the singleton masses of $Y$.

Suppose for now the input supplies a rational matrix $F$ of rank $m$ with $`\mathrm{im}\,M\subseteq\mathrm{im}\,F`$. Only $F$ is needed. On the correct branch every residual mask lies in the column space of $`[F,E]`$. Indeed, for $v$ perpendicular to that space both $Mv$ and $`E^\top v`$ vanish. Thus $`\sum_a w_a(a^\top v)^2=0`$. Positivity gives the assertion even if parts of the two terms in (3) cancel.

Choose an ordered row basis of $F$ deterministically. Guess at most $q$ additional sites and the cell labels on all chosen sites, so their rows form a basis of $`[F,E]`$. A correct guess exists. Reject dependent bases. Call the basis index set $I$. A proposed cell $b$ for label $i$ is eligible only if $`(F_i,e_b^\top)`$ is in this row span. Here $`e_b`$ denotes a cell unit vector. Write $`\lambda_{ib}\in \mathbb R^k`$ for the unique coefficients supported on $I$. Use the original cells at basis sites. Real choices of coefficients are unnecessary since this is a rational interpolation on the guessed basis.

### A small set of witnesses

For the true basis guess consider the subspace of cell differences

```math
          D=\{E^\top v:F^\top v=0\}.
```

Two cells $c,b$ have the same eligible sites precisely when $`e_b-e_c\in D`$, by subtracting their row representations. Each such difference induces a well-defined change $`\delta_a=a^\top v`$ in each residual mask for any $v$ giving that difference. This follows from the column space assertion. Interpolating the proposed move of a true $c$-site $i$ to $b$ gives exactly $`a_i+\delta_a`$.

Within each group of eligible cells, subdivide the cells by the requirement that their differences have **integer** changes on every residual mask. This is an equivalence relation by additivity. A set of at most $q-1$ residual masks already gives the same subdivision. Start with the eligibility groups and, while a pair still needs separating, take a mask with noninteger change there. Each step increases the number of parts. Guess just the binary readings on $I$ of these witnesses. Retain a proposed cell only when its interpolated value on every guessed witness is zero or one. Every true assignment passes, and the true guesses exclude all noninteger changes.

**Why the other masks automatically pass.** Take any true $c$-site $i$ and true $b$-site $j$ and a difference vector $v$ as above. Then $`Uv=-E\Theta(e_b-e_c)`$ is cell-constant. With $`u_i,u_j`$ the corresponding label unit vectors,

```math
      \sum_a w_a\delta_a^2=v^\top Uv
         =(u_j-u_i)^\top Uv=\sum_a w_a\delta_a(a_j-a_i).            \qquad (4)
```

For each integer change the left summand dominates the right, since $`a_j-a_i\in\{-1,0,1\}`$. Thus equality holds separately. Every nonzero change equals $`a_j-a_i`$, and every interpolated mask entry is binary. This works even if many cells can move simultaneously. It is enough to use the sign of each individual gap. There is no positive lower bound required on a weight.

### Choosing a replacement

Guess the $q$ cell sizes. Choose any eligible assignment with these sizes passing the witness tests. Keep a Boolean table of achievable count vectors after each label, with one transition for each retained cell, then backtrack by the first feasible predecessor. There are at most $`(k+1)^q`$ vectors per level. Write $E'$ for the resulting assignment and $T$ for the matrix with rows $`\lambda_{ib}^\top`$ at the chosen cells. On the true guesses

```math
                 TF=F,\qquad TE=E',\qquad TMT^\top=M.
```

The last identity uses symmetry and the column containment. Each $Ta$ is binary by (4) and has sum $r$, because the column sums of $`[F,E']`$ equal those of $`[F,E]`$. Transport the background to the new cells by any size-preserving correspondence. Its off-diagonal readings are now given by $`E'\Theta E'^\top`$. Together with the transformed residual masks at the old weights they reproduce every pair exactly by (3). The true assignment need never be singled out. The number of guesses for given $F$ is bounded by

```math
       (k+1)^{2q} q^{m+q} \;2^{(q-1)(m+q)}                         \qquad (5)
```

using empty slots for extra sites and padding witness lists by zeros.

## Supplying the space without the diagonal

Start from off-diagonal readings only. Repeatedly take the first nonzero off-diagonal pivot $i,j$, update the surviving entries by subtracting $`M_{uj}M_{iv}/M_{ij}`$ at $u,v$ and retire both indices on both sides. All three entries used are off the diagonal. Stop at zero remaining off-diagonal entries, failing above $p$ pivots. Keep the ordered lists $I_0,J_0$ of pivot rows and columns. With $t$ pivots the selected square submatrix is invertible and the full residual after ordinary rectangular elimination has rank at most $p-t$. On the remaining sites the residual is diagonal. It has at most $p-t$ nonzero positions. This is the same rank drop as in [the repeated scalar calculation](../cc-marginal-quadratic/background.md#finding-a-repeated-diagonal-value) at `86d26dff56527abc07bdb09de8d8ebb6236d8a82`.

Guess those exceptional sites. Put them and both pivot lists in $P$. Use as columns of $F$ the unit vectors on $P$ and the observed columns on $P$ restricted to its complement and extended by zero. Thus $`m\le2|P|\le4p`$. Indeed on the complement even the true diagonal agrees with

```math
            M_{\cdot,J_0}(M_{I_0,J_0})^{-1}M_{I_0,\cdot}.
```

The product is interpreted as zero for no pivots. All columns of $M$ therefore belong to the supplied space. At most $`(k+1)^{p-t}`$ guesses suffice. In particular constant residual pivot deficiency is already enough for polynomial size at constant $q$ and logarithmic $h$.

## One sound system

Every guess is a deterministic proposal depending only on the input bits. For each returned partition list both kinds of genuine mass-one columns below.

1. Enumerate all count vectors in $`\{0,\ldots,r\}^q`$ of total $r$ within the cell sizes. Use the uniform mask with those counts. For counts $`n_i`$ and sizes $`s_i`$ its pair entries are $`n_i n_j/(s_i s_j)`$ across cells and $`n_i(n_i-1)/(s_i(s_i-1))`$ within a nonsingleton cell. These columns span every invariant law by conditioning on counts.
2. Enumerate all binary strings on a row basis of $`[F,E']`$ of size at most $m+q$. Extend by row interpolation and keep only binary vectors of sum $r$. List their clique indicators. This includes all transformed residual masks for the correct guesses.

Failing guesses only return invalid slots. **Pool all valid columns across guesses**, allowing arbitrary nonnegative weights reproducing $Y$ exactly. Even wrong guesses contribute only genuine columns. This supplies one common witness with no free discrete choice and no need to charge a separate disjunction. Soundness is independent of all promises on the generating decomposition. Zero works by zero weights. Every negative entry and every negative loss is excluded, since a pure mask has normalized loss $`(j-1)(j-2)/2`$ at intersection size $j$. The entire free region outside the genuine cone is rejected. Every duplicate signed name has the same outcome. This retains the original common winner and all ties and strict losing signs, with no margin or shift choice.

Let $g$ count all two-input AND gates of the deterministic list generator, using free NOT. With $A$ total guesses, allocate $`K=A((r+1)^q+2^{m_{\max}+q})`$ slots using $`m_{\max}=4p`$. For a slot with validity bit $f$ use mass $`0\le x\le dH f`$. This bound follows from the total edge sum of any accepted nonnegative array. Multiply each pair reading of a column by $`D_0=(k!)^2`$ to get an integer of at most $`b=1+\lfloor\log_2 D_0\rfloor`$ bits. For each coefficient bit $u$ impose $`0\le z\le dHu`$, $`x-dH(1-u)\le z\le x`$. Then $z=xu$ at binary inputs. Equate the digit-weighted sums to $`D_0Y`$. An AND costs four inequalities by the same rule at unit bound. Including the external cube the price is at most

```math
                           2N+4g+(2+4db)K .                        \qquad (6)
```

Gate inputs are forced from the two original fields by exact subtraction with borrow, ignoring failed negative inputs since the final equations exclude them. All pivot values are ratios of minors of the original integer readings, with $`O(k(W+\log k))`$ bits by determinant expansion. Feature matrices use original entries and units. Basis coefficients again use such minors. Use reduced fractions, ordinary digit operations, polynomial-bit comparisons and bounded loops with first-index selectors, testing denominators before division. Euclidean reduction takes polynomial bit cost by halving within two remainder steps. Pad table, interpolation, count and mask slots to the displayed bounds. Thus $g$, the number of generated coefficients, their bit lengths and generation time are polynomial in (2). The [width calculation](../cc-marginal-quadratic/fold.md#one-copy-of-the-supplied-lift) at the same revision uses integer comparisons. This is a uniform physical construction given the caps.

## Status

[Move.lean](Move.lean) checks the binary difference condition and the weighted saturation step of (4) for unit changes. For an integer of absolute value at least two its gap is strictly positive by the same one-line estimate. At trust zero Lean 4.19 reports `propext`, `Classical.choice` and `Quot.sound`. The span, assignment, exchange and cost proofs are manual. The orbit columns and binary span enumeration build on [the group-count proof](../cc-rational/counts.md) at `aabdb159be0572738c121f945943f4ce277dc39d` and [the residual construction](../cc-marginal-quadratic/background.md) cited above. The hidden partition and the use of (4) to replace it are separate deductions. Priority and independent review remain open.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-exchange
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Move.lean")
```
