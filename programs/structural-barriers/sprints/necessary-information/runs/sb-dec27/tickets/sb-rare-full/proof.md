# Rare full disclosure beats a third short read

**Candidate counterexample.** For growing primes $D$, put $`h=D^3`$. The supplier knows an arbitrary word over $`[h]`$ on $`\mathbb F_D^3`$ and sends $h$ bits before demand. The observer knows a binary table on letters and a request. The reader has only the request, its actual addressed letters, public coins and a fixed $q$-bit report including control. Work and descriptions are free.

There is a protocol with the following guarantees.

* Each fixed word, table and request before independent public coins gets **all** its answers correct with probability at least $2/3$. Requests are singletons, verticals and all lines of slopes $1,2,3$ in each horizontal layer.
* Horizontal and singleton access is unrestricted. A vertical uses at most two contiguous reads of at most $`3D^2=o(h)`$ bits each, with optional subsequent full disclosure of the supplier message to the observer. The decision to take disclosure and the two addresses use just the request and public tape.
* For every fixed word, table and vertical, the probability of full disclosure tends to $0.000960768$. In particular the frequency $`\theta_D`$ under independent uniform word, table and vertical with the public tape satisfies

```math
\limsup\theta_D\lt 1/1000,\qquad
\lim q/h=0.55193\lt 2^{-3000/3499}.
\qquad (1)
```

