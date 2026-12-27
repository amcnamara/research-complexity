# Releasing the first half preserves the exact paired choices

**PREFIX · candidate at [update](../../../../../../OBLIGATIONS.md).** Use the same suffixes, bit for bit, as [SOURCE](../tape2-source/late.md). Put an unmasked copy of a core in the first half of the table. Use the paired-choice construction in the second half. A two-input restriction pays for the extra guard, including its negation. At the original first cut, a typical matching YES with $`O(RSL)`$ steps left has already required

```math
\Omega(N\sqrt{SL})
```

work moves. The gain over [the prior repetition bound](../tape2-prefix-density/density.md) at the largest $k$ is a factor of order $`S^{1/8}`$. No answer, reset, support signal or length information is supplied. The proof charges one run.

## Parameters and exact core

All logs are binary. Fix rational $`0\lt\mu\lt1/8`$ and fixed $`0\lt\epsilon\lt1/2`$. For all sufficiently large $n$ use

```math
\begin{aligned}
N&=2^n,\quad S=\lfloor N^\mu\rfloor,\quad L=\lfloor\log S\rfloor,\quad B=SL,
\quad k=\lfloor L/16\rfloor,\quad R=2^{4k+5},\\[0pt]
m&=\lfloor(1-\epsilon)B\rfloor,\quad a=\lceil\log m\rceil,\quad P_0=2^a,\quad
b=m+(R/2)P_0,\quad D=N/R,\\[0pt]
d&=n-a-4k-6,\quad c=S-2k-3,\quad
q=2^{\lfloor(\log(\epsilon B/8))/2\rfloor},\quad d_0=\lceil4/\mu\rceil .
\end{aligned}
```

In increasing address order use fields

```math
(z,Z,y,X,D_1,D_2,r_1,r_2,p)
\quad\text{of widths}\quad (1,d,1,4k,1,1,1,1,a).
```

Here $z$ takes the high bit of the former $Z$ field. The new $Z$ has one fewer bit. Thus $`2^{d+a}=D/2`$. The two low $D$ bits are unrelated to the number $D$. Count unit gates for binary AND and OR and unary NOT, with free inputs, fan-out and output designation. Constants may cost zero or one. Write $C$ for minimum cost. On nonconstant functions propagation removes all constants, and ignored inputs can be fixed without extra gates. Both conventions therefore give the same minima here.

