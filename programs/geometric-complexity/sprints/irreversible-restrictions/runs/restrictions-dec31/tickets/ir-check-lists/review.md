# Which comparison savings survive correction?

**CHECK · [signed](../../../../../../OBLIGATIONS.md) · confirmed in the assigned scope.** One fixed sublist makes $`\Omega(m^2/\log_2 m)`$ physical comparisons linear before correction. The scalar identity and the sufficient repair test hold. At the proposed strict records almost all of that saving would have to be spent again. A prefix can make downstream correction alone cost almost the entire smaller minimum. **The unrestricted rates for both costs remain open.**

I checked [ir-minority](../ir-minority/result.md) at `8be8fb880225435466488cd68ab1913381ec0090`, specifically [mixture](../ir-minority/mixture.md) and the zero and unit vector case of [erase](../ir-minority/erase.md). This verdict excludes other constructions in that directory and priority. Before the statement-only freeze I had reviewed strict bypass and zero pins and seen the program, brief and opening register and disagreement summaries. I had no proof of this claim. My tests included removal by unique coverage, signed reconvergence and the three pairwise intersecting strict sets on three probes with no common member.

## 1. The same child and one simultaneous count

Write $`D_m=m(m+1)/2`$. Divide every wire at price $`tw`$ by $t$ and send $`t\to+\infty`$. Finite affine combinations lose their biases and maxima commute with this limit. A uniform absolute error on all real prices vanishes after division. The resulting homogeneous graph computes the support $`h_m`$ of the binary singles and distinct pair products hull. Its $M$ binary maxima are physical gates shared by all consumers.

Take $`k=\lceil2\log_2(m+1)\rceil`$, $`n=m-k`$, $`p=\lfloor n/2\rfloor`$ and $`N=p+1`$ for large $m$. In the score $`-(a\cdot x-U)^2`$ every retained word has a winning completion since $`pm\lt 2^k`$. The remaining $`n-p`$ retained bits $y$ are free. Projecting the maximizers gives the whole child hull. In any retained direction $u$ extended by zero, a sufficiently small positive step from an exposing price keeps the losing words out, by finiteness. The right derivative is therefore $`h_n(u)`$. Computing it gate by gate keeps the winning derivative at a strict gate and the maximum of both derivatives at a tie. The center fixes this graph for **all** $u$ even though the permissible step can depend on $u$. At the origin every gate ties and the same claim follows by projection.

Write $`H(v)=[v]_+`$. Expanding each maximum as its second input plus the hinge on the difference gives raw gaps $`g=B_0w+A H(g)`$, with strictly lower triangular $A$. All linear bypasses are included. If $`B_0 w=0`$, all gaps vanish at both $w$ and $`-w`$, hence the support has zero width in that direction. Comparing the zero word, singletons and doubletons gives $`w=0`$.

Let $`E_a`$ span the face's normal cone. Exclude the kernels of all formally resolved rows nonzero on this span. For a compatible binary choice $s$, the linear gap map $`L_s=(I-A\mathrm{diag}(s))^{-1}B_0`$ agrees at the chosen center by induction. Any tied row there vanishes on the span by genericity. Thus for $`v\in E_a`$,

```math
 B_0v=\sum_{i\ {\rm strict}}(e_i-s_i A_{:i})(L_s v)_i .
```

