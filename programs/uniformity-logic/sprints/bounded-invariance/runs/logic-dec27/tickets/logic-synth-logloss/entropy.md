# A logarithmic bound for damaged transitions

We need a local rule that forces many sites to be present, despite a small number of failed checks. A size bound on completely correct components would leave open the case of a single large damaged component. The argument here optimizes over one graph on **all** its time sites. It does not assume layers, well-founded paths or connectivity.

Use base-two logarithms. Take the following absolute constants. Large values separate the costs in the proof.

```math
 R=2^{60},\quad k=2^R,\quad d_0=2^{90},\quad D=d_0^2,\quad
 A=2^{20},\quad \rho=1/4 .
```

A regular graph here has named ports, a reverse port at every destination and an involution of all ports. Loops, fixed ports and repetitions are allowed. Its random uniform step is a symmetric stochastic matrix. This auxiliary graph will be encoded in a simple graph.

## One transition

Start with $k$ identical disjoint copies of any $D$-regular graph of matrix $B$. The copies are the colors. Group the $k$ versions of each point into a cloud. The new graph has the same points, with one cloud per original point. Write $`P=(I+B)/2`$. Give the walks for $`P^8`$ uniform port indices in $`\{0,1\}^R`$. Use eight choices among $2D$ ports each, half of them stays, and keep the extra bits as repeated copies. Reversal with reverse ports, keeping the extra bits, is an involution $W$ on the cloud positions. Indeed $`8\log(2D)=1448\le R`$.

Fix a symmetric $`d_0`$-regular walk $H$ on the colors, with norm at most $`\lambda=1/128`$ off constants. One can use independent uniform binary masks, each acting by componentwise addition modulo two. For any nonconstant binary character the eigenvalue is an average of independent fair signs. The exponential moment of one sign is $`\cosh t\le\exp(t^2/2)`$ by the power series. Markov's inequality on both tails and a union bound give probability at most $`2^{R+1}\exp(-d_0\lambda^2/2)\lt1`$ of failure. The characters form an orthogonal basis by cancellation in any differing bit. Enumerate masks until all character sums pass. This finite search is independent of any input size.

