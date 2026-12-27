# Allowing a costly read on either member

**Strengthening of [the paired exchange](joint.md).** A different choice of budgets gives a single pair law with an **unconditional** $`\Omega(B\sqrt{S})`$ move bill from the common prefix cut on **each** verdict, for every fixed uniform decider. A separate choice of the parameter gives the earlier, larger post-marker bill after a linear read. These are two points of one tradeoff. A choice of parameter fixes one law. The two conclusions need not hold together on the same pair.

Use exactly the source, conventions, stopped visits and scale $Z=SL$ of [joint.md](joint.md#quantifiers). Choose any integer $t=t(n)$ with

```math
t\to\infty,\qquad t\le Q/\sqrt n,\qquad
H=Q\lfloor Q/t\rfloor=\Theta_\mu(Z/t).
```

There is a law fixed before any particular machine with the **unaltered planted YES marginal**, a genuine NO within $33Z$ suffix bits and the following guarantee. Enumerate normalized finite descriptions with padding so that each has at most $`2^i`$ states and work symbols at index $i$. Choose a large integer constant $C$ depending only on the exponent and the encoding. At each length include all exact deciders with $`1\le i\le n`$ and $`j^{13}\le t`$ for $j=Ci$. Every fixed one eventually qualifies. The enumeration with semantic filtering is for existence only.

Except on **one** set of probability $`2^{-\Omega(H)}`$, for every included decider the actual runs satisfy one of

```math
\begin{aligned}
&\min(P^+,P^-)\ge R_i=\lfloor Bt/j^{12}\rfloor,\\[0pt]
&P^+=P^-\lt R_i,\qquad
\min(T^+,T^-)\ge D_i=\lfloor BH/j^{10}\rfloor .
\end{aligned}\qquad (3)
```

Here $`P^\pm`$ measures work moves from advancing off $F$ to marker arrival and $`T^\pm`$ counts those after arrival through halt. The initial configuration is the one actually reached from blank by the machine, common to the two runs. All preparation and all steps through halt count in the total. No signal or supplied length enters the decider.

* For $`t=\lfloor Q/\sqrt n\rfloor`$, use $`L\sim\mu n`$. For each fixed machine $`R_i=\Theta_{i,\mu}(B\sqrt S)`$ and $`D_i=\Theta_{i,\mu}(Bn\sqrt S)`$. Either both reads are expensive or **both** runs make at least the latter number of later moves up to a fixed factor. Hence each pays $`\Omega_{i,\mu}(B\sqrt S)`$ moves from the cut with no read assumption. The exceptional mass is $`2^{-\Omega_\mu(n\sqrt S)}`$.
* For every fixed machine and $`A\gt0`$, any $`P^+\le AB`$ forces the second case eventually off the exception. Choosing $t$ to diverge as slowly as desired gives $`\Omega_{i,\mu}(BZ/t)`$ moves on each run after marker arrival. The first case gives $`\Omega_{i}(Bt)`$ read moves on each. In particular $t$ can be capped at the integer part of any prescribed divergent loss. Taking $t$ bounded would omit fixed machines from the list.

## Why the budgets work

For each index independently, set

```math
W_i=\lfloor Q^2/j^8\rfloor,\qquad V_i=j^3 W_i .
```

Here $`Q^2/(2j^8)\le W_i\le Q^2/j^8`$, $`Q^2/(2t)\le H\le Q^2/t`$, $`H\le V_i`$ and $`V_i/H\le 2t/j^5`$ for large $n$. In particular $`H\ge Q\sqrt n/2`$. Observe through $`R_i`$ read moves or, if fewer, up to $`D_i`$ post-marker moves or true halt. As in [the stopping rule](joint.md#stop-each-reference-run), read stops have priority. Choose shifts with at most $`2R_i/W_i`$ observed read crossings and $`2D_i/W_i`$ later crossings. The per-visit bounds are respectively $O(n)$ and $O(i)$ bits, with an $O(n)$ header per used tile. All observed counts and head offsets relative to the common cut have $O(n)$ bits.

### Many intervals survive together

Apply [the heavy-tile argument](joint.md#a-tile-cannot-account-for-too-many-advances-on-typical-inputs) at each index. A full portion of $`V_i`$ advances with at most $`V_i/(16Q)`$ reading visits has description length bounded by

```math
2iW_i+O(n+nV_i/Q)\le V_i/16 .
```

Indeed $`i/j^3\le C^{-3}`$, while $`n/Q`$ and $`n/V_i`$ vanish uniformly. Distinct full chunks in it still expose at least $`7V_i/8-d(V_i/Q)^2/2\ge 3V_i/4`$ coordinates since $`V_i/Q^2\le j^{-5}`$. The rare-record union for index $i$ therefore costs $`2^{-\Omega(V_i)}`$. On other seeds, a snapshot exchange of all those full portions must preserve acceptance, so together they contain at most $16Z$ advances. Discarding overloaded tiles, the tails there and light tiles with more than $`V_i/Q`$ reading visits loses across indices at most

```math
O\left(\sum_i \big[Z+Q(1+R_i/W_i+B/V_i)\big]\right)=o(B).
```

For this estimate, $`nZ=o(B)`$, $`\sum_i QR_i/W_i\le (2Bt/Q)\sum_i j^{-4}=o(B)`$, and $`\sum_i QB/V_i\le (2B/Q)\sum_{i\le n}(Ci)^5=o(B)`$. The joint exception is $`2^{-\Omega(H)}`$.

Partition the suffix into intervals of $H$ complete-chunk positions. Treat stops, exposed letters and the short remainder as before. Apart from the preceding discards, this loses at most

```math
(n+1)H+\sum_i 2R_i H/W_i\le (n+1)H+4B\sum_i j^{-4}.
```

Split intervals cost little even for the largest allowed $t$ because the read budget has the factor $`j^{-12}`$.

### Duplicating a record has a price

A surviving interval uses for each index either an unread flag or the whole record of one tile. A tile has fewer than $`V_i`$ advances and supplies at most $`V_i/H`$ intervals. Thus the total joint description length is bounded by

```math
O\left(\frac{n^2 B}{H}+
\sum_i\frac{V_i}{H}\big[n(1+R_i/W_i)+i(1+D_i/W_i)\big]\right).
```

The first term and the two unit terms cost $`o(B)`$ since $`H\ge Q\sqrt n/2`$ and $`nt=o(B)`$. The other two terms per index, before absolute constants, satisfy

```math
\begin{aligned}
\frac{V_i}{H}\frac{nR_i}{W_i}
 &\le \frac{2nBt^2}{Q^2 j^9}\le \frac{2B}{j^9},\\[0pt]
\frac{V_i}{H}\frac{iD_i}{W_i}
 &\le \frac{iB}{j^7}\le \frac{B}{j^6}.
\end{aligned}
```

This is the reason for the upper limit on $t$. Take $C$ sufficiently large and then $n$ large. After removing descriptions longer than $H/16$ there are at least $`B/(2H)`$ intervals.

### Joint patterns and the same negatives

For one fixed description condition on the values of all side coordinates on its indicated tiles, as in [the conditional count](joint.md#side-inputs-of-different-machines). The number of unique fresh coordinates is at least

```math
H-d(H/Q)^2-\sum_i 3dHV_i/Q^2
\ \ge\ H(1-d/t-3d\sum_i j^{-5})\ \ge\ 3H/4 .
```

Thus except on another $`2^{-\Omega(H)}`$ of seeds each retained interval has at least $`2^{H/2}`$ patterns matching **all** observed machines and their indicated side bits. The conflict bound per interval including itself is at most $`1+\sum_i V_i/H\le 1+2t\sum_i j^{-5}`$. Greedy selection gives $`m=\lceil32 Z/H\rceil`$ mutually compatible intervals because $`B/(Zt)\to\infty`$ by $`\mu\lt1/8`$. Use one common donor seed for each chosen pattern. The stopped histories in every machine now replay on the same $`2^{mH/2}`$ or more words. This exceeds the YES catalogue and costs at most $`mH\le33Z`$ changed positions. The [halt contradiction and exceptional fallback](joint.md#combine-enough-changes-to-force-genuine-no) give (3).

For comparison, [MOTION's larger-field bill](https://github.com/amcnamara/research-complexity/blob/111510bc41dfb3b1f7ecfb2fee0b2e0b6d991498/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion/field.md#a-larger-read-allowance-at-fixed-exponents) is $`\Omega(B\sqrt{SL})`$ unconditionally with machine-dependent negatives. Here the shared pair law at the upper limit loses a factor $`\sqrt L`$ in that comparison. There is no claim that this loss is necessary.