This rederives [weighted (4)](../ir-restrict/weighted.md#3-from-one-physical-graph-to-a-matrix) at `3016b1d64cdf9fea2d0de844fb994892b43bacc4`. Each touched label gives at most two columns across the entire list. For each $`y_l`$, the price of $`(a\cdot x-U)y_l`$ lies in $`E_a`$ since it vanishes on the winners and can perturb the center slightly in both signs. Differences across affinely spanning weights span every mixed pair $`x_i y_l`$. Injectivity now gives $`2T\ge p(n-p)`$ for the number $T$ of labels ever strict.

**Independent count.** At each stage delete a probe losing the fewest currently covered labels. With $j$ probes left the sum of the possible losses is exactly the current number hit once. If $`Q_*`$ is the largest such count along this chain, the chosen loss is at most $`Q_*/j`$. Telescoping all the way to the empty list gives

```math
 T\le Q_*\sum_{j=1}^N\frac1j\le Q_*(1+\ln N).
```

Take the best stage, with one on each selected probe and the balance at the base. This proves the required order for a **single** choice. There is no addition of savings from incompatible child graphs. The harmonic guarantee is known, as detailed below.

## 2. Mixing and paying for the difference

Use a star for the all-tied base, distinct from the zero-weight register probe. Let $B$ be $`B_0`$ restricted to retained directions. In execution $j$ let $`t_{ij}`$ indicate strictness and $`s_{ij}`$ indicate strict positivity, both zero at a tie. The exact gaps and hinge replacements are

```math
 g^j=Bu+A x^j,\qquad
 x_i^j=(1-t_{ij})H(g_i^j)+s_{ij}g_i^j,\qquad bu+cx^j=h_n(u).
```

Take bars with any fixed real weights $`\lambda_j`$ summing to one, including the base. Put $`t_i=\sum_j\lambda_j t_{ij}`$ and $`s_i=\sum_j\lambda_j s_{ij}`$. On the current gap use $`\phi_i(v)=(1-t_i)H(v)+s_i v`$. The second input passes with coefficient one. The formal operation is linear exactly at $`t_i=1`$, counted by $Q$. There may be further degeneracies on realized inputs. Opposite strict slots with two unit coefficients give $`v-H(v)`$, costing one maximum. Reversing slots preserves the operation.

**Adverse computation.** Near the square centers let $`z=w_y-w_{z_0}`$ for a free single $y$ and the low register bit $`z_0`$. The term $`H(r)-r`$ with $`r=H(z)`$ vanishes identically. Both gates are positive at each center. With two unit probes and base coefficient $`-1`$ each acts as $`v\mapsto 2v-H(v)`$. At $`u_y=-1`$ they give $`-2`$ and $`-4`$ respectively, making the term $`-2`$. Adding this term to any exact graph gives two equivalent parents whose mixed answers disagree. At least one fails. This rules out automatic correctness by mixing individually correct executions.

For $`V_s(v)=H(v)-sv`$, subtract the proposed value from the weighted exact execution. The local defect is

```math
 e_i=\bar x_i-\phi_i(\bar g_i)
 =\sum_j\lambda_j H(g_i^j)-H(\bar g_i)
 +\sum_{j:\ t_{ij}=1}\lambda_j
 \big(V_{s_{ij}}(\bar g_i)-V_{s_{ij}}(g_i^j)\big).
```

At unit weights this gives [mixture (1)](../ir-minority/mixture.md#1-the-proposed-graph-and-all-exceptions). The bar on the gap refers to $`Bu+A\bar x`$. In a partly repaired computation write $`\hat g=Bu+A\hat x`$ and $`\hat x_i=\phi_i(\hat g_i)+d_i`$. Use the secant $`\eta_i`$ of $H$ between $`\bar g_i`$ and $`\hat g_i`$, choosing zero at equality. For $`l_i=s_i+(1-t_i)\eta_i`$ and $`\Delta=\bar x-\hat x`$, subtraction gives $`\Delta=\mathrm{diag}(l)A\Delta+e-d`$. Compute one backward weight per label by $`v_j=c_j+\sum_{i\gt j}v_i l_i A_{ij}`$. Interchanging the two finite sums cancels every internal discrepancy and proves

```math
 h_n(u)-(bu+c\hat x)=c\Delta=\sum_i v_i(e_i-d_i)
 =c(I-\mathrm{diag}(l)A)^{-1}(e-d).
```

The inverse exists by strict triangularity. This confirms [mixture (3)](../ir-minority/mixture.md#2-only-the-scalar-has-to-match) with arbitrary signed paths and ties. The secants and backward weights are pointwise proof quantities. No evaluation-dependent division is free.

One sufficient repair generates each $`e_i`$ linearly from $u$, already corrected earlier outputs, the paid $`H(\bar g_i)`$ when $`t_i\ne1`$, and shared helper wires available by then. Induction gives $`\bar x`$. Alternatively supply just the displayed scalar discrepancy from available wires. In both tests count all extra physical comparisons once, including those used for $d$ and all helpers, giving at most $`M-Q+R`$. Neither the exact executions nor their internal signals are free inputs.

### The sufficient block test

Restrict now to unit sublists. At gate $i$ let $`O_i`$ be strict probes and $`D_i`$ those whose gap differs as a function from the base gap. Flag every distinct pair with one member in $`D_i`$ and the other in $`D_i\cup O_i`$. If no flagged pair occurs, either all selected gaps agree with the base or just one selected probe belongs to $`D_i\cup O_i`$. In the latter case all other selected contributions cancel the base coefficient, leaving that probe's actual gap and output. Either way $`e_i=0`$. The unit restriction matters for this cancellation.

For a block $C$ take the union $`P_C`$ of its flags. Assume an explicit cost $`r_C`$ suffices for each sublist to supply the block's corrections or desired values, with causal access to paid signals. Full separate replay of the needed ancestors is a valid expensive fallback. Buy that computation only on the occurrence of a flagged pair. Induction through the physical ordering works even if blocks interleave, provided the helpers obey this ordering too.

Bin the positive multiplicities into $`[a,2a)`$ for dyadic $a$. Some bin has $`L\ge T/(1+\lfloor\log_2 N\rfloor)`$ gates. Select independently with probability $`\rho=1/(4a)`$. For a multiplicity $d$ in the bin the probability of exactly one hit is $`d\rho(1-\rho)^{d-1}\ge d\rho(1-d\rho)\ge1/8`$. The pair union bound and linearity of expectation give some fixed graph of size $`M'`$ with

```math
 M-M'\ge L/8-\sum_C r_C\min\{1,|P_C|/(16a^2)\}.
```

Thus $`\sum_C r_C|P_C|\le a^2 L`$ suffices for net saving $`L/16`$, as in [mixture (4) and (5)](../ir-minority/mixture.md#4-charge-only-changes-that-interact). The pair test covers potential interactions of every order. Passing isolated two-probe scalar tests would be weaker.

## 3. Strict records

For $`f(m)=m^3/\log_2^2(2m)`$, let $`M=G(m)`$ at a strict record low of $`G/f`$. Every correct construction of the stated cost satisfies

```math
 M-Q+R\ge G(n)\gt M f(n)/f(m),\qquad
 R\gt Q-M(1-f(n)/f(m))\ge Q-3kM/m.
```

Indeed the log ratio gives $`f(n)/f(m)\ge (1-k/m)^3`$. The strict inequality compares two distinct lengths. Only along records tending to zero is the last subtrahend here $`o(m^2/\log_2 m)`$ by this argument. For the large sublist this gives $`R\ge(1-o(1))Q`$, a lower bound with no upper estimate. It also forces expected repair cost at least $`L/8-o(L)`$ for the bin above. Such records would defeat every qualifying block certificate.

Conversely a qualifying certificate on one such list at each sufficiently large putative record would rule out a sequence tending to zero and give $`G=\Omega(f)`$. For cubic, the same comparison at cubic records would work with $`L=\Omega(m^2\log m)`$. At records for $`m^A`$ the loss target is at most $`AkM/m`$ for each fixed $`A\ge4`$. A polynomial list touching a constant fraction of $M$ with that repair guarantee would give at least order $`M/\log m`$, enough for each such exponent. One bin of order $M$ with this guarantee at all large minima would yield fixed fractional loss. Neither the requisite repair bound nor that stronger exposure is supplied.

## 4. The prefix for centers chosen after construction

I checked the implementation in [erase, Sections 2–4](../ir-minority/erase.md#2-preparing-the-prefix). There are $`N=p+1`$ probes numbered from zero, besides the base. Let $z$ be the low register bit and use auxiliary prices only for

```math
 \beta=-w_z,\qquad \alpha=\tfrac12\sum_{i=1}^p i w_{x_i z},\qquad
 h_j=[\beta-2|\alpha-j\beta|]_+ .
```

These readings have disjoint positive regions even for arbitrary real prices. At square $j$ only its own reading is positive, equal to one. The same activity pattern persists nearby. For unit $i$ the winner equations substitute $`z=x_i`$ and all higher bits zero. The origin wins, so the restricted polynomial is zero. Singleton and doubleton evaluations force the only potentially nonzero retained coefficients to be

```math
 w_{x_i}=\beta-w_{x_i z},\qquad w_{x_i l}=-w_{l z}\quad(l\ne x_i\text{ retained}).
```

For the zero weight every retained coefficient vanishes. Sum the right sides into a retained vector $`\pi`$, each clipped to $`[-4h_i,4h_i]`$. Near the corresponding square the active interval passes them by strict slack and every inactive interval contributes zero, including for pairs with two sources. Thus $`\pi=w_{\rm ret}`$ on all the stated relative neighborhoods. No center was used to tune a coefficient.

Set $`X=w_{\rm ret}-\pi`$, $`H_0=\max_i|X_i|`$ and

```math
 d_j=H_0-[H_0-h_j]_+,\quad
 Z=\left|H_0-\sum_j d_j\right|+\sum_j|d_j|,\quad
 C=(N+2)H_0-(N+1)Z-\epsilon E .
```

Pass all auxiliary coordinates and send $`\pi_i+\min([X_i]_+,C)-\min([-X_i]_+,C)`$ for each retained coordinate. Before mixing at most one reading $`d_j`$ is positive and each lies in $`[0,H_0]`$. Hence $`Z=H_0`$. Omitting the guard term already gives a global identity prefix satisfying the question. The pinned construction also makes a genuine price change. Its guard uses

```math
 f_i=w_i+\sum_{l\ne i}[w_{il}]_+,\qquad
 D=[-\max_{i\ {\rm retained}} f_i-|\beta|/16]_+,\qquad
 E=[D-H_0/4]_+,\qquad 0\lt\epsilon\lt 1/(2m).
```

For $`D=0`$ prices are unchanged. Otherwise every altered coefficient changes by at most $`\epsilon D`$, since clipping trims at most $`\epsilon E`$ and a negative cap makes both minima equal with $`H_0\lt\epsilon E`$. Each retained bit's gain from turning on is bounded above by its field, which stays at most $`-D+m\epsilon D\lt0`$. Winners have every retained bit off before and after, so their scores are preserved. Lower every retained single by $`1/2`$ at the zero square to see $`E\gt0`$ and actual trimming.

A direct budget is $`6D_n+2pn+4N+nm+2`$ maxima. This counts two per interval, two per clipping, $`2D_n-1`$ for the norm, $N$ for readings, $`N+1`$ for absolute values in $Z$, $`n(m-1)+(n-1)+3`$ for the guard, and four per retained output. Shared field hinges can only reduce this. Each center has $`X=0`$ and every retained label can win while on, so $`f_i\ge0`$ there. Thus $`D=E=C=0`$ and the supplied graph receives the original center.

### Stressing the signed coefficients

On a child direction every auxiliary-only signal is zero by homogeneity, including the centering vector. Norm comparisons, both positive parts and both minima at each output, the absolute values in $Z$ and the final hinge in $E$ were all tied at every probe. Earlier guard choices may change, but the mixed value of $E$ remains nonnegative. The subtracted hinge in $`d_j`$ was strictly off just at probe $j$. Thus the mixed computation has $`H_0=\|u\|_\infty`$ and

```math
 d_j=\lambda_j H_0,\quad H_0-\sum_j d_j=\lambda_* H_0,\quad
 Z=(1+2V_-)H_0,\quad C=(1-2(N+1)V_-)H_0-\epsilon E,
```

where $`V_-`$ is total negative mass in absolute value including the base. This uses the same coefficients at every gate.

**Sharper exclusion test.** Suppose no single probe is strict at every formally linearized label. For each probe $j$ a strict set of weight one omits it. With $`P=\sum_{j\ne *}[\lambda_j]_+`$, this gives $`P-[\lambda_j]_+\ge1`$ for each probe. Summing yields

```math
 N\le(N-1)P\le(N-1)(1+V_-),\qquad (N-1)V_-\ge1.
```

The cap is nonpositive, so every coordinate supplied to the old graph vanishes, simultaneously for all $u$. This proof allows arbitrary negative coefficients. Every ordinary sublist of size at least two also has $`V_-\ge1`$. If there is a common probe, ordinary deletion there already saves at least $Q$ under the stated accounting. The two conclusions need not be exclusive.

Equality in the mass bound is attainable. Use $`1/(N-1)`$ on every probe and $`-1/(N-1)`$ on the base, with strict sets all complements of singletons. For $`N=3`$ these are exactly my three pairs. To realize the sets as physical gates, take $`r_i`$ to be minus the price score of the word with only $`x_i`$ on and the register zero. Take $`r_0`$ from the word with all $x$ on, $`U=1`$ and all $y$ off, again negating the score. Each row is positive at just its own center and zero at every other, by membership in the winning faces. For a desired set $S$ use the inner hinge of $`H(-H(\sum_{j\in S} r_j))`$. This entire term is identically zero on parent prices and can be added to the supplied graph. The construction survives the allowed perturbations.

### What frozen taps can recover

Let $`B'`$ count prefix maxima and $`Q_{\rm pre}`$ the linearized ones there. When the suffix inputs vanish, induction makes every suffix tap zero, including both slots of each maximum. Replace them all by zero. What remains is a graph on the raw child with at most $`B'-Q_{\rm pre}+R`$ maxima, even if the new graph uses every remaining tap and replaces the final scalar. Homogenize again if necessary. Hence

```math
 R\ge G(n)-(B'-Q_{\rm pre})\ge G(n)-O(m^2).
```

The [reviewed face bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` gives $`B'=o(G(m))`$. Starting with a minimum at the stated records therefore forces $`R\ge(1-o(1))G(m)`$ in this case. The prefixed graph need not be minimal. Its overhead can exceed the desired net saving.

Internally one can replace the cap by the computed norm to restore the raw child input for free. The mixed suffix still owes its own corrections. Redesign can simply drop the prefix and use a single exact derivative or the base. The first missing step is an upper bound on **joint internal** corrections at genuine minima after allowing these local changes. A useful next test is to charge one helper only for residual changes left after restoring any common upstream input, then compare its cost with the block threshold on one spanning list.

The separate lift cost $V$ minimizes the combined number of inequalities for arbitrary real lifts of $Y$ and $`C_m+Y`$ with nonempty polytope $Y$, free equations and unrestricted fibers. The proof uses a common ordered computation and its physical wires. Exposing faces in two lifts supplies neither those wires nor a rule for signed mixing of feasible fibers at that row cost. No new bound on $V$ follows. The earlier $`\Omega(D_m\log D_m)`$ counting baseline stands for both models. There is no complexity-class conclusion.

## Attribution and verification

* Treat each probe as a set of physical labels. The dyadic thinning in the parent is an instance of Demaine, Feige, Hajiaghayi and Salavatipour, [Section 4.1, Theorem 4.1](https://erikdemaine.org/papers/UniqueCoverage_SICOMP/paper.pdf#page=15). Taking all probes as the initial cover removes the budgeted selection step. After checkpointing the alternative argument I found its harmonic guarantee and deletion rule in Cervenjak, Gan, Umboh and Wirth, [Algorithm 1 and Theorem 4.1, preprint](https://arxiv.org/pdf/2407.09368#page=11), [proceedings](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.APPROX/RANDOM.2024.25). Both count exact single coverage. Neither prices the resulting errors in a shared real graph.
* The backward sum extends the algebra of [signed sensitivities (7)](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/uniform-cost/sensitivities.md) at `4448b49025b64b90868e8493df51e546f64e0346`. Compare Shrikumar, Greenside and Kundaje, [Sections 3.2 and 3.5.2](https://proceedings.mlr.press/v70/shrikumar17a/shrikumar17a.pdf#page=4), on finite differences and backward multipliers. Here each node has a residual source and a signed rescaling. A pointwise attribution does not furnish a fixed graph computing the correction for every input.
* Golovnev, Hirsch, Knop and Kulikov, [ECCC Theorem 2](https://eccc.weizmann.ac.il/report/2016/119/download/#page=8) and [MFCS Definition 4 and Theorem 5](https://drops.dagstuhl.de/storage/00lipics/lipics-vol058-mfcs2016/LIPIcs.MFCS.2016.46/LIPIcs.MFCS.2016.46.pdf#page=8), allow substituted variables to depend on untouched ones. Stability lets a disjoint Boolean block isolate a designated input up to negation by fixing positions outside a small set. Here the register constrains words while the circuit takes real singles and pair prices. There is no such decomposition of the price inputs. The shared lesson is to debit the complete repair.
* On 31 December 2026 I compared the program index and original evidence with vector and title searches on unique coverage and gate elimination, then checked primary statements. Both reference and citation directions were sampled for `10.1137/060656048`, `2407.09368`, `1704.02685` and the MFCS record. Local S2AG CS v2 of 10 November 2026 starts citing years at 2020. The arXiv snapshot ran through 29 December, Crossref links through July 2026. The APPROX/RANDOM and JCSS DOIs did not resolve locally, and older outgoing edges and separate proceedings copies are incomplete. Priority remains open.

I matched all 15 pinned file hashes. I replayed the parent's Mixture and Erase files on matching bytes. The Python results included 1,500 signed graphs, 343 signed combinations and 19 changes in 96 parent trials for the signed cap. The two Lean files passed. These replays are distinct from the following independent checks.

[Check.lean](Check.lean) proves the negative mass inequality from the missing-probe witnesses and the scalar sum from the residual and backward recurrences. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports only `propext`, `Classical.choice` and `Quot.sound` for both proofs and the replayed parent lemmas. Graph normalization, causal construction, centering, support preservation, counting and the asymptotic implications are hand proofs.

[stress.py](stress.py) tests nested and opposite slots, 502 sublists on systems with equal exact-hit counts across all nonempty sublists, and 3,891 weight vectors. Of these, 1,677 permit no common probe when all weight-one sets are used and four attain equality in the mass bound. A direct two-slot evaluator checks 72 prefix executions with exact rational arithmetic, including near-square perturbations, the three-pair test and signed weights exceeding $`10^{34}`$ in magnitude. It checks centering, the physical budget, strict sets and zero inputs to the supplied graph. These are finite examples, with no minimality claim.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-check-lists
python3 -B "$d/stress.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Check.lean")
node graph/github_math.cjs "$d/review.md"
```