The new matrix is $`Z=HWH`$, applying $H$ within clouds. Use the two mask indices as port and reverse their order at the other end. This is the [zig-zag product](https://arxiv.org/pdf/math/0406038) with degree $D$ again. We need the following energy comparison for **arbitrary** starting graphs.

Let $J$ lift a vector to constants on each cloud, dividing by $`\sqrt k`$. Then $`J^*J=I`$, $`J^*WJ=P^8`$. Given a real vector $f$ on the new graph, put $`a=J^* f`$, $`b=f-Ja`$ and $`g=JPa`$ on the old copies. In particular the operation producing $g$ averages the cloud and takes a lazy step. Denote by $`B_\cup`$ the union of the old copies. For any symmetric stochastic matrix $Q$ write

```math
 S_Q(f)=\langle f,(Q-\rho I)f\rangle,\qquad
 E_Q(f)=\langle f,(I-Q)f\rangle .
```

We claim

```math
 S_{B_\cup}(g)-S_Z(f)\ \ge\ E_Z(f)/256 .
```

Indeed $`Hf=Ja+Hb`$ with $`\|Hb\|\le\lambda\|b\|`$. The squared norm of the part of $`WJa`$ perpendicular to cloud constants is $`\langle a,(I-P^{16})a\rangle`$. Bound the cross term by $`\|b\|^2/16`$ plus sixteen times $`\lambda^2`$ times this last expression. The term with two occurrences of $`Hb`$ costs at most $`\lambda^2\|b\|^2`$. Consequently

```math
 S_Z(f)\le
 \langle a,(P^8-\rho I+16\lambda^2(I-P^{16}))a\rangle
 -\|b\|^2/8 .
```

On an eigenvalue $`p\in[0,1]`$ of $P$, the old score on $g$ has coefficient $`p^2(2p-1-\rho)`$ on $a$. The difference before the term in $`\lambda^2`$ is

```math
 (1-p)(1/4+p/4-p^2+p^3+p^4+p^5+p^6+p^7).
```

The factor in parentheses is at least $`1/4-4/27`$ by maximizing $`p^2(1-p)`$. Since $`1-p^{16}\le16(1-p)`$, the score difference is at least $`\langle a,(I-P)a\rangle/16+\|b\|^2/8`$. Finally the energy of a sum is at most twice the sum of energies. The energy of $`Ja`$ is $`\langle a,(I-P^8)a\rangle`$, and that of $b$ at most $`2\|b\|^2`$. This proves the claim. All these inequalities add over vector coordinates.

## Statement on an arbitrary finite set

Let $X$ be a set of at most $m$ time sites, $`m\ge1`$, with symmetric stochastic matrix $Q$. Take an integer $`L\ge\max(2^{40}R,\log m)`$ and a number $d$ of failed sites. Suppose there are two subsets $U,V$ of the same size $u$, identified by a bijection, satisfying the following conditions.

* On $U$ the rows of $Q$ agree with a union $`B_\cup`$ of $k$ identical copies except at at most $d$ sites. On $V$ they agree with the corresponding $Z$ except at at most $d$ sites. Agreement includes zero mass outside the indicated set.
* All but at most $d$ sites of $`X\setminus V`$ have only self loops, meaning $`Q_{xx}=1`$.

The sets may overlap. With $`r=|X|-u`$ and $`0\log 0=0`$, we will prove

```math
 Ru \le r\log r + 32 A L d .
```

## Potential and loss of small classes

For a labeling $f$ give each $x$ a finite probability vector $`f(x)`$ with a common label set of arbitrary finite cardinality. Put $`s_i=\sum_x f_i(x)`$, $`\epsilon=1/(4096 k)`$ and

```math
 \phi(s)=s\log\max(\epsilon,s),\qquad
 F_Q(f)=\sum_i\phi(s_i)+AL\left((1-\rho)|X|-S_Q(f)\right).
```

Here scores and energies are summed over labels. The penalty is nonnegative because the squared norm at each site is at most one and $Q$ is a symmetric stochastic contraction. In particular $`E_Q(f)=\tfrac12\sum_{x,y}Q_{xy}\|f(x)-f(y)\|^2`$ by the two unit marginals. Also $`\phi`$ is superadditive since the logarithmic factor is nondecreasing. Its Lipschitz constant on $`[0,m]`$ is at most $2L$ by differentiation on either side of the corner. Thus the infimum over all finite labelings is finite. Take a labeling within $`\eta\in(0,1)`$ of that infimum. Any change, including adding fresh labels, can decrease the potential by at most $`\eta`$.

Restrict $f$ to $V$, and call a label small if its mass on $V$ is below $`k\epsilon=1/4096`$. Write $T$ for the sum of these masses and $`E=E_Z(f|_V)`$. We need a bound with no additive cost per connected component,

```math
 T\le 2^{18}(E+d)+o(1) \qquad (\eta\to0).
```

Here $X$ and all size parameters stay fixed. The bound will be uniform in the label count.

**Low norms.** For any subset $S$ of points of $X$ with $`\|f(x)\|\le1/4`$, replace all labels on $S$ by a single new label. The score increases by at least $`Q(S,S)-(\rho+1/2)|S|`$, where $`Q(S,S)=\sum_{x,y\in S}Q_{xy}`$. This charges at most $`1/4`$ for old agreement in each orientation of edges incident to $S$, and the worst diagonal penalty. The mass term increases by at most $`4L|S|`$. Near minimality implies $`Q(S,S)\le (3/4+4/A)|S|+\eta/(AL)`$. Therefore $`Q(S,X\setminus S)\ge |S|/8`$ for every such set, including the empty set.

Let $`w(x)=(1/4-\|f(x)\|)_+`$ on $V$ and zero elsewhere. Integrate the last cut inequality over the superlevel sets of $`w^2`$. Counting both orientations gives

```math
 \tfrac14\sum_x w(x)^2
 \le \sum_{x,y}Q_{xy}|w(x)^2-w(y)^2|
 \le \sqrt{8 E_Q(w)\sum_x w(x)^2} .
```

The second step uses Cauchy–Schwarz on the difference and sum. Thus $`\sum w^2\le128 E_Q(w)`$. As $w$ vanishes off $V$, replacing $Q$ by $Z$ on $V$ changes the energy by at most $d$ by the row hypothesis. The norm cutoff is 1-Lipschitz, so $`E_Q(w)\le E+d`$. At most $`2^{13}(E+d)`$ sites of $V$ have norm at most $`1/8`$.

**Small mass at the other sites.** Exclude also the at most $d$ exceptional rows of $V$, and those with

```math
 \sum_{y\in V} Z_{xy}\|f(x)-f(y)\|^2 \gt 2^{-16}.
```

The latter cost at most $`2^{17} E`$ sites by summing. At any remaining $x$, let $`v=f(x)`$ and $`a=(Q f)(x)-\rho v`$. Then $`\|(Q f)(x)-v\|\le 2^{-8}`$ and

```math
 v\cdot a \ge (1-\rho)\|v\|^2-2^{-8}\ge 1/128 .
```

If $v$ has mass $`q\gt0`$ in small labels, let $z$ be its conditional distribution on them. Since this row is supported on $V$, $`z\cdot a\le1/4096`$. Change $v$ at $x$ alone by adding $`\beta q(v-z)`$, $`\beta=2^{-12}`$. This remains a probability vector. The score gain is at least

```math
 2\beta q(1/128-1/4096)-4\beta^2q^2\ \ge\ \beta q/256 ,
```

by expanding the quadratic and bounding the changed diagonal term. The mass cost is at most $`4L\beta q`$. Thus $`L\beta q(A/256-4)\le\eta`$. Summing over at most $m$ sites and using unit mass on the excluded sites proves the bound on $T$. This step prevents arbitrary splitting into very many tiny labels from circumventing the count.

## Closing the inequality

On a restricted set use the same parameters $`L,\epsilon,A`$. First,

```math
 F_Q(f)\ \ge\ F_Z(f|_V)-5ALd .
```

Indeed the rows of $V$ change the agreement sum by at most $d$. By superadditivity we may count each omitted point's mass term separately. For a self loop with distribution $v$ we have $`\sum_i\phi(v_i)\ge-2L(1-\|v\|^2)`$. This follows from $`-\log\max(\epsilon,p)\le2L(1-p)`$ on the unit interval, by splitting at $`1/2`$ and using convexity of the negative logarithm above it. The self-loop penalty covers this loss. Each remaining omitted point costs at most $2L$ in mass and $AL$ in penalty, and there are at most $d$ of them.

Next transform $`f|_V`$ to the cloud average followed by the lazy step, as in the transition comparison. At each site of $U$ append its old color to its label. The resulting distributions are valid, and the appended color leaves the score for $`B_\cup`$ unchanged because that graph never crosses colors. Each former mass $s$ on $V$ becomes $k$ masses of $`s/k`$. The mass cost falls by exactly $Rs$ if $`s\ge k\epsilon`$ and never increases otherwise. Give the remaining $r$ points of $X$ a single fresh label. Call the resulting labeling $g$.

The $d$ exceptional rows on $U$ cost at most $ALd$ in lost agreement. By symmetry the mass of edges from its complement into $U$ is also at most $d$, so the complement's penalty is at most $ALd$. Its mass cost is $`r\log r`$. The one-transition comparison now gives

```math
 F_Q(g)\le F_Z(f|_V)-R(u-T)-AL E/256+r\log r+2ALd .
```

Combining with $`F_Q(f)\le F_Q(g)+\eta`$, use $`2^{18}R\le AL/256`$ to absorb the energy term and then let $`\eta`$ decrease to zero. This yields $`Ru\le r\log r+32ALd`$ as asserted, including $`r=0`$. No limit of the graphs or of the label vectors has been taken.

[Scalar checks](Score.lean) verify the eigenvalue inequality, conversion of the energy estimate, low-norm scalar comparison, perturbation bound and final comparison from the indicated inputs. [Cuts.lean](Cuts.lean) proves the finite cut summation and the energy estimate from the expansion bound and the two counting marginals. It subtracts successive least positive values, then uses a quadratic inequality to obtain the same constant. Matrix construction, optimization, derivation of expansion and the remaining subset estimates are hand proofs.
