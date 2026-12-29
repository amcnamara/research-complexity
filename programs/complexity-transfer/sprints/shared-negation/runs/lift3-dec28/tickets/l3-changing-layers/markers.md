# A bank supplying negative literals must often decide the sign itself

**MERGE · restricted lower test for reuse.** The [conversion](conversion.md) allows replacing a complemented input by a signal that is correct only where the signed answer needs it. Even at this one-sided standard there is a barrier to making the signals simple. The test below applies to arbitrary common physical NOT gates, not just encodings of the old words. It is on the actual remaining promise. Its hypothesis is about which substitutions are supplied. There is **no** requirement that the circuit report them externally.

## A product of switches and extra ports inside the residual

Use the [same graph and closures](guard.md) and the [path table calculation](raw.md#a-maximal-negative-with-a-positive-release). This time take a path of **linear** length in the cubic core, leaving a linear fraction of that core outside it. The same depth-first stack proof allows this. Put one forced bit at the first endpoint and zero at the last. At each of its $`n=\Theta(P)`$ internal vertices use the full set of stars with

```math
 \text{incoming bit}+\text{outgoing bit}=y_j\pmod 2 .
```

Use the zero star alone off the path, except that at $`M=\Theta(P)`$ unused vertices one additional nonzero star is enabled by an independent marker $`z_i`$. One may choose the star to use a single edge outside the path. Leave all other incidences of the path stars free. Set $X(y,z)$ to this physical word. At fixed $z$ the raw weight and the list sizes at every vertex are independent of $y$. For fixed $y$ the map in $z$ is a genuine subcube. This requires no positive projection in $y$.

The required answer is $`\sigma(y)=\sum_j y_j\bmod 2`$. For odd parity propagate the path bits and set every off-path edge to zero. At even parity the path slopes one with all other slopes zero give the common tables as in the earlier calculation, since the right sides including the endpoint pins sum to one. Off-path ports satisfy the zero equations. Every local test of free feasibility misses a path vertex. Each observed segment with at most one endpoint pin can always be completed. The first vertex has no supported response because internal **directions** equate the incident path bits regardless of $y$. Thus $X(y,z)$ always lies in $Z$. All markers together are allowed. Only the fixed host geometry and the reviewed local functions enter this installation.

## Price of serving a demand

Consider any signed circuit on raw inputs with $K$ physical NOTs in a single topological order. It may return just the final answer. Suppose among its signals it supplies $`h_i`$ for some or all of the following demands, on the product.

```math
 \begin{aligned}
 \sigma(y)=1,\quad z_i=0 &\quad\Longrightarrow\quad h_i(X(y,z))=1,\\[0pt]
 \sigma(y)=0,\quad z_i=1 &\quad\Longrightarrow\quad h_i(X(y,z))=0 .
 \end{aligned}
```

These are the full one-sided demands for negative slots at the markers. They are weaker than actual inversion on this product. To measure partial coverage fix **any** permutation of the markers. Start with all absent and add them one at a time. Write $`z^j`$ for the set after $j$ steps and $`i_j`$ for the marker just added. For each step take $`\alpha_j`$ to be the fraction of odd inputs where the first demand is required at $`z^{j-1}`$. Take $`\beta_j`$ to be the fraction of even inputs where the second is required at $`z^j`$. Use the uniform laws on each parity class. These are statements of obligation, with exact performance on every required case. If a signal is absent it can be completed arbitrarily with coverage zero.

Measure uniform parity error **after** inserting the marker,

```math
 e_j=\Pr_y[h_{i_j}(X(y,z^j))\ne\sigma(y)].
```

Then

```math
 2\sum_{j=1}^{M}e_j\le 2^K-1+\sum_{j=1}^{M}(2-\alpha_j-\beta_j).
 \qquad (3)
```

For each fixed odd $y$ the word of all physical NOT inputs is nondecreasing on this path through the markers. Until a first unequal bit, the same substitutions leave an increasing computation. The word changes on at most $`2^K-1`$ steps. On a step with unchanged word, **every** binary wire is nondecreasing, by the same substitution. A one required just before insertion persists just after insertion. Thus on odd inputs, missed ones are bounded by the missing demands plus the word changes. On even inputs, false ones are bounded directly by the missing zero demands. Averaging proves (3). There is no price per copy, assumed schedule, bounded gate depth or independence assumption on the new comparisons.

Under full demands every post-insertion signal rejects **all** even points. For $`K\le\ell-\theta L+O(1)`$ with $`\ell=\log_2 P`$, $`L=\log_2\ell`$, and $`\theta\gt 0`$, the mean error in (3) is $`O(\ell^{-\theta})`$. One can require simultaneous performance on a single setting of the markers. Average over a random permutation and a uniform step between $M/3$ and $2M/3$ with integer rounding. Conditional on the final set at that step, the inserted marker is uniform in that set. By (3) some set of linear size has mean error $`O(\ell^{-\theta})`$ among its active slots. At least half of these slots have error at most twice this mean. A common computation may of course be responsible for all of them.

## Apply the classical parity bound

If each post-insertion signal agrees with the strict sign of a real polynomial of degree at most $`D\lt n`$ on this fixed marker slice, put

```math
 a=\left\lfloor\frac{n-D-1}{2}\right\rfloor,\qquad
 \rho(n,D)=2^{-n}\sum_{t=0}^a\binom nt .
```

By the [Aspnes, Beigel, Furst and Rudich voting-polynomial bound](https://cis.temple.edu/~beigel/papers/abfr-polynomials-combinatorica.html), $`e_j\ge\rho(n,D)`$. The [real-polynomial formulation](https://www.cslib.io/cslib-frontier/CslibFrontier/Foundations/BooleanAnalysis/ParityPTFCorrelation.html) gives the same estimate. Here is the argument to make the strict signs explicit. If the error set had fewer than $`2^n\rho(n,D)`$ points, some nonzero multilinear polynomial $q$ of degree at most $a$ on the cube would vanish there, by dimension. Multiply the representing polynomial by $`q^2`$ and by $`2\sigma-1`$. The product has positive mean because it is nonnegative and nonzero somewhere. Yet the function multiplying parity has degree at most $`D+2a\lt n`$, hence every monomial misses a bit and has zero correlation. This contradiction proves the estimate.

Writing bars for the averages, the result is

```math
 2^K\ge 1+M\big(2\rho(n,D)-(2-\bar\alpha-\bar\beta)\big).
 \qquad (4)
```

One may use different degrees at different steps and average the corresponding $`\rho`$ values. No wrong final answers are allowed anywhere. The errors in (3) and (4) concern only the extra, unrequested **parity** prediction of the internal signals.

For $`D\le n/4`$ the binomial tail is at least $`c\exp(-C(1+D^2/n))`$ for positive absolute constants. Indeed take $`\lfloor\sqrt n\rfloor`$ consecutive terms ending at $a$. The central mass is $`\Omega(n^{-1/2})`$ by Stirling's estimate. Each step away from the center by distance $`j\le n/4`$ changes the log mass by at most $O((j+1)/n)$ by the successive binomial ratio. Summing these losses gives the bound, including rounding eventually.

Under full one-sided demands this yields the following separate tests at the literal cap, also at any fixed exponent.

* Degree $`O(\sqrt P)`$ forces $`K\ge\ell-O(1)`$.
* Degree $`o(\sqrt{P L})`$ forces $`K\ge\ell-o(L)`$, stronger than the independent lower midpoint. Already $`D\le c_*\sqrt{P L}`$ for a sufficiently small fixed $`c_*\gt 0`$ gives $`K\ge\ell-L/2-O(1)`$. The constants depend on the fixed linear path fraction.
* In particular at **either** constructive target, on one setting of a linear number of markers, a linear number of active slots must each have threshold degree $`\Omega(\sqrt{P L})`$, by the simultaneous statement and the same tail estimate. For partial demands the precise sensitivity to omitted obligations is (4).

## Excluding one concrete class of conversions

In [the group construction](conversion.md#use-just-the-demands-of-the-signed-answer) take **one** group of positive vetoes $`V_j`$ with offset zero, budget $d$, total $t$. Then $`I_j`$ equals $`[t\lt d]\land(1-V_j)`$ everywhere. Indeed if $`t\ge d`$ its level is $d$ and no allowed term fires. Otherwise use the actual count for a zero veto and the blocked inequality for a one. Thus even with any number of terms, any slot is the strict positive sign of

```math
 \left(d-\tfrac12-t\right)
 \sum_{c\ {\rm for\ this\ slot}} T_c(1-V_{j(c)})-\tfrac14 .
```

If on every chosen marker slice each veto and each trigger has exact real degree at most $r$ in the path choices, the degree here is at most $3r$. In particular each may depend on a **different** set of $r$ internal vertices, plus arbitrary data constant on that slice, including $R$ and both reviewed local answers. All term counts, overlaps, consumers and changes of context between slices are unrestricted. The data entering a trigger via any earlier retained computations are included in its degree. There is no degree requirement on the final signed computation or on comparisons that just produce the selected level. This excludes a single clipped group with only such local triggers and vetoes, supplying all one-sided raw demands at either target for $`r=o(\sqrt{P L})`$. It applies also when the group is implemented with a different physical circuit giving the same signals. It does not exclude the [block example](conversion.md#examples-of-the-hypothesis) with its **restricted** positive obligations.

## Escape and boundary

There is a linear-size **positive** common signal that supplies all these one-sided demands on the entire test. Start a two-state path computation with the start bit forced to one. At each internal vertex route each incoming bit to either outgoing bit by the raw star with those values and zero elsewhere, ANDing with the incoming state and ORing the two possibilities. End with bit zero. Also require the corresponding endpoint stars and the off-path zero stars. This uses at most $6n+2v+4$ binary gates with free fan-out. It proves an actual coherent row whenever it accepts, agrees with parity on $X$, and uses no NOTs. Giving this one signal to every slot defeats the low-degree premise on these inputs. It does not cover the positive obligations on the whole residual. If a signed residual answer is already supplied, giving that answer to every slot meets all one-sided obligations everywhere, but would be circular if those slots were needed to generate it.

The marker argument concerns suppliers of one-sided literal values, even when they are buried inside the conversion. It is not a lower bound for a decision allowed to provide no such values. A different set of proof witnesses, one common high-degree trigger, or the [settled table procedure](settled.md) can invalidate its premise. The [GUARD receiver](https://github.com/amcnamara/research-complexity/blob/a2dbdf3822f09ff194223e714831f829ca919262/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-late-corrections/reread.md) also tests one-sided obligations. That work uses forced subsets, extra tests and the cost of restoring reads. Here one physical marker changes at a time and the charge is parity prediction by the supplied wires themselves.

## Checks

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-changing-layers
python3 -B "$d/markers.py"
(
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  cd lean || exit 1
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Marker.lean"
)
```

[markers.py](markers.py) checks 2,300 path and omission cases, 612 paths with partial requests, 30,948 clipped group settings and 8,166 symmetric polynomial sign tests. [Marker.lean](Marker.lean) proves a paired step, its telescoping form, the sum over paired paths and the strict integer threshold identity. In applying the sum, pair the odd and even data by toggling one path choice. Each axiom report uses `propext`, `Classical.choice` and `Quot.sound`. The installation, application to circuits, binomial argument and limiting statements remain hand proofs.
