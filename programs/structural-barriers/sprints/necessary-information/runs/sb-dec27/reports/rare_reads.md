# The value of an occasional extra read

**Candidate for [reuse](../../../../../OBLIGATIONS.md).** In the actual-word problem with three horizontal slopes, allow a third short vertical read with probability at most $`1/1000`$ in the limit. The optimal limiting report rate is
```math
 2^{-3000/3499}=0.5519510282\ldots\lt0.55199 .
```
The upper bound uses at most two short horizontal reads. The lower bound allows any fixed number of short horizontal reads, and even full access after the vertical allowance has been spent. This improves the [earlier three-read upper bound](https://github.com/amcnamara/research-complexity/blob/aec596f3a3c602438d35ee9b69e6816ac5f9db4c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-beat-planes/proof.md). The change to the lists is small but useful. Apply the strip exclusion to the **entire** enlarged layer list. At a full intersection the resulting storage saving exactly matches the information bound.

## Claim

Keep the [read threshold model](https://github.com/amcnamara/research-complexity/blob/d8ea80fc5d8c2420f69de3b2905331350caacb91/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/read_threshold.md) with any fixed $`r\ge3`$ distinct horizontal slopes. As primes $D$ grow, there are $`h=D^3`$ rows $`(x,y,z)`$ over $`\mathbb F_D`$, each carrying an arbitrary letter from $`[h]`$. A supplier sends $h$ bits before demand. The observer knows the request and a binary table on letters. Short reads are adaptive contiguous intervals of at most $`o(h)`$ bits each. The reader sees only the request, its letters, the public tape and a fixed $q$-bit report including control. Descriptions and local work are free. For each fixed word, table and request require probability at least $2/3$ over independent public coins of at most $`o(D)`$ wrong answers jointly on a line and none on a singleton. Lines are the verticals and the specified directions inside horizontal layers.

Allow a fixed number of short reads on a horizontal. On a vertical, call access beyond $`r-1`$ short reads **long**. The choice to go further may depend on prior replies. Let $`\theta_D`$ be its probability over independent uniform word, table, vertical and the public tape. No restriction on singleton access is needed for the bound. Write
```math
 t=\frac{r-2}{3(r-1)},\quad C_r=1+t,\quad x_0=\frac1{3(1-t)} .
```
For $`0\le\theta\le1`$, if $`\limsup\theta_D\le\theta`$, then
```math
 \liminf q/h\ge 2^{-1/(C_r-\theta/r)} .\qquad (1)
```
Equality is attained for $`0\le\theta\le x_0(t/r)^r`$, and for $`r=3`$ throughout $`0\le\theta\le1/1000`$. The construction bounds long access for **each** fixed word, table and vertical by $`\theta+o(1)`$. It uses at most $r$ reads of length $`O_r(D^2)`$, two on horizontals and singletons, and zero allowed mistakes on success. The stated intervals are sufficient ranges for equality. The largest such range is open.

## Lower bound

Use the [short and long trial split](https://github.com/amcnamara/research-complexity/blob/fa2b638cbcfa1cbcae3a4e4e617cf35334f7dcf4/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-strip-reads/result.md) in the [read threshold proof](read_threshold.md). Here are the two changes and the resulting inequality.

First, give a successful unmarked short vertical credit one, a long one credit $`1-1/r`$. To justify this on the actual word, fix the tape, word and vertical and let $`s,l`$ be the respective uniform-table probabilities of successful short and long runs. Group short tables by ordered windows and report. Group long tables by report alone with a separate flag. The combined class count is at most $`((h+1)^{r-1}+1)2^q`$. Short replay rejects on departure, including a decision to go long. For long trials replay can use the full message.

For a fixed upper rate $`R\lt1`$, the same constant-column argument gives lists of density $`d=R+o(1)`$ with $`o(D)`$ marks per line. In detail use the parent trial count with $`K=\lfloor\sqrt{D/(b+1)}\rfloor`$ for $b$ allowed errors. For each kind separately set the other kind's success to zero. If its success mass is at least $`1/K`$, the chance of finding an adequate trial tends to one uniformly. Prefer an adequate short trial. For $`s\ge1/K`$ this gives credit at least $`1-o(1)`$ on average over trials and positions. For $`s\lt1/K`$ and $`l\ge1/K`$ it gives at least $`1-1/r-o(1)`$. If both are small the lost mass is negligible. In all cases the bound is at least $`s+(1-1/r)l-o(1)`$. Thus mean credit is at least $`2/3-\theta_D/r-o(1)`$. The trace still costs $`o(h)`$ bits.

Second, assign a slope only to short verticals. For a counted long vertical and $`j\ge2`$ counted horizontals use all $`j+1`$ lists with weight $`w=2-1/j`$, **including $j=r$**. Indeed the product estimate (2) of the parent works through $r$ factors. After fixing one line the other $`r-1`$ indicators use at most $`(r-1)c`$ windows per point for horizontal cap $c$, enlarged if necessary to at least $`r-1`$. Each remaining window occurs in at most $`\delta D`$ such products after the frequent windows of the layer are exposed. This uses bijectivity of every other offset along the fixed line. The long vertical indicator is an arbitrary message function constant across heights. Its squared prediction change on revealing a uniform layer is still at most $`1/T`$ on average. Thus conditional Hölder in (3) of the parent gives exponents $`1-1/j`$ on the vertical and $`1/j`$ on each horizontal. Their sum is $w$.

Use the original selection elsewhere. With $v$ now vertical credit and $f$ the indicator of an unassigned short vertical, the point charge is still
```math
 j+(r-1)v\le 1+(r-1)(w+f).
```
For a long vertical with all $r$ horizontals there is equality with $`w=2-1/r`$. Other long rows only reduce the credit required. The exceptional mean of $f$ is still negligible. The parent information argument applies since the weights stay at most two and the product estimate controls the test-letter mean of joint membership to power $`1/w`$. Bias after revealing the trace and sampled contents costs $`o(h)`$ in total. Consequently
```math
 C_r-\theta_D/r-o(1)
 \le h^{-1}\mathbb E\sum w
 \le (1+o(1))/\log_2(1/d).
```
Apply this on any subsequence with $`q/h\le R`$ for fixed positive $R$ strictly below the proposed bound, to get a contradiction.

## Matching the credit

Use two public choices A and B as in the strip construction. Set
```math
 b_0=t-\theta/r,\qquad x_*=\frac{1/3+\theta/r}{1-b_0},
 \qquad c_*=\theta/x_*,\qquad a=b_0+c_*/r .
```
In the stated equality ranges $`0\lt b_0\le t\le a\lt1`$ and $`x_0\le x_*\lt1`$. Then
```math
 x_*(1-a)=(1-x_*)(1-b_0)(r-1)/r=1/3,
 \qquad 1+a-c_*/r=1+b_0=C_r-\theta/r . \qquad (2)
```

Put $`\lambda=D^{-1/4}`$. With probability $`x_*`$ choose A, serving all horizontals and all verticals belonging to at least one selected strip. A strip fixes the offset of one slope at all heights. We arrange that the mean fraction covered is $`a+\lambda+O_r(1/D)`$ and the mean fraction covered by all $r$ slopes is $`c_*+O_r(1/D)`$, with uniform marginals and deviations exceeding $`\lambda/2`$ from these targets of probability $`O_r(D^{-1/2})`$. Otherwise choose B, using all mixed planes of one uniform slope and $`\lceil(b_0+\lambda)D\rceil`$ uniform distinct horizontal layers. Both choices serve singletons. Thus (2) gives every direction slack of order $`\lambda`$. Long reads occur only in A at full intersections, with probability at most $`x_*c_*+o(1)=\theta+o(1)`$.

### Obtaining the two fractions

In the general range select the strips independently with a probability per direction. Require the product of the nonselection probabilities to be $`1-a-\lambda`$. The product of the selection probabilities can vary continuously from zero to $`(1-(1-a-\lambda)^{1/r})^r`$. For instance, interpolate the negative logarithms of the nonselection probabilities from all mass in one direction to an equal split. The upper endpoint is at least $`(t/r)^r\ge c_*`$ by the union bound. Choose the product $`c_*`$. Both empirical fractions have variance $`O_r(1/D)`$ since only points sharing a strip can be dependent. Chebyshev gives the required tail.

For three slopes and $`\theta\le1/1000`$, $`c_*\le1/400`$ since $`x_0=2/5`$. Take the smaller solution of
```math
 3p(1-p)=a+\lambda-c_*.
```
Eventually $`0.058\lt p\lt0.061`$, by $`1/6-1/400\le a-c_*\le1/6`$. Rescale the three offsets so their sum is zero. This is possible since any two form a basis and the dependence has no zero coefficient. Start with all three selecting $`[-M,M]`$, $`M=\lfloor pD/2\rfloor`$. Any two offsets are independent uniform at a random point. Initially the full fraction is
```math
 (3M^2+3M+1)/D^2=3p^2/4+O(1/D)\gt1/400
```
for large $D$. Shift the third interval one step at a time through displacement $`3M+1`$. At that displacement there are no full points, since $`6M+1\lt D`$. At most $`2(2M+1)`$ full points change at a step. Thus some displacement gives full fraction $`c_*+O(1/D)`$. Inclusion–exclusion gives union fraction $`3p(1-p)+c_*+O(1/D)`$. A uniform translation of the base makes these marginals the same at every fixed point.

### The list change

Write $`L=1/(1+b_0+3\lambda)`$, $`d_*=2^{-L}`$, $`s_*=d_*^{1/r}`$, $`J=L/r`$. Use independent public candidates with the following requirements in A.

1. Each selected strip permits each letter independently with probability $`s_*`$. Require permission on all its actual letters. Charge $`D^2J`$ bits before rounding and overhead.
2. At each height draw nested sets $`A_0\subseteq A_1`$ with letter inclusion probabilities $`d_*`$ and $`d_*/s_*`$, independently by letter. Require $`A_0`$ away from full intersections and $`A_1`$ at full intersections. If the actual full fraction is $`c_D`$, charge $`D^2(L-c_DJ)`$ per layer. Repeated letters have nested requirements. A horizontal in its own selected strip uses **the intersection of $`A_1`$ with that strip's permission set**. Its ordinary density is exactly $`d_*`$. Every other horizontal uses $`A_0`$. A full intersection can use $`A_1`$ in every horizontal direction.
3. At a vertical in $k$ strips use the common permitted alphabet and a fresh independent inclusion test there with probability $`d_*/s_*^k`$. This is at most one, with equality at $`k=r`$. Require coverage of the actual letters, charging $`D(L-kJ)`$. Put the vertical index in its first incident strip field and read all incident fields.

Every strip meets $D$ verticals, so the strip charges cancel the vertical discounts. For actual union fraction $`a_D`$, normalized cost in A is $`(1+a_D-c_D/r)L`$ before overhead. In B use lists of density $`d_*`$ covering each selected plane or layer, costing $`(1+b_0+\lambda+O(1/D))L`$ in total after normalization. On the good geometry event both costs are at most $`(1+b_0+2\lambda)L`$ for large $D$. Default on bad geometry. Fields have fixed boundaries on the public tape. Each read is $`O_r(D^2)`$ bits.

For charge $u$ take the first success among $`2^{\lceil u+3\log_2 h\rceil}`$ candidates. The conditional success probability per candidate is at least $`2^{-u}`$ by the requirements above. Search failure is at most $`\exp(-h^3)`$ per field. Normalized overhead $`O_r(\log h/D)`$ fits the slack. Pad storage to $h$ bits. On success each chosen candidate has its original law conditioned on the requirements. Outside forced letters the horizontal list indicators are independent across letters, with mean $`d_*`$. At most $`2D^2`$ letters are affected per line. The vertical alphabet has at most $`s_*^k h+(r+1)D^2`$ letters except with probability $`\exp(-2D)`$ by Hoeffding, allowing $`rD^2`$ forced entries. Condition on these choices before searching for vertical indices. At most $D$ further letters are forced. The same deviation $`D^2`$ gives cap $`l=\lceil d_*h+(r+4)D^2\rceil`$ for all lists including B by a union bound, except with probability $`o(\lambda)`$.

Use a served horizontal for a singleton. Send a table extending the answers on the chosen list, defaulting on overflow or an unserved line. A common family with $`q=l+\lceil\log_2(1+h\ln3)\rceil`$ index bits exists by the random-table bound $`3^h\exp(-2^{q-l})\lt1`$. The reader looks up the addressed letters. Failures and arbitrarily accurate finite approximations of public probabilities fit the coverage slack. Taking limits gives (1) with equality.

## Controls and remaining question

[Exact checks](rare_reads.py) test 558 general lotteries, 12,834 point charges, 1,001 three-slope lotteries and 834 shifted masks. At $`6M+1=D`$ the last shift leaves a single corner, so the strict no-wrap inequality matters. The rate comparison at $`\theta=1/1000`$ is by integer powers. [Lean](RareReads.lean) checks six scalar steps including the two miss probabilities, long credit and storage cancellation. The conditional information argument, geometry and coding are hand deductions. This builds on the cited candidate results. Independent review and priority remain open.

The trace argument alone gives no matching construction for arbitrary long-read frequency. The next question is which full-intersection densities a mask can realize at a given union density. No class implication follows.
