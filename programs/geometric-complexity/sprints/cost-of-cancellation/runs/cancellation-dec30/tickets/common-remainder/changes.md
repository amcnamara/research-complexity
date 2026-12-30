# How far must the row functions change?

These comparisons are for the common subtraction over **all** words within a class. Use the same given table and experiment as [the obstruction](obstruction.md). The first result gives a restriction a successful redesign must escape. The second locates the order of the number of fresh rows needed just to suppress arbitrarily large inflation. It does not attain the small remainder asked for at counting cost.

## Bounded signed changes still fail

Fix the actual rows of (11) or any optimal row choices from [the second lift](lifts.md). On a class with law $\mu$, let $F$ be their matrix. Allow a common space $V$ of dimension $\lfloor p/256\rfloor$ of arbitrary functions, without charging for them in the lower bound. Suppose new nonnegative row functions $u$ for representing the shifted columns each have an expression

```math
           u=Fa+v,\qquad v\in V,\qquad\space
           \sum_j |a_j|\,\mathbb E_\mu F_j\le C\,\mathbb E_\mu u,       \qquad (21)
```

with $1\le C\le K/4$. The coefficients can be signed. Both the space and these expressions may depend on the class. The original rows satisfy this with $C=1$, as do all nonnegative combinations of those rows and fresh nonnegative functions in $V$. Any physical extra rows in an actual table must still be counted.

The proof of (5) annihilates $V$ at the cost already allowed for extra functions. Hence every newly allowed $u$ satisfies
```math
                   2(K/C)|\alpha\cdot u|\le\mathbb E_\mu u.
```
Use the selector and left label from the shattered coordinates in that proof. Take the word with just that selector and label, and the same selector with empty payload. Their losses are $`b_{ia}`$ and zero. There is no need to test an entire block cut here. Formula (6) at $K/C$ gives

```math
        \mathbb E_\mu d\ \ge\ \frac b2\big((K/C)(1-\delta)-(1+\delta)\big)\space
                              \ \ge\ Kb/(4C).                        \qquad (22)
```

This holds on classes of total mass at least $1/8$ if (21) holds throughout. The residual is always nonnegative by the zero-loss column. In particular, an $o(s/\log^7 s)$ unconditional remainder requires that on classes of mass at least $1/8-o(1)$ **no** choice of the small space can achieve (21) for all the needed rows even at $C=K/4$. This compares changes of functions relative to the input table. It gives no absolute lower bound for unrelated rows. The product presentation can recover $f_i$ by subtracting two rows with a large common part, an operation with no uniform relative cost guarantee of the form (21).

## A quadratic addition to the rows caps the inflation

Take the constant label. The test law has $\mathcal H(X)\ge h-0.005 b^2$ in bits. Some coordinate $e$ has positive sign probability between $1/3$ and $2/3$, since otherwise subadditivity gives at most $hH_2(1/3)\lt0.95h$. For $t_e=1/2+2(X_e-1)/\delta$ this means $0\lt\mathbb E t_e\lt1$. In the first two input maxima of [the readings](readings.md), the active arguments at the mean price are $t_e$ for $\max(0,t_e)$ and zero for $\max(0,t_e-1)$. Write

```math
         d_e=(-t_e)_++(t_e-1)_+ .
```

This is the sum of the actual two slacks for those active arguments. On every sign price in the experiment it is between $0.49$ and $0.51$. This reasoning also uses only the active weights for the completion variant.

Before choosing the observation or experiment, append the following $4h+1$ nonnegative rows in the full direct model, initially unused in the table,

```math
   P,\quad X_{aj},\quad b_{iv},\quad\space
           \left(4h d_e-\sum_{aj}X_{aj}\right)_+\quad (1\le e\le h).    \qquad (23)
```

These are just the active-coordinate functions in the plain completion case. One can charge each by appending a nonnegative variable to the tested price equations as in [the table construction](construction.md). This keeps an exact tested outer lift, with no assertion of the same outer projection as (18).

Use any translation maximizing at the mean completed price and one fixed decomposition over all the words. Each component maximizes at the mean. In (10) the mass on either of the two indicated active inputs is at least one, by equality of total cost with support at the mean and strict input choices. The empty-payload winning column, using its presentation in (11), pays the whole deficit $\Delta$ at this translation. Each indicated nonterminal slack row is scaled by $M$. Lower its common column coefficient by $4h/M\le1$ at each of the two positions. Here $B$ can be taken at least $P$ in the construction. This leaves a nonnegative offset vector paying $\Delta-4h d_e$ on the experiment. The same calculation works with the second lift using the winning preimage (19) and any of its optimal multipliers.

The remaining shift $d=4h d_e$ dominates $`\sum X_{aj}`$ on the experiment. By (1) one has

```math
 L_w(c)+d=\left(d-\sum_{aj}X_{aj}\right)_+ + P(1-k)^2\space
                 +\sum_{aj}X_{aj}(1-x_ax_j)+\sum_{iv}b_{iv}y_ix_v.     \qquad (24)
```

These are simultaneous nonnegative columns on (23). Adding the offset gives the correct entries before subtraction. Use priority at the chosen sums as in (3). The per-class refactorization is required only on the class. The identity (24) need not hold on the entire fractional continuum at that chosen $e$. The initial table with the extra rows still represents all prices and all translations.

Thus allowing $O(h)$ fresh row functions gives a residual at most $2.04h$ independent of $K$ and of the old table magnitudes. For plain optimal completions, the Jensen expression (27) of the predecessor can include an additional difference at the mean if the mean lift is not minimizing there. In the free segment example the objective is constant in the spare payment and the mean pair is legal, so there is no such difference. In the direct model it is identically zero as well.

For $K/s$ tending to infinity, (14) and (24) give matching order $\Theta(s^2)$ of the number of additional nonnegative rows to reach an $O(s^2)$ remainder when keeping the old rows. This is an order bound on extra functions for the stated class optimization. Changing the whole lift at once can remove the added payment with **no** increase, as (18)–(20) demonstrate.
