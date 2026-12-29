# Restrictions on the two remaining signals

This continues [the phase reduction](phase.md) with the same graph, costs and source convention. All statements below are necessary conditions for a long path. Take $`N=100(M+1)`$ and suppose $`L\ge N^{16}`$. The large exponent only separates the lengths used in successive interval arguments.

## Two signals and their delays

On the invariant face the unary rows of $G$ copy without complementation because $`G(0)=0`$. A cycle of these copy dependencies would keep every member zero throughout the path. Indeed, $`G(v_{t+1})=v_t`$ transports the zeros at time zero around the cycle. This contradicts variation. Every coordinate therefore reaches one of the two binary rows of $G$ by following copy dependencies. The two root sequences will be called $A,B$. A coordinate at depth $i$ under root $X$ satisfies

```math
 v_t(j)=X_{t+i},\qquad t+i\le L .
```

The depth is the number of copy steps from coordinate $j$ to the root. Extend the path by zero words at all negative times for use with $G$ only. The copy identities and both root equations hold there too. There is a coordinate of each depth from zero through the largest in each group. Let $a,b$ be one more than those respective largest depths. Thus $`a+b\le M`$, and $`A_t=0`$ for $t\lt a$, $`B_t=0`$ for $t\lt b$. At least one of $`A_a,B_b`$ equals one because $`F(0)\ne0`$. In a row for $`X_t`$ of $G$, an input from group $Y$ at depth $i$ contributes $`Y_{t+1+i}`$. We call $1+i$ its lead.

## Short periodic or redundant signals cannot occur

Here are details of the interval tests used below. On a subinterval of at least $`N^8`$ consecutive times, neither signal can have period at most $N$, nor can the signals be copies or complements of one another with a shift of absolute value at most $N$. Use comparisons only where both times exist. Removing a margin $2N$ at each end is harmless.

* Suppose one signal is periodic. Run time backward. The other root is updated from two delayed signals, both with delays at most $M$. If the other row is affine, prescribe the periodic root by a clock and apply the linear tests of [phase.md](phase.md) to all active bits. If the other row is nonaffine and uses only itself, the two-feedback argument there gives period at most $2M$ after $R$ steps. With only external inputs it repeats with the external period after $M$ steps. With one input of each kind the block argument applies with $`Q\le N`$ and gives period at most $2MN$ after $M+MN$ steps. These claims apply on a finite segment by starting the calculation after the first $M$ positions, so every delay is present. The product of the two periods is at most $`2MN^2`$. All active coordinates then repeat with that product after another $M$ positions, contradicting simplicity.
* Suppose instead that one signal is the other, possibly complemented, with a shift. Swap names so $`Y_t`$ is $`X_{t+d}`$ up to a fixed complement, $`0\le d\le N`$. Substitute into the backward update of $X$. This gives two positive leads at most $`M+N`$. For a nonaffine table the same two-feedback argument, with $M+N$ in place of $M$, gives a short common period and a repeated word. For an affine table keep $`2N+1`$ successive values of $X$ as the vector, beginning at the word time. It advances backward by an affine shift and the scalar recurrence. All word coordinates are affine functions of this vector by the depth identities. The linear tests now have $P=1$. Both arguments fit inside the interval after removing a margin of $`4N`$ at each end.

In particular, there is no shifted inequality of a signal against itself through the central interval $`[4N,L-4N]`$ at any positive lag at most $N$, in either direction. It would permit at most one strict change per residue of the lag, leaving a subinterval of length at least $`N^8`$ on which that lag is a period. The same conclusion holds with fixed margins up to $10N$.

## How the reverse and forward rows must fit

For each active coordinate below its group's largest depth, $F$ has to write the signal at the next depth. At the largest depth, say in group $A$, the required new value is $`A_{t+a}`$. A unary active input would give either a signed shift between groups or equality or complementary equality with an earlier depth in its own group. The latter gives a period after doubling the lag. These alternatives were just excluded. Thus the largest depth in each group has exactly one coordinate and the two largest depths use up the two binary rows of $F$. Every other active row of $F$ is a copy from precisely the next depth in the same group by the identical comparison. The copy has positive sign because the target signal varies on the central interval.

This also prices repeated copies. In either group of length $k$ let $`n_i`$ be the multiplicity at depth $i$, with $`n_{-1}=n_k=0`$. We have $`n_0=n_{k-1}=1`$. Let $`h_i`$ count names from that depth in all four binary rows and let $`e_i`$ count coordinates there used three times. Saturation gives the exact constraints

```math
 n_{i-1}+n_{i+1}+h_i=2n_i+e_i,\qquad
 0\le e_i\le n_i,\qquad \sum_{\text{both groups},i} e_i=4.
```

A choice of two delays by itself need not meet these conditions. Write $`U_t=A_{t+a-1}`$, $`V_t=B_{t+b-1}`$ for the two forward outputs at word time $t$. Their histories through zero are zero. For $`1\le t\le L-M`$, the forward equations are two binary updates on $U,V$ with positive delays given by the group length minus the input depth. Their truth tables must produce a nonzero pair on zero inputs, and $G$ on that first word must recover zero. There is no assumption that these forward equations extend to negative times.

## Both backward rows nonaffine

Such a row is an AND or OR of literals. Its value on zero is zero. It is either an OR of positive inputs, or an AND with at least one positive input. A positive self input supplies a forbidden shifted inequality. If both rows are ANDs, a positive input from each other gives the same obstruction on composition. Two ORs give it with inequalities reversed. We are left, up to exchange, with

```math
 A_t=B_{t+p}\lor B_{t+q}, \qquad 1\le p\lt q\le b .
```

Equal leads would give a forbidden shifted equality. The other row has positive input $`A_{t+r}`$, $`1\le r\le a`$. Its second literal can be $`A_{t+s}`$, $`\neg A_{t+s}`$ or $`\neg B_{t+s}`$. The last alternative is impossible by the next argument. In the first two, the leads must differ. For the positive pair sort them so $r\lt s$. For the negative pair $r\lt s$ is necessary too. Otherwise the first one of $A$ at time $u$ gives a one of $B$ at $u-r$, which gives an earlier one of $A$. Here the first ones are near the source. The OR shows that the first one of $B$ is exactly $u+q$, and the nonzero first word puts one of the two first times at its respective group length.

### Why the negative self input fails

Substituting the OR gives, through at least time $L-2M$, including all negative times,

```math
 B_t=(B_{t+r+p}\lor B_{t+r+q})\land\neg B_{t+s},\qquad 1\le s\le b.
```

Call a one first if it is the earliest one in its residue modulo $s$. Begin at the first one of $B$, which is by time $2M$. Every first one at $t$ requires a later one at $t+d$ for a choice $`d\in\{r+p,r+q\}`$. That later one is also first. Indeed a one at $`t+d-ks`$ with $k=1$ would be forbidden by the negative input there. For $`k\ge2`$, apply the equation at $t-ks$. Both $`B_{t-ks}`$ and $`B_{t-(k-1)s}`$ vanish by firstness, while the OR sees the proposed one. This is impossible. Taking $s$ such steps would require $s+1$ distinct residues. All times fit since $`d\le2M`$.

[Residues.lean](Residues.lean) proves this finite argument after padding by $2M$ zeros on the left. The use of the source to obtain that padding is essential.
