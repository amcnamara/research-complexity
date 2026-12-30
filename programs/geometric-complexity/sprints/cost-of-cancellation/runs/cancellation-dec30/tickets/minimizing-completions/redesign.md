# The cost under unrestricted redesign

Let $W(n,P)$ be the minimum width of [the full all-column table (7)](transfer.md) for $K_n$ over arbitrary additions. Fix any particular closed $K'$ from [the long segment construction (12)](../overlapping-columns/chords.md) with $0\lt\rho,\epsilon\le1/2$. Keep this subfamily fixed even while changing the addition. Let $T(n,s,P)$ minimize $r+g_0$ over tables on **all** $K'$, together with a legal system (8) attaining the good-minimizer condition for **all** $K_s$. Use ordinary coordinate inclusion, the same penalty, and $1\le s\lt n$. Then

```math
      W(s,P)\ \le\ T(n,s,P)\ \le\ W(n,P)+5n^2+4.                    \qquad (20)
```

If also counting the lift of the addition, define $W^+$ by minimizing $r+b$, and $T^+$ by minimizing $r+b+2g_0$ to charge both uses. Then

```math
           W^+(s,P)\le T^+(n,s,P)+1,\qquad\space
           T^+(n,s,P)\le W^+(n,P)+5n^2+6.                           \qquad (21)
```

The lower comparisons follow from the transfer. The upper comparisons are constructive **conditional on a full table**, with no gate or optimizer hypothesis on it. The chosen retained set and even the completion system for the upper comparison can precede the design of that table.

## One free segment

Copy the weights among active payload labels. Set all other weights to one. At each active selector keep its given totals on active labels by paying every edge to an unused label whenever just one endpoint is unused. Split edges between unused labels equally. All unused totals at these selectors are then fixed. At each unused selector start with half of each incident edge at each end. Designate one unused selector $i_0$. At just this selector, on one edge between unused labels, replace the half shares by $(1+\beta)/2,(1-\beta)/2$ for $-1\le\beta\le1$.

This uses **two inequalities**, with all visible totals linear in $w,\beta$ by reading unit scale. No variables for realizing active assignments are needed. Existence follows from $w\in K_s$. Every completed price belongs to $K_n$ and all smaller losses agree upon setting the unused bits to zero. Each fiber is a segment of length $\sqrt2$. Therefore at least a fraction $1-\epsilon$ of that fiber is retained, including on the tied wing. This statement alone makes no assertion about which part minimizes an added support.

## Paying for independence of the spare selector

Take any full table with parameters $r,b,Q$. Let $E$ reset the payments at $i_0$ to halves while retaining the entire weight matrix and all other totals. This is linear and preserves the full domain. Use the addition $E^\top Q$, which costs at most $b$ inequalities and has support $h_Q(Ev)$ at $v$. It is constant on every segment above. All completions now tie, so retained minimizers exist at every smaller price.

The following modification of [the selector gluing proof (8)](../overlapping-columns/overlap.md#proof-of-8) supplies the entire larger table. Fix an original presentation $z\in Q$ for a translation $E^\top z$. Use the row at $Ev$. If the word has just one selector and it is different from $i_0$, take the original column for the same word translated by $z$. Otherwise take an original column with one selector and empty payload translated by $z$. In every case this pays **the whole translated deficit**, and in the first case the entire loss as well.

For the one-selector case at $i_0$, choose one realizing payment $`t_{aj}`$ to the left endpoint of every edge from this selector's totals at $v$. The remaining loss is exactly

```math
       \sum_{a,j}\big(t_{aj}x_a(1-x_j)+(X_{aj}-t_{aj})(1-x_a)x_j\big). \qquad (22)
```

Mask these columns to the indicated case. This costs $2n^2$ products. Use (13) in the other outstanding cases of zero or multiple selectors at cost $3n^2+2$. At collisions choose one presentation per sum throughout. This gives width at most $r+5n^2+2$ on **all** $K_n$, in particular on $K'$. The two legal inequalities or their two copies give the displayed constants. Only the selector that was reset needs (22). No hidden payments at the other selectors are being charged to a column.

## Multiple optima are feasible

An unconditional control uses (22) separately at all selectors and (13) elsewhere. For a nontrivial added segment choose a vector $u$ evaluated at the difference of two active matrix entries and take $Q=[0,u]$. At a translation $\alpha u$ append the two factors

```math
                 (v\cdot u)_+(1-\alpha)+(-v\cdot u)_+\alpha .
```

For $s\ge2$ this gives genuine variation of winners, ties and losses. Its width is at most $2n^3+3n^2+4$, the addition has two inequalities, and the same two legal bounds suffice. All completions on the free segments minimize. There can be no continuous selection among their good points on the diagonal by [the tied test](ties.md). Thus a cheap addition alone and arbitrarily high coverage of every fiber are compatible with the discontinuity. This example pays cubic positive width.

For $s=\lfloor c n\rfloor$, $0\lt c\lt1$ fixed, the smaller sizes run through every sufficiently large integer. Penalty changes cost only (13). Consequently existence of an unrestricted transfer of fixed power subcubic cost across sizes is equivalent to existence of such a full-box table already, separately for the two budgets. The same sandwich applies at the counting scale. The original near-full control is cheaper than $N^3/\log^a(2N)$ for each fixed $a$ with suitable $\epsilon,\rho$, but [its gate support cannot implement this transfer](height.md). This leaves the unrestricted full-box cost open. In particular a ceiling below the near-cubic benchmark would still be compatible with a lower bound above $D\log D$, where $D=N(N+1)/2$. These comparisons concern only the tested prices and their exact outer lifts.
