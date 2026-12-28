# One contiguous third interval suffices at every positive fraction

**Candidate theorem.** Fix $`0\lt\epsilon\le1`$ before taking growing primes $D$, and put $`h=D^3`$. For an arbitrary word over $`[h]`$ on $`\mathbb F_D^3`$, the supplier sends one $h$-bit encoding before demand. The observer knows the request and an arbitrary binary table on letters. On a singleton or a horizontal line of slope $1,2,3$ it has full access. On a vertical it has at most two contiguous reads of at most $`3D^2=o(h)`$ bits each, then optionally **one** contiguous read of at most $`\lfloor\epsilon h\rfloor`$ bits. The reader gets only the request, the addressed letters, public coins and a fixed $q$-bit report including control. Work and descriptions are free.

There is a protocol using only public geometry and the request for read decisions and addresses. Every fixed word, table and request before independent public coins gets all answers correct jointly with probability at least $2/3$. The third-read probability has limit strictly below $1/1000$ even for each fixed input to a vertical request, hence also under the independent uniform word, table and vertical test. It achieves

```math
\lim q/h=2^{-(L_0+\alpha\eta/200)}\lt 2^{-3000/3499},
\qquad L_0=\frac{3000}{3499},\qquad
\alpha=\frac1{10000},\qquad
\eta=\min\{\alpha,\epsilon/4\}.
\qquad (1)
```

