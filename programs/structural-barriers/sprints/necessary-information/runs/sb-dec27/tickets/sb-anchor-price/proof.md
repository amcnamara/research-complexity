# One bit per deletion after synchronizing the predictions

**Candidate for the [chain obligation](../../../../../../OBLIGATIONS.md).** Let a partial Boolean function on finite alphabets have nonempty domain exactly $`P(x,z)\land Q(y,z)`$. Let $w$ be the least fractional weight of complete rectangles inside $P$ covering each pair of $P$ to weight at least one. Suppose $`D_1(\alpha(x),y,z)`$ uses at most two bits at pointwise error at most $1/3$ and $`D_2(\beta(x,y),z)`$ uses one bit exactly. Then $`D(B(A(x),y),z)`$ can achieve pointwise error at most $1/3$ with both message lengths

```math
O\left(\sqrt{w\log_2(w+2)}\right).
```

All maps use only their displayed arguments and public coins independent of each fixed input. Costs are fixed binary maxima including control and padding. Local work and descriptions are free. The [earlier family](https://github.com/amcnamara/research-complexity/blob/e6c00dea45b7aeeb1b3a686f4c10ca4665133210/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-exact-scale/proof.md) gives a candidate matching lower bound even for one noisy first bit. The deductions have separate review obligations.

The [previous conversion](https://github.com/amcnamara/research-complexity/blob/fb7506716470346b3eabb04be95372e234b14757/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-root-noise/proof.md) pays one tile name for each large deletion at the supplier and each exception at the observer. I replace the first list. A constant number of tile names makes the two parties agree on a table of predictions for **all** possible observers. Then each large deletion costs one bit. Everything needed for the agreement travels forward.

## Synchronizing a table by naming rows

Here is the deterministic statement used in the conversion. There are $n$ tiles and a finite set of possible observers $y'$. For each $y'$ there is a public active set $`I(y')\subseteq[n]`$. For each active pair there is a public unit vector $`a_i(y')`$ in a real Hilbert space. Fix public orders. The supplier knows a set $`S\subseteq[n]`$ of true tiles and a vector $H$ of norm at most one. The actual observer knows a vector $g$. Assume

```math
\begin{aligned}
\|H-g\|&\le 1/200,\\[0pt]
|\langle H,a_i(y')\rangle|&\ge 13/80
    &&(y'\text{ arbitrary},\ i\in S\cap I(y')).
\end{aligned}
\qquad (1)
```

Write $`L_i(y')=\mathop{\mathrm{sgn}}\nolimits\langle H,a_i(y')\rangle`$, with sign positive at zero. The observer can recover the entire row $`L_i(\cdot)`$ on its active entries when given a **true** tile $i$. Indeed the observer substitutes its one vector $g$ for $H$ in every entry, changing the scores by at most $1/200$. The observer never needs the forecasts at the other inputs $y'$.

Starting with $`v=0`$, the supplier forms a table with entries $`\mathop{\mathrm{sgn}}\nolimits\langle v,a_i(y')\rangle`$. While this table makes any error on a true row, name the first such tile $i$. Within that tile take the first active $y'$ where the prediction differs from $`L_i(y')`$ and perform the perceptron update

```math
v\ \gets\ v+L_i(y')a_i(y').
\qquad (2)
```

Only the tile name is sent. The observer finds the **same** first error in that row and makes the same update from the same vector, by induction. The supplier simulates the entire sequence locally. A row can be sent more than once. Inactive entries impose no constraints.

For each update the added unit vector has scalar product at most zero with the old $v$ and at least $13/80$ with $H$. After $k$ updates,

```math
k(13/80)\le \langle H,v\rangle\le\|v\|\le\sqrt k.
```

Thus $`k\le\lfloor(80/13)^2\rfloor=37`$. This is the classical [Block–Novikoff bound, Theorem 1 in Freund and Schapire](https://cseweb.ucsd.edu/~yfreund/papers/LargeMarginsUsingPerceptron.pdf#page=4). Pad to 37 names using zero as blank. On malformed records or a requested row with no error the observer may use a fixed fallback. Both parties now have exactly the same table $`M_i(y')`$, including on false tiles. Only on true tiles do we assert that $`M_i(y')=L_i(y')`$.

## One bit for a large deletion

Suppose in addition that for every $y'$ the true active labels at $H$ are unanimous when present. Denote the set of remaining tiles by $J$, initially all tiles. Fix $`1\le t\le n`$. Both parties can form

```math
J_s(y')=\{i\in J\cap I(y'):M_i(y')=s\},\qquad s\in\{-1,1\}.
```

While some $y'$ has **both** sets larger than $t$, take the first such $y'$ in public order. At least one set misses $S$ by unanimity. The supplier sends one bit specifying a missing side, resolving a tie in a fixed way. Delete that side from $J$. The observer follows the same sequence by reading these bits. Each step removes at least $`t+1`$ tiles and preserves **every** true tile. Pad to $`\lfloor n/(t+1)\rfloor`$ bits. Termination can be tested from the common table and remaining set.

It follows that $`S\subseteq J`$ and at **every** possible observer the smaller sign class on $`J\cap I(y')`$ has size at most $t$. Including (2), the entire forward description for these two steps uses at most

```math
37\lceil\log_2(n+1)\rceil+\lfloor n/(t+1)\rfloor
\qquad (3)
```

bits. The smaller class bound suffices for a default and exceptions. No bound on the maximum degree of a conflict graph is needed.

## Applying the two steps to noisy first messages

Use the precise pin `fb7506716470346b3eabb04be95372e234b14757` of the [previous proof](https://github.com/amcnamara/research-complexity/blob/fb7506716470346b3eabb04be95372e234b14757/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-root-noise/proof.md) through the section on when to use a predicted sign, including its [return lemma](https://github.com/amcnamara/research-complexity/blob/fb7506716470346b3eabb04be95372e234b14757/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-root-noise/returns.md). The [independent review](https://github.com/amcnamara/research-complexity/blob/99a3019986777648dd7dbd24650c64672ded413c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-root/review.md) covers that pin. Here are the hypotheses and outputs used.

Fix any list of $n$ complete rectangles $`L_i^{\rm tile}\times R_i\subseteq P`$, allowing repetitions. Restrict the task temporarily to legal triples with $`(x,z)`$ covered by this list. Fix the second tape to be exact everywhere, possible by finiteness. Complete the decoders by defaults and pad their inputs. At questions outside

```math
E=\{z:D_2(0,z)\ne D_2(1,z)\}
```

the reader already has the answer. On $E$ invert the second decoder and use signs for its two inputs. The target sign $`b(x,y)`$ is common to all legal questions in $E$ for this pair. Define

```math
S(x)=\{i:x\in L_i^{\rm tile}\},\qquad
I(y')=\{i:R_i\cap E\cap Q_{y'}\ne\varnothing\},
\qquad Q_{y'}=\{z:Q(y',z)\}.
```

At a fixed question in each nonempty intersection, let $`d_i(y')`$ be the four inverted first-decoder predictions as functions of the first tape. The scalar product sums over labels and averages over tapes, so $`a_i(y')=d_i(y')/2`$ has norm one. The first tape can be grouped by its induced finite maps. On any true active tile that question is legal by completeness and the product domain.

Fix any law on the covered legal triples with $`z\in E`$. The empty case requires nothing. Using the $`(X,Y)`$ marginal, the cited proof supplies the following.

* A fixed auxiliary schedule has forward cost $`O(\log_2(n+1))`$ including a designated stopping block and reverse length $R$ bounded by an absolute constant. For the stopped transcript $C$ **before** that block, use the old forecasts $`H=h_K(X,C)`$ and $`g=g(Y,C)`$ of the pin. The former is an iterated conditional mean of unit vectors and has norm at most one. The supplier can test membership in a retained set of starts of mass greater than $`1-10^{-9}`$.
* On every retained start, for **each** $y'$ and any two true active tiles at $y'$, the two scores at $H$ against $`d_i(y')`$ have the same sign and magnitude at least $13/40$ each. This is (2) of the pin at depth $K$, including repeated tiles. It gives the second line of (1) and the unanimity required for deletion. There is no requirement that $y'$ occur with the given start in the law.
* The distance in (1) holds except on mass at most $`2\cdot10^{-6}`$, by the squared distance bound in [the next section of the pin](https://github.com/amcnamara/research-complexity/blob/fb7506716470346b3eabb04be95372e234b14757/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-root-noise/proof.md#sending-a-short-answer-for-every-question). The original designated block gives a decision to proceed of probability at least $1/36$ before any further restrictions. Except on mass at most $`10^{-5}`$ of inaccurate estimates, proceeding on a retained start gives $`L_i(Y)=b(X,Y)`$ for every true active tile at the actual observer. The comparisons at earlier depths are needed for this last assertion. Unanimity alone would allow a reversal.

Append the retained flag and (3) after the designated block, using defaults outside retention. This leaves all forecasts, estimates and the original decision to proceed unchanged. On the good events the observer reconstructs $M,J$ and uses the current column $`M_i(Y)`$ for $`i\in J\cap I(Y)`$. In particular the observer uses $g$ to reconstruct the **named rows**. Replacing $M$ on arbitrary false tiles by the observer's own predictions could invalidate both the deletion transcript and the smaller class bound.

## Overlapping questions and the final report

Use the overlap test of the pin. For each pair of distinct remaining active tiles with $`R_i\cap R_j\cap E\cap Q_Y`$ nonempty, compare their predictions to the inverted answer estimated at one fixed question there. A shared block of $`O(\log_2(n+1))`$ first bits suffices. Send independent repetitions of the original two-bit label, using fresh public tapes. Majority at each fixed question has error exponentially small in the repetition count whenever legal. A union bound over at most $`n^2`$ pairs gives simultaneous accuracy on the legal comparisons except with probability $`10^{-5}`$. The same labels serve every comparison.

Simultaneously discard each tile that disagrees with an incident comparison. On success every true active tile survives because all its incident comparisons are legal with target $`b(X,Y)`$. Every survivor covering the actual question agrees with a true covering tile, since their comparison exists if distinct. The smaller class still has size at most $t$. Send a majority sign as default, breaking ties publicly, and list all tiles of the other sign, padded to $t$ names. A unanimous list of survivors needs no exceptions. The reader reverses the default exactly when some listed right side contains $z$, then undoes the inversion. A true covering tile exists. This proves correctness even with many overlaps.

Use a fair guess on abstention, a failure flag or no survivors. Keep fixed bounds on every input by defaulting on any invalid reconstruction or excessive list size. For the chosen law success is at least $`1/2+1/72-10^{-4}\gt1/2+1/100`$ by subtracting the failure probabilities without conditioning on proceeding.

## Compiling the chain and optimizing the lengths

For every reverse string the supplier simulates the forward transcript on that branch and appends its stopping block, flag and padded description (3). Infeasible branches use defaults. This computation requires only $x$, the hypothesized replies and public data. The observer uses $y$ to follow its branch and reads the corresponding description. The independent overlap labels go in once. No reply is sent and the reader receives only the final report. Since $R$ is absolute, for the fixed list of tiles the costs satisfy

```math
\begin{aligned}
p&=O\left(2^R\left(\log_2(n+1)+n/t\right)\right),\\[0pt]
q&\le 1+t\lceil\log_2(n+1)\rceil
\end{aligned}
\qquad (4)
```

before amplification. A fair guess can be sent as a default with all blanks. Take $`t=\lceil\sqrt{n/\log_2(n+1)}\rceil`$, which lies in $`[1,n]`$. Since $`1\le\log_2(n+1)\le n`$, both bounds in (4) are $`O(\sqrt{n\log_2(n+1)})`$.

Fix the remaining randomness by averaging for each law. Finite minimax gives a distribution of deterministic chains with the same advantage at every required input. Approximate the probabilities by dyadics retaining advantage $1/200$. Use a constant odd number of independent repetitions, concatenating at each boundary and taking a reader majority to reach error at most $1/8$. The lengths keep their orders.

Finally use $`n=\lceil8w\rceil`$. Sample the tiles independently with public probabilities at least half their normalized optimal weights. These probabilities can be dyadic by rounding up from half with sufficiently high precision on the finite support and assigning the remaining mass. For any fixed legal pair the miss probability is at most $`(1-1/(2w))^n\le e^{-4}`$. Run the construction for that list with fresh coins. Total pointwise error is at most $`e^{-4}+1/8\lt1/3`$. Nonemptiness gives $`w\ge1`$, proving the stated scale. All constants are absolute, with no efficiency assertion.
