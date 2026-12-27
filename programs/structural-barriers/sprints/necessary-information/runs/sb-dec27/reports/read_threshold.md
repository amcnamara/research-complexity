# How many short reads beat the plane rate?

**Candidate for [reuse](../../../../../OBLIGATIONS.md).** For every fixed number $`r\ge3`$ of horizontal slopes, the first common interval budget that permits a strict improvement over one interval is **exactly $r$**. In fact the obstruction only needs a cap of $`r-1`$ on vertical reads and any fixed cap on horizontal reads. The improving construction uses just two horizontal reads. This concerns the actual addressed letters.

The starting points are the [two-read proof for three slopes](https://github.com/amcnamara/research-complexity/blob/58a3d9a33dfbd0d4716cd04989d3e20efa9eab36/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-strip-reads/proof.md) and the [three-strip construction](https://github.com/amcnamara/research-complexity/blob/aec596f3a3c602438d35ee9b69e6816ac5f9db4c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-beat-planes/proof.md). The new steps are to predict products of the remaining horizontal indicators, use a charge depending on how many slopes succeeded, and obtain enough full intersections by independent selection of strips. The improvement can be very small as $r$ increases.

## Model

For growing primes $D$ put $`h=D^3`$. Assign any word with letters in $`[h]`$ to the rows $`(v,z)=(x,y,z)\in\mathbb F_D^3`$. Requests are singletons, vertical lines and lines of the $r$ distinct specified slopes inside each horizontal layer. A supplier encodes the word into $h$ bits before demand. The observer sees the request and any binary table on letters. It can read short contiguous intervals of the supplier bits, choosing each address with the table, request, public tape and previous replies. Each interval has length at most $`u=o(h)`$. The reader gets only the request, addressed letters, public tape and a fixed $q$-bit report including control. Local work and descriptions are free. For every fixed input and request, independent public coins must give probability at least $2/3$ of at most $`b=o(D)`$ wrong answers jointly on a line, zero on a singleton.

Put
```math
 C_r=\frac{4r-5}{3(r-1)},\qquad d_0=2^{-1/C_r}.
```
With at most $`r-1`$ reads on a vertical and any constant number on a horizontal, $`\liminf q/h\ge d_0`$. The [plane lottery](one_interval.md#attaining-the-rate-with-one-interval) attains this with one read of length $`O(D^2)`$. With $r$ reads there is a construction with $`\limsup q/h\lt d_0`$, $b=0$ and $`u=O_r(D^2)`$. Neither construction asserts attainment for every smaller imposed length cap.

## Lower bound

### Replay and conditioning

Here and below take the two-read proof at the revision above. Work on a subsequence with $`q\le Rh`$ for fixed $`0\lt R\lt1`$. Test independent uniform letters and a uniform independent table. Let $c$ be a fixed common bound on the number of reads, at least $`r-1`$. Split storage into cells of length $`s=\max(1,\lfloor u\rfloor)`$, clipping the last. Consecutive pairs including the last cell alone give windows of total length at most $2h$. Store the ordered window sequence for replay, padding with empty windows. Recompute exact addresses in order, rejecting a table at the first departure. This works for adaptive reads and for repeated windows.

For clarity, the list extraction uses $`K=\lfloor\sqrt{D/(b+1)}\rfloor`$ and $`l=\lceil Rh+8h/K\rceil`$. Given the word, public tape and line, group tables by window sequence and report. Groups below size $`2^{h-q-4h/K}`$ have total mass at most $`(h+1)^c2^{-4h/K}`$. Draw a group by sampling a uniform table. Within a retained group draw $K$ tables independently. The chance of at least $l$ constant columns is at most
```math
 \binom hl 2^l 2^{K(q-l)+4h}\le2^{-2h}.
```
On joint success the list of constant columns padded to size $l$ misses at most $`Kb=o(D)`$ positions, since every nonconstant addressed column costs an error somewhere. For lines with table success at least $`1/K`$, Jensen gives joint success on a retained group with probability at least $`(2K)^{-K}`$ before the constant-column discard. Thus $`(2K)^{2K}`$ trials suffice except with vanishing probability. Use independent auxiliary public coins for the draws, for example by taking the first group member in a random permutation for each fresh draw.

Trace one successful trial number, window sequence and missed positions per active line. Use an inactivity flag otherwise. This costs $`o(D)`$ bits per line by $`K\log K=o(D)`$ and the binomial bound on sets of $`o(D)`$ misses. The full trace costs $`o(h)`$. A line counts at its unmarked active rows, with expected fraction at least $`2/3-o(1)`$ separately in each direction. Condition on the tape including all trials and on a trace of positive probability. Each line now has an $l$-list determined by its windows, using a fixed list if inactive. Window contents may be arbitrarily dependent.

### Sampling for products

Put $`J=(r-1)c`$ and
```math
 T=\lfloor(h/s)^{1/(4J+4)}\rfloor,\quad p=T^{-2},
 \quad \delta=p^J,\qquad \epsilon=\delta^2/T^2 .
```
Expose all windows used by more than $`\epsilon D^2`$ verticals. Among remaining windows call one frequent on a strip if more than $`\delta D`$ of the strip's verticals use it. A strip fixes one offset $`y-jx`$ for a slope $j$. Assign each vertical to a slope where none of its remaining windows is frequent in its strip, if possible. Since a vertical uses fewer windows than slopes, an unassigned vertical has a window frequent in two directions. With $`N_a`$ the remaining vertical use counts per window, at most
```math
 \binom r2\sum_a (N_a/(\delta D))^2
 \le \binom r2 c\epsilon D^2/\delta^2=o(D^2)
```
verticals are unassigned. Indeed a window is frequent on at most $`N_a/(\delta D)`$ strips of each direction and two different directions fix their intersection uniquely.

Let $`B_z`$ give the windows used by more than $`\delta D`$ horizontals of layer $z$ across all slopes. In each of $T$ independent rounds reveal each window with probability $p$ independently and also $`B_Z`$ for an independent uniform layer $Z$. Denote all observations through round $t$ including the initial exposure by $`A_t`$. The expected bit cost is
```math
 O_{r,c}(s/\epsilon+hpT+sT/\delta)=o(h).
```
Use a uniform stopping index $`0\le t\lt T`$. The choices cost no information on the word given the trace.

Here are the conditional estimates needed from the sampling argument. Use $`\mathcal F_t=(A_t,C)`$ with $C$ empty or one fixed $`B_z`$. For any message function $`0\le G\le1`$, put $`G_t=\mathbb E[G\mid\mathcal F_t]`$. The sum of expected squared increments is at most one. Suppose each of $D$ functions $`F_y\in[0,1]`$ is specified by the starting information and a set $`e_y`$ of at most $J$ further windows, each window in at most $`\delta D`$ sets. Then
```math
 \mathbb E_{t,A_t,C}\frac1D\sum_y
 |\mathrm{Cov}(G,F_y\mid\mathcal F_t)|
 \le\sqrt{(1+J)/T}. \qquad (1)
```
In the next independent window sample $S$ take
```math
 W=\frac1D\sum_y \mathrm{sign}(\mathrm{Cov}(G,F_y\mid\mathcal F_t))
 F_y\,\mathbf1\{e_y\subseteq S\}/p^{|e_y|}.
```
The left side of (1) equals $`\mathbb E[(G-G_t)W]=\mathbb E[(G_{t+1}-G_t)W]`$. The first equality averages the new sample at fixed message and past. The second uses measurability at the next round. The sampling factors in each pair have mean product $`p^{-|e_y\cap e_{y'}|}`$. At most $`J\delta D^2`$ ordered pairs intersect, giving $`\mathbb E W^2\le1+J\delta p^{-J}=1+J`$. Apply Cauchy–Schwarz. Similarly with $C$ empty the expected squared change on additionally learning $`B_z`$ for a fresh uniform layer is at most $`1/T`$, since this is part of one new round.

### More than two horizontals

For a fixed test letter write $V$ for its vertical list indicator, $`H_i`$ for its horizontal indicators at a row. Bars mean conditional expectation given $`A_t`$, primes condition also on $`B_z`$. Errors below are in mean absolute value over a uniform row, stopping index and observations unless a positive part is specified. All bounds are uniform in the test letter and trace.

At assigned rows $`\overline{VH_i}=\bar V\bar H_i+o(1)`$ for the assigned slope, with error counted as zero elsewhere. Apply (1) to a horizontal indicator against the verticals assigned to its slope along the strip, zeroing all others. Sum over the fixed number of slopes.

For **any** $`2\le j\le r-1`$ distinct horizontal directions, relabel their indicators $`H_1,\ldots,H_j`$. Then
```math
 \overline{\prod_{i=1}^j H_i}'=\prod_{i=1}^j\bar H_i'+o(1). \qquad (2)
```
Fix the first line and height. Use its indicator as $G$ and the product of the other indicators at each of its $D$ points as $`F_y`$. The other lines visit each offset exactly once per other direction. After conditioning on $`B_z`$, every remaining window therefore occurs in at most $`\delta D`$ product sets, since its total number of horizontal users in that layer is at most this. Each set uses at most $`(j-1)c\le J`$ windows. Apply (1), average over first lines and heights and repeat on the shorter product, using that the first conditional mean is at most one. This proves (2) without claiming that three offsets are independent.

Conditional Hölder for the two indicators $V$ and $`\prod H_i`$ gives
```math
 \overline{V\prod H_i}'\le
 (\bar V')^{1-1/j}\left(\overline{\prod H_i}'\right)^{1/j}.
```
The vertical is the same at every height, so revealing $`B_z`$ changes its conditional mean by at most $`T^{-1/2}`$ on average. Replace $`\bar V'`$ by $`\bar V`$ and use (2). The mean positive error tends to zero by concavity of each fractional power. Average away $`B_z`$ and apply conditional Hölder to the $j$ factors. This gives
```math
 \overline{V\prod H_i}\le
 (\bar V)^{1-1/j}\prod_i(\bar H_i)^{1/j}+o(1) \qquad (3)
```
in mean positive error. One can restrict the error to any trace-selected rows and sum over the finitely many slope subsets.

### Charge

Let $j$ count horizontals at a row, $a$ indicate a counted vertical and $f$ indicate an unassigned vertical. Use the following selections from counted lists.

| Condition | Selection | Weight $w$ |
|---|---|---|
| $`a=1,j=r,f=0`$ | Vertical and assigned horizontal | $2$ |
| $`a=1,2\le j\lt r`$ | Vertical and all counted horizontals | $`2-1/j`$ |
| Other nonempty cases | One | $1$ |
| Empty | None | $0$ |

Then $`j+(r-1)a\le1+(r-1)(w+f)`$. For the second row this uses $`j-1\le(r-1)(1-1/j)`$. The sum of exponents on the right in (3) is precisely this row's weight.

Put $`d=l/h`$. At a row of positive weight let $`P(i)`$ be the conditional probability that every selected list contains letter $i$ before specifying the actual letter there. The mean positive excess of $`Z=\sum_i P(i)^{1/w}/h`$ over $d$ tends to zero. Indeed the conditional list densities are exactly $d$, and after taking the power $`1/w`$ the product bounds have exponents summing to one. Use Hölder on letters and concavity on the error.

To make explicit the bias correction, let $Q$ denote all independent randomness and $A$ the trace and revealed contents. For the actual letter law $`\alpha`$ conditioned on $`Q,A`$, the row's mutual information $I$ with storage under this conditioning is at least $`\sum_i\alpha_i\log_2(1/P(i))`$, since the true letter forces the event. Log-sum against uniform $U$ gives
```math
 I+wD_{\mathrm{KL}}(\alpha\Vert U)\ge -w\log_2 Z
 \ge w\log_2(1/d)-2(Z-d)_+/(d\ln 2).
```
The zero weight case needs only nonnegativity. Summed over rows in expectation, the divergences cost at most $`H(A\mid Q)=o(h)`$, and the mutual informations at most $`h+o(h)`$ by the chain rule and independence of the word entries before exposure. Since $`w\le2`$, we obtain
```math
 \log_2(1/d)\,\mathbb E\sum w\le h+o(h).
```
The pointwise charge and the coverage fractions give $`\mathbb E\sum w\ge (C_r-o(1))h`$. Let $`d\to R`$ to obtain the lower bound.

## Improvement at $r$ vertical reads

Set
```math
\begin{aligned}
 t&=\frac{r-2}{3(r-1)},\quad x=\frac1{3(1-t)},\quad z_0=\frac{x}{4(1-x)},\\[0pt]
 g&=\frac{(t/r)^r}{16r},\quad a=t+g,\quad b_0=t-z_0g,\quad
 y=x+\frac{xg}{2(1-t)},\\[0pt]
 e&=1/(4r),\quad s_0=1-e,\quad
 L=\frac1{1+t}+\frac{z_0g}{4},\quad d_1=2^{-L}.
\end{aligned}
```
Here $`0\lt t\lt1/3`$, $`0\lt x\lt1/2`$, $`0\lt z_0\lt1/4`$ and $`0\lt g\lt t`$, so both fractions $`a,b_0`$ and the mixing probability $y$ lie strictly between zero and one. Since $`C_r=1+t`$, we have $`d_1\lt d_0\lt 3/4\le s_0^r`$ by Bernoulli's inequality. Also $`d_1(1+e)\lt1`$.

* With probability $y$ use A. Independently select each of the $`rD`$ strips with probability $`p_0=1-(1-a)^{1/r}`$. Serve all horizontal requests and the verticals in at least one selected strip.
* Otherwise use B. Choose one slope uniformly, use all its mixed planes and $`\lceil b_0D\rceil`$ uniformly chosen layers. Serve lines contained in these planes or layers.

Both choices serve all singletons. Vertical miss probability is $`y(1-a)\lt x(1-t)=1/3`$. Horizontal miss probability is at most $`(1-y)(1-b_0)(r-1)/r\lt1/3`$. Indeed $`(1-x)(1-t)(r-1)/r=1/3`$ and the reduction in the product before multiplication by $`(r-1)/r`$ is at least $`xg/4`$. These are fixed positive margins for each fixed $r$.

In A let $`k(v)`$ count selected strips at a base point. The fractions with $`k\ge1`$ and $`k=r`$ converge in probability to $a$ and $`c_*=p_0^r`$ respectively. Each indicator can depend on only $`O_r(D)`$ other points through a common strip, giving variance $`O_r(1/D)`$ for each fraction.

Use the original strip construction with these parameters. Here are the field and size details to check its extension. A search with candidate success at least $`2^{-w}`$ takes the first success among $`2^{\lceil w+3\log_2 h\rceil}`$ independent public candidates. Failure costs at most $`\exp(-h^3)`$. Records and boundaries depend on geometry alone apart from the candidate indices. Put $`J_0=\log_2(1/s_0)`$, $`B=\log_2(1+e)`$ and let $`c_D`$ be the fraction with $`k=r`$.

1. For each selected strip exclude each letter independently with probability $e$, requiring avoidance of all letters used there. Take $`w=D^2J_0`$.
2. For each layer assign letters independently to a base set, an extension or neither with probabilities $`d_1,d_1e,1-d_1(1+e)`$. Require base membership except at full intersections, where either set suffices. Take $`w=D^2(L-c_DB)`$. Repeated letters have nested requirements. On a line in its own selected strip use the base minus its exclusions, plus the entire extension. Otherwise use the base. At a full intersection every slope has access to the extension.
3. For each served vertical use fresh public priorities on the alphabet remaining after its $`k(v)`$ exclusions. Keep each remaining letter with probability $`d_1/s_0^{k(v)}`$, requiring all letters of that vertical. Take $`w=D(L-k(v)J_0)`$. Store this index alongside its first selected strip. The observer reads all incident selected fields. Each has at most $D$ vertical indices and length $`O_r(D^2)`$.
4. In choice B use an independent list of density $`d_1`$ covering each plane or layer, with $`w=D^2L`$. Singletons in both choices use any served horizontal through them.

Strip costs cancel the negative terms of the vertical weights exactly, since each strip contains $D$ verticals. The normalized storage including rounding and search overhead converges in probability in A and deterministically in B to
```math
 (1+a)L-c_*B,\qquad (1+b_0)L .
```
Both are strictly below one. Indeed $`p_0\ge a/r`$ by a union bound and $`B\ge e`$ by concavity, so $`c_*B\ge4g`$. Expanding the first product gives less than $`1+2g`$. The second is below one since $`1/(1+t)\gt3/4`$ and $`1+t\lt2`$. Default on overflow, which is determined by the tape alone. Otherwise pad to $h$ bits.

For each fixed word, conditioning on success of a search gives the candidate law with its required entries forced. Before the vertical searches each allowed alphabet has size at most $`s_0^{k(v)}h+(r+1)D^2`$ with high probability simultaneously. The base and horizontal list caps are $`d_1h+3D^2`$ since $`d_1s_0+d_1e=d_1`$. These bounds use independent indicators across letters outside at most $`rD^2`$ forced entries for the alphabet or $`2D^2`$ for the horizontal lists. Hoeffding with deviation $`D^2`$ and a union bound over polynomially many lists suffice. Now condition on these earlier choices. The vertical searches force at most $D$ entries each and have conditional expected list sizes at most $`d_1h+(r+1)D^2+D`$ on success. The same tail estimate gives a common cap $`l_1=\lceil d_1h+(r+4)D^2\rceil`$ including choice B. Default on any local failure. All exceptional probabilities together are $`o(1)`$ uniformly in the word.

Send the index of a binary table agreeing with the given table on the list. A common family with $`q=l_1+\lceil\log_2(1+h\ln3)\rceil`$ bits of index suffices, since independent fair tables miss some partial assignment with probability at most $`3^h\exp(-2^{q-l_1})\lt1`$. The reader evaluates the indexed table. The coverage margins absorb the failures and arbitrarily accurate finite approximations of the public probabilities. This gives the strict improvement with zero allowed mistakes.

## Evidence and scope

[Finite controls](read_threshold.py) test the charge in 33,516 cases, both lottery margins and cost bounds for $`3\le r\le128`$, 628,142 offset tests and 21 conditional signed sampling identities with dependent overlapping windows. [Lean](ReadThreshold.lean) verifies the intermediate charge, both coverage changes and both storage inequalities under the indicated scalar hypotheses. The information estimates, sampling proof, asymptotics and protocol remain hand arguments. Independent review and priority are open.

For three slopes the new lower-bound input is the two-read proof, which already treats the actual word. The fresh-sample [list guarantee](list_price.md) is a distinct restriction. The larger-slope argument uses the same local construction and lower-bound method. It gives no optimum at or above $r$ reads, no uniform gain for growing $r$ and no class consequence.