The [prefix construction](https://github.com/amcnamara/research-complexity/blob/7f46c4c065bc2a1bfa2e62669ae49fc4d51f97d6/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/prefix_price.md#a-weak-bias-on-the-full-rows) uses a common index and three strip fields. To fit three reads, we restrict use of the [global letter set](https://github.com/amcnamara/research-complexity/blob/5d8fde4861385b0048ec7d3a723c9ac6fcf2a1e1/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-rare-full/proof.md#a-common-set-for-the-full-rows) to one group of triple intersections. Only a narrow range of third-direction strips participates in that group. Store **all** their fields next to the index. The rest of the triple intersections use [ordinary permissions](https://github.com/amcnamara/research-complexity/blob/69086bf0aff6957cae2f5df7b1d9f4cda8e73323/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/rare_reads.md#the-list-change) with no common index.

## Coverage parameters

Use two public choices, A with probability $x$, B otherwise. In A serve every horizontal and the union of selected strips of three slopes. A strip fixes one offset at all heights, so it consists of $D$ verticals. The limiting union fraction of verticals is $a$, the fraction in three selected strips is $c$, and only these triples need a third read. In B serve all verticals, all horizontals in one uniform direction and all horizontals in a uniform set of $`\lceil bD\rceil`$ layers. Both choices serve singletons via an incident served horizontal.

Start from the [calibrated parameters](https://github.com/amcnamara/research-complexity/blob/69086bf0aff6957cae2f5df7b1d9f4cda8e73323/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/rare_reads.md#matching-the-credit) and perturb them as follows.

```math
\begin{aligned}
x_0&=1001/2501,& a_0&=502/3003,& b_0&=499/3000,& c_0&=2501/1001000,\\[0pt]
\sigma&=\alpha\eta,& t&=\sigma/100,& L&=L_0+t/2,& d&=2^{-L},\\[0pt]
x&=x_0+t,& a&=a_0+3t,& b&=b_0-t,& c&=c_0-t .
\end{aligned}
\qquad (2)
```

Here $`0\lt t\le10^{-10}`$ is **fixed** as $D$ grows. The limiting vertical miss probability, horizontal miss probability and third-read probability, respectively, satisfy

```math
\begin{aligned}
x(1-a)&=1/3+t(1-a_0-3x_0)-3t^2\lt1/3,\\[0pt]
(1-x)(1-b)\,2/3&=1/3+(2/3)t(b_0-x_0-t)\lt1/3,\\[0pt]
xc&=1/1000+t(c_0-x_0-t)\lt1/1000 .
\end{aligned}
\qquad (3)
```

These strict margins will absorb all vanishing errors.

## Separate the two types of triples

At base point $`v=(v_1,v_2)`$ take the offsets

```math
w_1=v_2-v_1,\qquad w_2=-2(v_2-2v_1),\qquad w_3=v_2-3v_1.
```

They sum to zero. For $`D\gt3`$ any two parametrize the base bijectively. Thus they are pairwise independent uniform at a uniform point. Select offsets in each direction using two disjoint intervals of residues, called ordinary and special. The total selected fraction in each direction will tend to $p$, the smaller solution of

```math
3p(1-p)=a-c,\qquad 0.058\lt p\lt0.061.
\qquad (4)
```

The bounds follow by substitution since $`a-c=a_0-c_0+4t`$. Write $`(\gamma_1,\gamma_2,\gamma_3)=(\alpha,2\alpha,\eta)`$ for the special widths as fractions of $D$.

**Special offsets.** Take symmetric integer intervals of radii $`\lfloor\gamma_jD/2\rfloor`$ about $`m,m,-2m`$ respectively, reduced modulo $D$, where $`m=\lfloor D/3\rfloor`$. For any special first and third offsets the required second offset is special. In fact its displacement from $m$ has absolute value at most

```math
\lfloor\alpha D/2\rfloor+\lfloor\eta D/2\rfloor\le\lfloor\alpha D\rfloor .
```

The fraction $`\sigma_D`$ of special triples therefore tends to $`\sigma=\alpha\eta`$, with error $`O(1/D)`$. Keeping the first width fixed is what makes this fraction linear in the narrow third width.

**Ordinary offsets.** Use radii $`N_j=\lfloor(p-\gamma_j)D/2\rfloor`$. The first two centers are zero. Move the third center from zero to $`3N+1`$ in unit steps, where $`N=\lfloor pD/2\rfloor`$. During the entire shift every ordinary representative has magnitude less than $`0.13D`$ eventually. Each special interval lies within $`0.001D`$ of $D/3$ modulo $D$. Hence the two intervals of a direction are disjoint. A sum with one or two special terms lies within $`0.262D`$ of $D/3$ or $`2D/3`$ respectively, so **no mixed triple can sum to zero**.

At zero shift let $`n=\min_j N_j`$. The ordinary triple count is at least $`3n^2+3n+1`$ by counting pairs in $`[-n,n]^2`$ whose sum lies in $`[-n,n]`$. The corresponding limiting fraction is at least

```math
3(0.058-2\alpha)^2/4=0.00250563\gt1/400\gt c\gt c-\sigma\gt0.
\qquad (5)
```

At the last shift the count is zero since $`6N+1\lt D`$ eventually. At most $`2(2N+1)`$ triples change in one step, by fixing the entering or leaving third offset and varying the first. Use a shift giving ordinary triple fraction $`n_D=c-\sigma+O(1/D)`$. Thus the total triple fraction $`c_D=n_D+\sigma_D`$ tends to $c$. Pairwise independence and inclusion–exclusion give union fraction $`a_D=3p-3p^2+c_D+O(1/D)=a+O(1/D)`$. A uniform translation of the base makes these fractions the probabilities at every fixed point. The translation moves all three offset systems together, preserving incidence and type.

## Encoding the two components in one message

Call a row ordinary triple or special triple according to its vertical. Other rows are nontriple, including rows with one selected strip of each type. Use the constants

```math
s=3/4,\quad g=2/9,\quad J=\log_2(4/3),\quad
K=\tfrac12\log_2(81/56),\quad r=d^{1/3}.
\qquad (6)
```

The ordinary permission probability $r$ satisfies

```math
0.55193\lt d\lt s^2=9/16\lt r^2,\qquad
J\lt5/12,\qquad K\lt4/15 .
\qquad (7)
```

Indeed $`6/7\lt L\lt0.8574\lt\log_2(1/0.55193)`$ by (2) and the [earlier log calculation](https://github.com/amcnamara/research-complexity/blob/5d8fde4861385b0048ec7d3a723c9ac6fcf2a1e1/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-rare-full/proof.md#the-common-supplier-budget). Also $`2^{-6/7}\lt9/16`$ and $`d^2\gt1/4\gt(9/16)^3`$. The last two bounds use $`(4/3)^{12}\lt2^5`$ and $`(81/56)^{15}\lt2^8`$.

A charge $w$ means a publicly located field of $`\lceil w+3\log_2 h\rceil`$ bits indexing independent public candidates. With acceptance probability at least $`2^{-w}`$ the supplier can name the first acceptable one except with probability at most $`\exp(-h^3)`$. Use a default message on failure. Analyze unlimited arrays first, where a first acceptable candidate has its original law conditioned on acceptance. Charge every index overflow by a union bound. The estimates below hold for **any fixed word** and geometry.

### The only global index in A

Let $F$ be the distinct letters in the special triple rows, so $`|F|\le\sigma_Dh`$. For each special strip and each layer $B$ let $`m_B`$ count its special triple rows and $`F_B`$ their distinct letters. Generate $C$ by independent letter inclusions of probability $g$. Require

```math
|C\cap F|\le |F|/2+D^2,\qquad
|F_B\setminus C|\le m_B/2+\rho,\qquad \rho=D^{3/2}.
\qquad (8)
```

The charge is $`\sigma_DhK+2D^2+1`$. Indeed, under a comparison law with fair bits on $F$ only, Hoeffding bounds each violation by $`\exp(-2D)`$ since $`|F|\le D^3`$ and $`|F_B|\le D^2`$. All conditions together have probability at least $1/2$ eventually. On acceptance the log likelihood ratio in bits of the comparison law to the candidate law is

```math
|F|K+(|C\cap F|-|F|/2)\log_2(7/2)\le\sigma_DhK+2D^2.
```

This is the [distinct-letter argument](https://github.com/amcnamara/research-complexity/blob/5d8fde4861385b0048ec7d3a723c9ac6fcf2a1e1/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-rare-full/proof.md#a-common-set-for-the-full-rows) on the smaller set of rows. The chosen $C$ retains independent inclusion probability $g$ outside $F$.

### Local fields in A

Use independent searches conditional on $C$. The constraints below depend on $C$ only through $`C\cap F`$.

1. Each selected strip $S$ gets one permission set $`P_S`$ with independent inclusions of probability $`s_S=r`$ on ordinary strips and $`s_S=s`$ on special strips. An ordinary permission must contain all letters on the strip. Its charge is $`D^2 L/3`$. A special permission must contain all letters on its nontriple rows and those outside $C$ on its special triple rows. Its charge is $`(D^2-m_S/2+\rho)J`$ by (8). A strip cannot meet a triple of the opposite type.
2. At each height $z$ choose a chain of sets $`A_0\subseteq A_s\subseteq A_o`$ with respective probabilities $`d,s^2,r^2`$, using one independent uniform draw per letter. Require $`A_0`$ on the nontriple rows, $`A_s`$ on the special triple rows outside $C$ and $`A_o`$ on all ordinary triple rows. With $`n_z`$ ordinary and $`m_z`$ special triple rows, charge

```math
(D^2-m_z-n_z)L+(m_z/2+\rho)2J+n_z(2L/3).
```

For repeated letters the strongest requirement suffices by nesting, so multiplying the individual lower probabilities remains valid.

3. At a vertical with set $I$ of one or two incident selected strips, use a residual set with independent inclusions of probability $`d/\prod_{S\in I}s_S`$, requiring its own letters. This probability is at most one even for a mixed pair by (7). Charge $`D(L-\sum_{S\in I}\log_2(1/s_S))`$. Store this index with the strip in $I$ of least slope. Other verticals need no residual.

### Lists and the contiguous third read

A horizontal in its layer uses $`A_0`$ if its strip is unselected, $`P_S\cap A_o`$ if ordinary, and $`C\cup(P_S\cap A_s)`$ if special. A short served vertical uses its residual intersected with all its incident selected permissions. An ordinary triple vertical uses its three permissions intersected. A special triple vertical uses $C$ union the intersection of its three permissions. These rules cover all addressed letters on served requests by construction, including mixed pairs because the smaller layer set is contained in both larger ones.

Each selected strip occupies one contiguous field with its permission index followed by the residual indices assigned to it in public order. With at most $D$ residuals, each field has length at most $`(J+L)D^2+o(D^2)\lt3D^2`$, using $`L/3\lt J`$. All lengths depend only on public geometry. Arrange the supplier bits in the following order.

* First place the index of $C$, immediately followed by **every special strip field of slope three**, including any attached residuals.
* Then place the remaining strip fields and the layer fields in fixed order.

There are $`\eta D+O(1)`$ special strips of slope three. Thus the first block, including all its overhead, has length bounded by

```math
(\sigma K+3\eta+o(1))h,\qquad
\sigma K+3\eta=(3+\alpha K)\eta\lt4\eta\le\epsilon .
\qquad (9)
```

At a special triple, read the two incident fields of slopes one and two and then **the whole first block in a single interval**. This supplies $C$ and the incident third permission. At an ordinary triple take the three incident strip fields separately in slope order. Its last field also fits the third allowance eventually, since $`3D^2/h\to0`$. Strict slack in (9) handles the floor. All other served verticals take exactly their incident fields, at most two, even if one of these is inside the first block. An unserved vertical takes none. No permission or index is duplicated.

### Choice B

Give each of the $D$ strips in the chosen direction and each of the $`\lceil bD\rceil`$ selected layers one independent field of charge $`LD^2`$. Its candidates have inclusion probability $d$ independently by letter and must contain all letters of the block. Use the set of any one covering block in public order as the list. Every vertical uses its own strip, one short field. In either choice A or B use a publicly selected served horizontal through a singleton to supply its list.

## Bounding lists after all searches

Take $`l=\lceil dh+8D^2\rceil`$. For each list, exclude all letters in the strip, layer and vertical blocks whose local indices it uses. Their union has size at most $`4D^2`$. Only the fields used to **form** the list matter, even if the read covers other fields. Conditional on $`C\cap F`$ in A, local searches are independent, and every local test depends only on its own block letters. Therefore off this union each used set retains its candidate law, independently across indices and letters. Nested levels within one index need no independence.

* A short vertical has product probability $`(d/\prod s_S)\prod s_S=d`$ on each remaining letter. An ordinary triple vertical or a horizontal in an ordinary strip has probability $`r^3=d`$. An unselected horizontal strip in A uses the small layer set, and the lists in B also have probability $d$.
* A special triple vertical or a horizontal in a special strip uses $C$ as well. Exclude all of $F$ in addition. On remaining letters the bits of $C$ are independent of the local fields and each other. The membership probability and a bound allowing all of $F$ are

```math
z=g+(1-g)s^3=317/576,\qquad
z+(1-z)\sigma_D\le z+(1-z)/400\lt0.55193\lt d
\qquad (10)
```

for all sufficiently large $D$. This bound counts even letters repeated in unrelated blocks.

Count every excluded letter as present. In both cases the resulting conditional expectation is at most $`dh+4D^2`$. Hoeffding bounds an upward deviation of $`D^2`$ by $`\exp(-2D)`$. Taking a union bound over $`O(D^2)`$ lists and the earlier search failures gives simultaneous coverage and sizes at most $l$ except with probability $o(1)$, uniformly in the fixed word and geometry.

## Accounting for one supplier message

For every selected incidence on a nontriple row the permission charge per row is $`\log_2(1/s_S)`$. The residual charge subtracts that very amount, including on mixed pairs. Thus these permissions and residuals together cost $`(a_D-c_D)L`$ per input row on average, counting all rows in the denominator. Ordinary triples contribute three permissions at $L/3$ each. Special triples contribute three half charges at $J$ each by (8). The layer total per input row is $`(1-c_D)L+(2L/3)n_D+J\sigma_D`$. The common charge adds $`K\sigma_D`$. All these expressions omit at most $`O(D^2\log h + D^{5/2})`$ bits in total from index overhead, the global allowance and $`O(D)`$ occurrences of $\rho$.

Using $`n_D\to c-\sigma`$, the two normalized charge limits are

```math
\begin{aligned}
A&=(1+a-2c)L+\tfrac53(c-\sigma)L+(K+5J/2)\sigma\\[0pt]
 &=(1+a-c/3)L-G\sigma,\qquad G=5L/3-K-5J/2\gt1/10,\\[0pt]
B&=(1+b)L .
\end{aligned}
\qquad (11)
```

The bound for $G$ follows from $`L\gt6/7`$ and (7). At the original parameters $`1+a_0-c_0/3=1+b_0=1/L_0`$. Hence

```math
\begin{aligned}
A-1&=\left((1+b_0)/2+(10/3)L\right)t-G\sigma
       \lt4t-\sigma/10\lt0,\\[0pt]
B-1&=\left((1+b_0)/2-L\right)t\lt0 .
\end{aligned}
\qquad (12)
```

For each fixed $\epsilon$ the margins are strict constants. Eventually both layouts fit and can be padded to exactly $h$ bits. The two groups use the same layer indices, which is why their separation incurs no additional layer charge on the nontriple rows.

## One report and the limiting rate

Use $`q=l+\lceil\log_2(1+h\ln3)\rceil`$. Fix a family of $`2^q`$ binary tables extending every partial binary assignment to at most $l$ letters. Independent uniform tables miss some such assignment with probability at most $`3^h\exp(-2^{q-l})\lt1`$, proving existence. The observer names a family member agreeing with the given table on the list. The reader applies that member to each addressed letter. No extra control is needed. Use a fixed index if no name exists or the request is unserved.

By (3) and the uniform error bounds, every individual input eventually succeeds with probability at least $2/3$. The public geometry gives third-read probability $`xc_D`$ for every vertical, regardless of search outcomes. The finite random experiments may also be approximated within $o(1)$ total variation by finite public tapes, preserving the strict margins. For smaller sizes use no reads and report the entire table.

This proves (1), including for a success criterion allowing $`o(D)`$ errors on lines. For $`0\lt\epsilon\le1/2500`$ the exponent gain is $`\epsilon/8{,}000{,}000`$. The size threshold may depend on $\epsilon$. The [three short interval bound](https://github.com/amcnamara/research-complexity/blob/7fdcc85d38c78b96205fdda09ef84de84aaecdd6/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-rare-vertical/proof.md) still applies if even the third length is $o(h)$ under the same frequency constraint. The positive gain here uses a fixed positive fraction on the special triples.
