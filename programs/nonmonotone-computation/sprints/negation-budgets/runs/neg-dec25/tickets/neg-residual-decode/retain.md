# Choosing disjoint row panels with the same columns

Use [the rectangular setting](labels.md) with $r$ active rows and $m$ columns. In its use below, a circuit block with internal NOTs must face several comparisons during which the same subset of deficient rows cannot be reused. The previous [single-panel estimate](https://github.com/amcnamara/research-complexity/blob/bd80e350219281af35ee57a924a27eae6c8fc5b8/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-schedule/spread.md#a-panel-retaining-joint-spread) also charged exclusions of already assigned rows. Here we choose all required row sets in advance. No loss proportional to the number of previously assigned rows times a deficient-row marginal is needed.

Let a family $`\mathcal F`$ of rectangle negatives have conditional density at least $`n^{-xk}`$ given that their shores include the respective endpoints of a fixed partial matching $P$ of active rows to columns. The law before conditioning is uniform on independent $h$-sets of rows and $`(h-1)`$-sets of columns. We can restrict the family to those containing the prescription on both shores. Write $`\eta=1/512`$. Suppose

```math
|P|+xk/\eta\le k/100,\qquad
h-|P|-xk/\eta\ge k/2,\qquad
s_0\le s,\qquad 4ts\le r,\qquad ts\le n^{9/10}.
```

Here $s,t$ are positive integers. A shore pair includes a partial matching when each of its endpoints is in the indicated shore. No bijection of the unequal shores is posited.

## A balanced prescription

Extend $P$ as follows. If prescribing $a$ more rows and $a$ more columns to belong to the shores raises the conditional density of $`\mathcal F`$ by a factor greater than $`n^{\eta a}`$, pair them by any bijection and repeat. Only feasible prescriptions with $a$ positive are considered. The final matching $J$ satisfies

```math
P\subseteq J,\qquad |J|\le |P|+xk/\eta .                          \qquad (5)
```

Indeed the density cannot exceed one. Some member of the family includes $J$. Discard the prescribed vertices from both shores. Let $`r'=r-|J|`$, $`m'=m-|J|`$, $`h'=h-|J|`$ and take the law $`\mu`$ uniform on the remaining pairs $`(U,V)`$ of sizes $`h',h'-1`$ extending to members of the family with the prescription. It has density relative to the uniform pair law bounded above by $`n^{xk}`$.

For sets $A$ of $a$ free rows and $B$ of $b$ free columns we have

```math
\mu[A\subseteq U,\ B\subseteq V]\le \tau_r^a \tau_m^b,\qquad
\tau_r=4kn^{2\eta}/r,\qquad \tau_m=4kn^{2\eta}/n.                   \qquad (6)
```

For $`\max(a,b)\le h'-1`$, the ratio to the unrestricted uniform containment probability is at most $`n^{\eta\max(a,b)}`$. This is the stopping condition at equal sizes. Otherwise average over the additional vertices needed on the smaller prescription. Every pair meeting the original prescription contains the same number of enlarged prescriptions. If $`a=h'`$, drop one row and restore its uniform price at loss at most $n$, absorbed since $`\eta h'\ge1`$ eventually. The uniform price itself is at most $`(h'/r')^a(h'/m')^b`$. Use $`r'\ge r/2`$ and $`m'\ge n/3`$. Impossible events have probability zero.

## Simultaneous control inside a random panel

For a uniform $s$-subset $S$ of the free rows set $`p_0=s/r'`$ and

```math
Z_{A,B}(S)=\mu[A\subseteq U,\ B\subseteq V,\ U\subseteq S],
\qquad Z=Z_{\varnothing,\varnothing}.
```

A panel is good if all these bounds hold.

```math
\begin{aligned}
Z&\ge p_0^{h'}/2,\\[0pt]
Z_{A,B}&\le p_0^{h'} n^{-4a/3}
&&\text{for }1\le |A|=|B|=a\le h'-1,\\[0pt]
Z_{\varnothing,\{j\}}&\le p_0^{h'} n^{-91/100}
&&\text{for every column }j .
\end{aligned}                                                       \qquad (7)
```

The probability of goodness tends to one uniformly. For each fixed integer $d$ positive,

```math
\mathbb E_S Z_{A,B}^d
\le\left(p_0^{h'-a}\tau_r^a\tau_m^b
  \exp(dh'\tau_r/p_0)\right)^d .                                  \qquad (8)
```

Take $d$ independent samples from $`\mu`$ and upper bound the chance the panel contains all their rows by $`p_0`$ to the size of their union. Given the previous union, subtract $A$ from it to get $D$ of size at most $`dh'`$. On the prescription event, the new factor is at most $`p_0^{h'-a}p_0^{-|U\cap D|}`$. Expansion under (6) gives

```math
\mathbb E_\mu\left[{\bf1}_{A\subseteq U,B\subseteq V}p_0^{-|U\cap D|}\right]
\le \sum_{C\subseteq D}(p_0^{-1}-1)^{|C|}\tau_r^{a+|C|}\tau_m^b
\le \tau_r^a\tau_m^b \exp(dh'\tau_r/p_0).
```

Iteration proves (8). The estimates used here are

```math
h'\tau_r/p_0=o(1),\qquad
\tau_r\tau_m/p_0\le16 n^{-177/128},\qquad
\tau_m\le4 n^{-239/256}.
```

Indeed the middle power uses $`1/8+4\eta-33/64-1=-177/128`$. This is where the different row and column denominators in (6) matter. The first bound uses $`k^2 n^{2\eta}/s=o(1)`$. Also $`\mathbb E Z=(s)_{h'}/(r')_{h'}=(1-o(1))p_0^{h'}`$ since $`k^2=o(s)`$. Equation (8) with $`d=2`$ therefore gives the first line of (7) with high probability. With $`d=256`$ the probability of violating the second line at a fixed prescription is at most $`n^{-10a}`$ eventually. For the third line it is at most $`n^{-5}`$. These margins follow from $`256(177/128-4/3)\gt10`$ and $`256(239/256-91/100)\gt5`$. A union bound over at most $`n^{2a}`$ pairs for each $a$ and at most $n$ columns proves (7).

## Keep the panels through every history

Take $`2t`$ disjoint uniform panels by partitioning the beginning of a random ordering of the free rows. There is room since $`r'\ge r-k/100\ge 2ts`$. The expected number of good panels exceeds $t$. Fix any $t$ good disjoint panels, in order. Independence between panels is unnecessary.

For each chosen $S$, condition $`\mu`$ on $`U\subseteq S`$ and on $V$ avoiding any prescribed set of at most $`ts`$ free columns. By the last line of (7) the second conditioning discards at most $`2ts n^{-91/100}=o(1)`$ of the mass after the first. Thus the resulting law $`\nu`$ satisfies

```math
\begin{aligned}
\frac{\nu}{\text{uniform on the panel and available columns}}
&\le4 n^{xk},\\[0pt]
\nu[A\subseteq U,\ B\subseteq V]&\le4n^{-4a/3}
\quad (1\le |A|=|B|=a\le h'-1).
\end{aligned}                                                       \qquad (9)
```

For the first line, under the unrestricted uniform pair law the joint conditioning event has probability at most $`p_0^{h'}`$. Under $`\mu`$ its probability is at least $`p_0^{h'}/4`$. Apply the earlier density bound. The second line follows from (7) with the same denominator.

These bounds hold for **every** earlier assignment of injections on the other panels. Membership $`U\subseteq S`$ already avoids their rows, while the column estimate allows an arbitrary set of their images. This is why nesting will cost the number of needed subpanels and not a further factor $k$.