The [calibrated strip construction](https://github.com/amcnamara/research-complexity/blob/69086bf0aff6957cae2f5df7b1d9f4cda8e73323/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/rare_reads.md#the-list-change) permits a full intersection to use three local permissions. Here we add one **global set of letters** $C$. A letter in $C$ needs none of those permissions at full intersections. All three incident horizontals and the disclosed vertical accept it. The supplier pays once to make $C$ unusually helpful on those intersections. Only the unrestricted requests need to know $C$.

## Geometry and probabilities

Use the following exact rationals. Write $d$ for the target list density, $x$ for the probability of choice A, $`b_0`$ for the fraction of extra layers in choice B, $p$ for the strip fraction in each direction, and $c,a$ for the limiting triple and union fractions in A.

```math
\begin{aligned}
d&=0.55193,\quad x=0.40032,\quad b_0=0.16624,\\[0pt]
p&=0.0584,\quad c=0.0024,\quad a=3p(1-p)+c=0.16736832 .
\end{aligned}
\qquad (2)
```

A vertical fixes the base point $`v=(v_1,v_2)`$ and varies the height. A strip fixes one offset $`v_2-jv_1`$ for $`j\in\{1,2,3\}`$ at all heights. Each strip contains $D$ verticals. Call a base point full if all three of its strips are selected. The term **full row** refers to any position over a full point.

**Choice A.** Use the [shifted intervals](https://github.com/amcnamara/research-complexity/blob/69086bf0aff6957cae2f5df7b1d9f4cda8e73323/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/rare_reads.md#obtaining-the-two-fractions) with these parameters. Multiply the three offsets by $1,-2,1$ respectively so that they sum to zero. Any two are independent uniform at a uniform base point for $`D\gt 3`$. Let $`M=\lfloor pD/2\rfloor`$. Select the first two scaled offsets in $`[-M,M]`$ and the third in a translate of that interval, using residues modulo $D$.

At shift zero the full count is $`3M^2+3M+1`$, from counting pairs whose sum also lies in the interval. The fraction tends to $`3p^2/4=0.00255792\gt c`$. At shift $`3M+1`$ the count vanishes since $`6M+1\lt D`$ eventually. Each step changes the count by at most $`2(2M+1)`$. Choose a shift giving full fraction $`c_D=c+O(1/D)`$. The union fraction is $`a_D=3p_D(1-p_D)+c_D=a+O(1/D)`$ by pairwise independence, where $`p_D=(2M+1)/D`$. Apply one uniform random translation of the base to make these frequencies pointwise probabilities.

Serve all horizontals and all verticals in the union. Only full points use full disclosure. With one or two selected strips the vertical reads one field per incident selected strip. With three, it may first read two such fields in fixed slope order and then take full access.

**Choice B.** Pick one uniform slope. Serve all verticals and all horizontals of this slope using its partition into $D$ strips. Also serve all horizontals in $`\lceil b_0D\rceil`$ uniformly selected distinct layers. No full vertical disclosure is used.

Both choices serve singletons via a served horizontal. Thus the limiting probabilities of missing a fixed vertical or horizontal due to the geometry, and the limiting disclosure probability, are respectively

```math
\begin{aligned}
x(1-a)&=0.3333191141376\lt1/3,\\[0pt]
(1-x)(1-b_0)\,2/3&=0.3333261312\lt1/3,\\[0pt]
xc&=0.000960768 .
\end{aligned}
\qquad (3)
```

The strict margins absorb rounding and all vanishing failure probabilities.

## A common set for the full rows

All lists below are subsets of the letter alphabet. Set

```math
g=2/9,\quad s=3/4,\quad
L=\log_2(1/d),\quad J=\log_2(1/s),\quad
K=\tfrac12\log_2(81/56).
\qquad (4)
```

Here $K$ is the binary relative entropy in bits from a fair coin to a coin of mean $g$. We have $`s^2=9/16\gt d`$.

For every field of charge $`u'`$ bits we draw an independent public array of $`2^{\lceil u'+3\log_2 h\rceil}`$ independent candidates from the specified law. The supplier sends the index of the first acceptable one. If a candidate succeeds with probability at least $`2^{-u'}`$ the chance of no success is at most $`\exp(-h^3)`$. On success the chosen candidate has the candidate law conditioned on acceptance, by summing over the earlier independent failures. On any search failure the supplier may send a default message. For probability bounds one may first use infinite independent arrays and then charge a failure whenever a first acceptable index is outside its field. This avoids conditioning early draws on later successes.

Fix **any** word and the public geometry in A. Write $F$ for the distinct letters occurring in full rows, $`m=|F|\le c_Dh`$. For each selected strip or horizontal layer $B$ write $`m_B`$ for its number of full rows and $`F_B\subseteq F`$ for their distinct letters. Every such block has $`D^2`$ rows.

Generate a candidate $C$ by including each letter independently with probability $g$. Require

```math
|C\cap F|\le m/2+D^2,\qquad
|F_B\setminus C|\le m_B/2+D^{3/2}
\quad\text{for every block }B .
\qquad (5)
```

The global field has charge $`c_Dh K+2D^2+1`$. To see why, temporarily change the inclusion probability to $1/2$ on $F$ only. Under this law the first failure probability is at most $`\exp(-2D)`$ by Hoeffding since $`m\le D^3`$. Each remaining failure probability is at most $`\exp(-2D)`$ since $`|F_B|\le m_B\le D^2`$. Empty sets satisfy the constraints automatically. With at most $`4D`$ blocks, the event has probability at least $1/2$ eventually, uniformly in the word. No independence across blocks is required.

At a set with $`k=|C\cap F|`$ the base-two logarithm of the likelihood ratio of the changed law to the candidate law is

```math
k\log_2(9/4)+(m-k)\log_2(9/14)
=mK+(k-m/2)\log_2(7/2)
\le c_Dh K+2D^2
\qquad (6)
```

on (5). Summing the original probabilities over (5) justifies the charge including the extra bit. Crucially, **the selected set still has independent inclusion probability $g$ off $F$**, since acceptance only uses $F$. Counting distinct letters in (5) handles even a word in which one repeated letter occupies an entire block. The bound per block lets us fix every field length from the geometry before seeing the word.

## Fields and list decoding in A

Write $`\rho=D^{3/2}`$. For a strip $S$ and a height $z$ use the notation $`m_S,m_z`$ from (5).

1. **Strip permissions.** For each selected strip $S$ generate $`P_S`$ by including each letter independently with probability $s$. Require every letter in its nonfull rows and every full-row letter there outside $C$. Charge

```math
J(D^2-m_S/2+\rho).
```

There are at most $`D^2-m_S`$ distinct nonfull requirements and at most $`m_S/2+\rho`$ more by (5). Given $C$ use independent searches for all strips.

2. **Layers.** At every height generate a nested pair $`A_{0,z}\subseteq A_{1,z}`$ with respective inclusion probabilities $d$ and $`s^2`$, independently by letter. Require the smaller set on all nonfull rows and the larger set on full rows whose letter is outside $C$. Charge

```math
L(D^2-m_z)+2J(m_z/2+\rho).
```

This again follows from (5). A repeated letter requiring both sets only needs inclusion in the smaller one. Layer searches are independent of strip searches given $C$.

A horizontal at height $z$ with unselected strip uses $`A_{0,z}`$. In a selected strip $S$ it uses

```math
C\ \cup\ (P_S\cap A_{1,z}).
\qquad (7)
```

At a nonfull row the letter is in the smaller layer set and in each incident selected permission. At a full row all three strips are selected. The letter is either in $C$ or in every incident permission and the larger layer set. This verifies (7) simultaneously along all served lines.

3. **Short verticals.** Let $`k_v`$ count incident selected strips. When $`k_v\in\{1,2\}`$, generate a fresh set $`R_v`$ with independent inclusion probability $`d/s^{k_v}\le1`$ and require all letters on that vertical. Its charge is $`D(L-k_vJ)`$. The list is $`R_v`$ intersected with all incident selected permissions. The requirements on $`R_v`$ use only the vertical letters, so its search can be independent of all previous ones.

4. **Disclosed verticals.** For $`k_v=3`$ the list is

```math
C\ \cup\ \bigcap_{S\ \mathrm{incident\ at}\ v} P_S .
\qquad (8)
```

No residual field is needed. For $`k_v=0`$ the vertical is unserved.

Place the global field separately. Give each selected strip a single contiguous field containing its permission index and the residual indices for short verticals assigned to it. Assign each such vertical to its first incident selected strip in slope order. At most $D$ residual indices belong to any one field. Its length is bounded by $`(J+L)D^2+o(D^2)\lt 3D^2`$. All boundaries and assignments are public. A short vertical needs only its one or two strip fields, even though the supplier used $C$ when choosing their contents. Both (7) and (8) may refer to the separate global field.

## List sizes, including after search

We show simultaneously for the fixed word that all served lists have size at most

```math
l=\left\lceil dh+8D^2\right\rceil
\qquad (9)
```

except with probability $o(1)$, uniformly in the geometry. Use the infinite-array experiment above. For any one line, take the union of letters in the blocks and vertical used for its local fields. This has size at most $`4D^2`$. Conditional on $C$, membership outside this union in each used field has the original law, independently by letter and across fields. Indeed every local acceptance test uses only letters in its own block or vertical. For (7) and (8) the local tests depend on $C$ only via $`C\cap F`$.

* For a short vertical the product density is $`s^{k_v}d/s^{k_v}=d`$. The small layer list also has density $d$ off its own forced letters.
* For (7) and (8) exclude all of $F$ as well, and condition only on $`C\cap F`$. Off the excluded letters the indicators are independent with mean

```math
r=g+(1-g)s^3=\frac{317}{576}.
```

Even giving every excluded letter membership, the conditional expected size is at most $`[r+(1-r)c_D]h+4D^2`$. Eventually $`c_D\le1/400`$, and

```math
r+(1-r)/400=0.5514713541\ldots\lt d .
\qquad (10)
```

In either case count excluded letters deterministically and apply Hoeffding to the remaining independent indicators. A deviation of $`D^2`$ costs at most $`\exp(-2D)`$ in probability. A union bound over $`O(D^2)`$ lists suffices. This calculation uses only independence within each test. Different lines may share all of $C$.

In B, for each of the $D$ strips in the chosen direction and each selected layer, take a fresh set of density $d$ requiring every actual letter in the block. Charge $`LD^2`$ per block and use its index as one field. At most $`D^2`$ letters per block are forced and the same tail bound applies. A served request uses one covering block in a public order. A vertical needs just its own strip field.

## The common supplier budget

All index rounding and search overhead is $`O(D^2\log h)=o(h)`$. The $`O(D)`$ allowances $`O(\rho)`$ and the global $`2D^2+1`$ also sum to $o(h)$. For choice A the incidence counts are

```math
\sum_S m_S=3c_Dh,\qquad \sum_z m_z=c_Dh,\qquad
\sum_S D^2=D\!\!\sum_{v:\, k_v\in\{1,2\}} k_v+3c_Dh ,
```

where sums over strips use just the selected ones. Each short vertical discounts its own field by $`Dk_v J`$ and thereby cancels precisely the nonfull permission cost. At full rows (5) leaves one half of each of three permission charges, together with half of the larger layer charge $2J$. In detail the normalized total in A, up to $o(1)$, is

```math
\begin{aligned}
&c_DK+\frac Jh\sum_S(D^2-m_S/2)
 +(1-c_D)L+c_DJ+\frac Dh\sum_{v:\,k_v\in\{1,2\}}(L-k_vJ)\\[0pt]
&\quad=(1+a_D-2c_D)L+c_D(K+5J/2).
\end{aligned}
\qquad (11)
```

Thus it suffices that

```math
(1+a-2c)L+c(K+5J/2)\lt1,\qquad (1+b_0)L\lt1.
\qquad (12)
```

For explicit bounds put $`y=2^6d^7`$. We have $`1-y\gt0.00145`$, $`1/y-1\lt0.00146`$ and $`1-y\le-\ln y\le1/y-1`$. With $`0.693\lt\ln2\lt0.694`$ this gives

```math
\frac{3000}{3499}\lt0.8574\lt L
=\frac{6-\ln y/\ln2}{7}\lt0.85745 .
```

Also $`(4/3)^{12}\lt 2^5`$ and $`(81/56)^{15}\lt2^8`$, so $`J\lt5/12`$ and $`K\lt4/15`$. Substitution bounds the two costs in (12) by $0.999984205984$ and $0.999992488$ respectively. For all sufficiently large $D$ every field therefore fits its public location and both messages can be padded to exactly $h$ bits. The lower estimate on $L$ gives the strict comparison in (1).

## One report format

Use the [common table argument](https://github.com/amcnamara/research-complexity/blob/69086bf0aff6957cae2f5df7b1d9f4cda8e73323/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/rare_reads.md#the-list-change). For large $D$ use

```math
q=l+\lceil\log_2(1+h\ln3)\rceil .
```

Fix a family of $`2^q`$ binary tables extending every partial binary assignment of size at most $l$. It exists since independent uniform tables have probability at most $`3^h\exp(-2^{q-l})\lt1`$ of missing some such assignment. The observer chooses a family member agreeing with the input table on the requested list. The reader uses its index to look up each addressed letter. There is no other control or disclosure to the reader. Use a fixed index on an unserved request or overflow. A singleton uses the list of a publicly chosen served horizontal through it.

All searches and probabilities are independent of the input table. The stated random choices may use a public tape of independent fair bits, with exact discrete sampling almost surely. Alternatively, finite approximations to the whole finite random experiment within vanishing total variation preserve all strict margins. By (3), (9) and the search bounds each fixed input has the claimed success for sufficiently large primes. For any remaining sizes simply report the entire table with no supplier access. This proves (1).