Fix the following source before the machine. Use the core prescription of [late.md](../tape2-source/late.md#a-cheap-starting-circuit-and-exact-saturation) at `c84c83f65b2f928ee26f1b5ff192483c34b193fa`, with the **new** $d$ and **new** $c$. The core $`G(Z,y,r_1,r_2,p)`$ ignores $`z,X,D_1,D_2`$. For each experiment bit $`\beta`$, draw a seed $U$ of $`q^2`$ independent fair bits and independently a uniform string $u$ of $m$ bits. Fix the experiment or take the fair mixture.

* At $`y=0`$ for $Z$ beginning with zero, the low $`\log q`$ bits $x$ of $p$ give the first coordinate of $`U_{x,P_w(x)}`$. The remaining bits $w$ of $`(Z,p)`$ give the coefficients of $`P_w`$ over the field of size $q$. Use low coefficients first, high zero padding and the polynomial basis of the first monic irreducible in binary order. Distinct names $w$ give distinct formal polynomials of degree at most $`d_0`$ eventually since $`\log q=(\mu/2+o(1))n`$.
* At $`y=0`$ start the leading-10 region at $`r_1`$. Use the leading-110 region for the marker one. At the last $Z$ use $u$ padded to length $`P_0`$ with leading zeros. All other entries here are zero.
* At $`y=1`$ only the last $Z$ can be nonzero. There use $`E_\beta(p)`$, equal to one except at the last $p$, where it is $`\beta`$.

For precision choose a core of cost **exactly** $c$ as follows. The two packed lookup tables of lengths $m$ and $`q^2`$ cost $`(m+q^2)/L+o(S)`$ by the parent grouping calculation, using groups of size $`L-4\lceil\log L\rceil`$. Routing, field arithmetic and all tests cost $`O_\mu(n^2)`$. Thus the start costs at most $`(1-7\epsilon/8+o(1))S\lt c`$. Enumerate subsets of the $`2^{d-2+a}=D/8`$ points of the adjustment region in lexicographic indicator order, zero first. Restart from the initial core for each subset. Add the points in increasing order, testing literals from high to low. In the term $`r_1\lor F`$ with $F$ initially zero, substitute $`r_1\gets r_1\lor r_2`$, conjoin the successive point literals into $`r_2`$ by substitution and finally set $`r_2=1`$. For a negative literal use three substitutions, negation, OR with the corresponding variable and negation again. The rest of the core ignores both scratch inputs. Each step feeds at most one new gate to all uses of a primary input, so cost can rise by at most one, including at unfinished points.

Evaluating endpoints at $`r_1=0`$ distinguishes $`2^{D/8}`$ choices. By padded circuit lists the log size of the entire YES catalogue is bounded by

```math
Z_0=\log\big((n+S+2)(3(n+S+2)^2)^S\big)=(2+o(1))B .
```

Since $`D/8\gg B`$, some path exceeds $c$. Use the immediate predecessor at the first crossing on the first such path. The marker and a zero always survive. This specification needs no efficient sampler. The label and motion proofs hold for any prior choice of such exact cores. Only the separate upper comparison uses the concrete point order.

## The unchanged columns

Group $X$ consecutively into $k$ pairs of bundles, each bundle consisting of two bits. Write $`X_T`$ for the AND of the bits in a set $T$ of bundles, with empty conjunction one. Independently choose $A$ by fair independent selections of one bundle per pair. The prefix is the restriction to the first $`N-b`$ positions of

```math
G\land(\neg z\lor X_A).
\qquad (1)
```

At $`z=0`$ this is **all of** $G$, including its copy of the final $`y=1`$ block. At $`z=1`$ the marker still tests $A$. Cut after advancing past this prefix, before the next inspection. The common suffix is still

```math
s_\beta(v,T)=v\ \Vert\ \mathrm{table}(E_\beta(p)\land X_T)
```

with $m$ arbitrary bits $v$, and $T$ any set of the $`2k`$ bundles, including inconsistent requests. The last table uses $`X,D_1,D_2,r_1,r_2,p`$ in this order. The payload lies at $`z=1`$, final $Z$, $`y=0`$, all $`X,D_1,D_2,r_1,r_2`$ bits one and the last $m$ addresses of $p$. In particular the guard is **off** at both label witnesses and throughout the suffix.

**Claim.** For every seed and either fixed experiment, the completed word has cost at most $S$ exactly for $`v=u`$ and $`T\subseteq A`$. At $`v=u,T=A`$ its cost is $`S-1`$. On every displayed YES, flipping the literal last symbol gives NO.

For the upper bound use

```math
G\land\left(\neg z\lor
    \left(X_T\land (y\lor X_{A\setminus T})\right)\right).
\qquad (2)
```

At $`z=0`$ the result is $G$ even when $`y=1`$, so no query leaks into the prefix. At $`z=1`$ the only live $`y=1`$ entries belong to the final block. At $`y=0`$ the combined mask is $`X_A`$. For a proper subset, forming the expression inside the outer OR costs $`2k`$ gates, including the OR with $y$. This count also works for empty $T$ by omitting the vacuous AND. Add the NOT on $z$, the outer OR and the final AND, for $`c+2k+3=S`$. For $`T=A`$ the expression inside the OR is $`X_A`$ and saves one gate.

## Three gates from two bits

Let a Boolean function of two fresh inputs $`z,x`$ and any other variables $w$ have cofactors

```math
F_{00}=F_{01}=F_{11}=G,\qquad F_{10}\ne G,\qquad G\text{ nonconstant}.
```

Then $`C(F)\ge C(G)+3`$. In a circuit trimmed to the output, both inputs are essential. There are at least two **distinct gates** reading at least one of them directly. Otherwise the sole gate would have to read both and the result would be symmetric under exchanging them, contrary to the mixed cofactors.

Take the last such reader in a topological order. Set both inputs to zero if it is AND, both to one if it is OR, and either equal pair for NOT. This assignment makes the reader constant and restores $G$. Every direct reader disappears by propagation. The last one cannot be the output since $G$ is nonconstant. It has a successor, necessarily outside the set of direct readers, which also disappears. This proves the bound with arbitrary sharing. The estimate is tight for $`F=G\land(\neg z\lor x)`$. The [last-reader method for a majority selector](https://github.com/amcnamara/research-complexity/blob/b584209014d568609fba1c7cef7a510075d78310/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-swap/majority.md#exact-price-of-the-majority-selector) also forces a successor to disappear. Here the two equal assignments recover the same hard function, and the asymmetry of the other two forces separate readers.

## Label lower bounds

**Correct payload.** Let $`t=2|A\cup T|`$. With $`v=u`$, set all but one of these $t$ variables successively to one. At $`z=1`$ each variable of $A$ is witnessed at the nonfinal marker with $`y=0`$. Each of $T$ is witnessed at the last $Z$ with $`y=1`$ and a nonfinal $p$. Take all other $X$ variables one in each witness. The cofactor $`z=0`$ remains the nonconstant $G$, so each step eliminates at least one gate. Any unused $X$ may be fixed at one without charge.

For the last variable $x$ the $`(z,x)`$ cofactors are exactly as in the three-gate argument. At $`z=0`$ neither mask is tested, and at $`z=x=1`$ all the masks pass. At $`(1,0)`$ at least one witness fails. Thus the minimum cost satisfies

```math
C\ \ge\ c+(t-1)+3=c+2|A\cup T|+2 .
\qquad (3)
```

For $`T=A`$ this matches the upper bound $`S-1`$. For any forbidden bundle it is at least $`c+2k+4=S+1`$, including a request for both items from one pair.

**Wrong payload.** The $t$ variables remain essential by the same witnesses. Set them all to one, then set each of the other $X$ bits to one. Each remaining bit is essential at its turn. Fix an erroneous payload position, with all other $X$ bits one and both $D$ and both $r$ bits one. Toggling that remaining bit from one to zero goes from the altered position to an intact copy in the prefix, still passing the mask. This includes every bit outside the union, even when the new value $v$ has fewer ones. At this stage the function is $G$ except for a nonempty defect confined to $`D_1=D_2=1`$. Set $`D_1=1`$ and then $`D_2=0`$, each time eliminating an essential variable. The result is $G$. The unmasked first half keeps the output nonconstant throughout. Therefore

```math
C\ \ge\ c+4k+2=S+2k-1\ge S+1 .
\qquad (4)
```

**Literal final flip.** The same reasoning applies to a change at the very last address of any displayed YES. The witnesses avoid it. Outside the union, toggling a remaining bit from one to zero goes to an unaltered query copy with all requested variables still one. The two $D$ restrictions restore $G$ again. This proves (4) for the flip. More generally the argument works for any nonempty defect confined to the all-ones $X,D_1,D_2$ corner of the two terminal blocks that leaves both sets of witnesses available. In particular the payload and literal last position may be corrupted together.

The marker determines $A$, and an earlier copy gives $u$. At a fixed seed and experiment the $`2^{m+k}`$ rows therefore remain distinct. The columns with one request per pair form an identity test when indexed by $`(v,T)`$. Each row accepts exactly $`2^k`$ of all displayed columns. Once $u$ has been supplied, the two singleton questions in each pair have opposite answers with either orientation equally likely, independently across the pairs. On matched words the literal last bit is $`\beta`$ even for empty $T$. The fair experiment mixture makes this bit balanced, with the opposite bit rejected for the very same penultimate prefix. The first-cut matrix is asserted within each experiment.

## Earlier work moves

Fix one exact full-domain decider after fixing the source. It has finite control and alphabet, a blank two-way work tape, one work head moving by at most one and editing only the scanned site, a separate forward input that can pause, and a permanent marker. All steps including pauses through a single verdict count. There is no clock, advice, position signal, external feedback or reset. Normalize an early decision by draining with stationary work head. On a matching displayed YES the last-bit alternative forbids an actual early verdict. The motion inequality also holds for any locally nondeterministic machine sound on **all** words, on each of its accepting paths. Completeness is needed to guarantee that such a path exists.

For all sufficiently large $n$, except on original seed mass $`2^{-\Omega_{\mathcal M,\mu,\epsilon}(B)}`$, the following holds simultaneously for both experiments, all $`u,A`$, **every** accepting path on any extension of the prefix (1) to length $N$, and every cut after $`i\in[N-b,N]`$ advances. Denote by $P$ work moves through this advance, which lands before the next inspection. Let $I$ be the edges between the extreme work positions through the cut including the start and landing sites, and $`H_e`$ the later crossings of edge $e$ through halt. Write $`X_s=\sum_{e\in I}\min\{s,H_e\}`$. There is a constant $`\eta\gt0`$, depending only on the machine, $`\mu,\epsilon`$, such that

```math
\frac{P}{q}+\frac{R X_B}{B}\ \ge\ \eta N .
\qquad (5)
```

In particular $`O(RB)`$ remaining steps give $`X_B=O(RB)`$ and $`R X_B/B=O(R^2)=o(N)`$. Thus the **earlier** bill is $`\Omega(Nq)=\Omega(N\sqrt{SL})`$. This implication even holds for $`o(NB/R)`$ steps left. Since $`Rq=o(B)`$, (5) implies the same order of total motion on an accepting path without a remaining-time cap.

### Count names once, then charge each physical walk

Use only $`z=0`$, $Z$ beginning with zero and $`y=0`$. Each chunk is $q$ consecutive entries as the low bits $x$ vary. A name $w$ fixes $Z$ and the high part of $p$. All $X$ and all four other bits are free. Hence there are

```math
M=\frac{D}{4q}\ \text{names},\qquad
J_*=16\cdot2^{4k}=R/2\ \text{copies per name},\qquad
MJ_*q=N/8 .
```

In the earlier [density calculation](../tape2-prefix-density/density.md) at `79972a714f7be3dd35087fe12e14b4300e4bdde8`, the corresponding counts were $`D/(2q)`$ and $`J=16\cdot2^{2k}`$. We give up half the names, gain a factor $`2^{2k}`$ in multiplicity and leave the additional masked copies in the second half uncounted. The growth condition needed now is $`nJ_*/q=O_{\mu,\epsilon}(\sqrt n\,S^{-1/4})=o(1)`$.

Here are the details applying [the representative estimate (3)](../tape2-prefix-density/density.md#one-representative-per-name-allowing-partial-copies). Use all $q$ advances of a selected occurrence. Put $`K=\lfloor q/(4d_0)\rfloor`$, $`h=\lfloor Kq/2\rfloor`$, $`W=\lfloor h/(64g)\rfloor`$ for a fixed $`g\ge1`$ bits per work symbol. Then $`h,W=\Theta(B)`$. Measure a copy's diameter at the departure sites of its advancing steps, and let $`\rho(w)`$ be the least such diameter over all its copies. The estimate gives

```math
q\sum_w (1-\rho(w)/W)_+
\ \le\ O_{\mathcal M,\mu,\epsilon}\left(B(1+b)+\frac{nP+X_B}{B}\right).
\qquad (6)
```

For clarity, the change to the number and positions of copies does not affect that proof.

1. On each translated grid of width $W$ choose at most **one** physical copy per name, whenever all its advancing sites lie in a tile. The choice may depend on the whole path. The indices of physical copies still fit $`O(n)`$ bits. The address gives $w$ without knowing the row or the query. For any $K$ chosen names at most $`d_0`$ coordinates agree per pair, by the polynomial root bound. The group projects to at least $`K(q-Kd_0)\ge h`$ independent seed coordinates. No such claim is made for two copies of a single name.
2. The [record and product proof](../tape2-prefix-density/density.md#one-representative-per-name-allowing-partial-copies) partitions selected copies in tile and input order, using marks between groups of $K$. It assigns whole intervening tile visits, so the new unmasked material, repetitions, zeros, preparation, pauses and any recoding are included. For a fixed grid let $C_0$ count all earlier grid crossings and $V$ the later crossings on grid edges of $I$ clipped per edge at $W$. Among $H$ full groups at most $`4+b+2V/W`$ lose a final tile portion to an extreme, cut or halt site, a later advance or a heavy boundary. Remaining final portions have only nonadvancing later visits with constant-size ports. Earlier portions use matching endpoint snapshots. For $`P\le N^2`$, records use at most $`2gWH+O_{\mathcal M}(n(C_0+H+1+KH)+V)`$ bits in total. For larger $P$ the desired inequalities hold directly.
3. On a fixed accepting path the product of projection counts for these records is at most $`2^{Z_0}`$ by disjoint substitution and soundness on the resulting arbitrary words. A record of length at most $`h/4`$ with fewer than $`2^{h/2}`$ projected values occurs on seed mass at most $`2^{-h/2}`$. Its selected coordinates are fixed by the record. Take a union over those bit strings, **without** first conditioning on a fast path or choosing a particular payload. The exceptional mass is at most $`2^{1-h/4}`$. For good seeds the short records occur in at most $`2Z_0/h`$ retained groups on each path. The long records pay from the total bit bound, absorbing marks and copy indices since $`2gW\le h/32`$ and $`n(K+1)=o(h)`$. With $F$ selected names this gives $`qF=O(B+hb+nC_0+V)`$.
4. Average over the $W$ translates on this same path. The means of $C_0$ and $V$ are $`P/W`$ and $`X_W/W`$. For each name a copy attaining its minimum stays together on at least $`(W-\rho(w))_+`$ translates. This proves (6). The sharper estimate $`X_W\le X_B`$ follows from $`W\le B`$.

Let $Y$ be the sum of actual diameters over **all** these copies. Since their input intervals are disjoint, motion between the first and last advancing departure of each is counted at most once. Thus $`J_*\sum_w\rho(w)\le Y\le P`$. Equation (6) gives

```math
\frac D4=qM
\le\frac{qY}{J_*W}+
O_{\mathcal M,\mu,\epsilon}\left(B(1+b)+\frac{nP+X_B}{B}\right).
```

Now $`B(1+b)/D=O(R^2B^2/N)=o(1)`$, $`q^2=\Theta_\epsilon(B)`$ and $`nJ_*/q=o(1)`$. Absorb the first error and multiply by $R$ to obtain (5). In fact when $`P=O(Nq)`$ and $`X_B=o(DB)`$, the fraction of names with even one copy of diameter at most $`W/2`$ is

```math
O_{\mathcal M,\mu,\epsilon}\left(\frac{B(1+b)}D+\frac{nP+X_B}{BD}\right)=o(1).
```

Hence almost every name requires a long walk **inside every one of its first-half field copies** in that regime. This is a statement about moves and span. It gives no comparable count of edits or retained nonblank sites.

For a deterministic machine the entire configuration and earlier moves are identical on all continuations of the prefix. One accepting extension within the stated remaining budget therefore forces the earlier price on every continuation of that row, including rejections. The analogous sharing at the second cut requires the same supplied payload. A sound guessed path need not be shared, even on two YES extensions. The proof adds neither the costs of two cuts nor the costs of competing branches. Its exponent gain is proportional to $`\mu`$, so it does not reach the [class endpoint](../../../../../../STATE.md).
