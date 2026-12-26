# Nested multislice gates on the polynomial value-set test

**CHECK verdict — confirmed.** At the [pinned publication of lb-copy](https://github.com/amcnamara/research-complexity/blob/fb7aa3d63777f89809b4401c09ad84d33b91a18e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy/tradeoff.md), equation (12) holds for the statement below. The same cap is excluded with two-thirds success on each input. I checked the two changes of conditioning and give a separate first-moment proof for the gate step. The verdict covers only this seed and nested width bound. It gives no verdict on additional gate types, pinned inputs, extraction or negation budgets.

For prime $m$ let $h$ accept exactly when the input support contains a set $`\{P(1),\ldots,P(k)\}`$ of at least $`k/2`$ distinct elements, for a polynomial over the prime field of degree below $c$. Use $`k=\Theta(\sqrt m)`$, $`c=\Theta(k/\log m)`$ and $`c\log m\le(1/2-\varepsilon)k`$ eventually for fixed $`\varepsilon\gt0`$. All logs are binary. The claimed size is at least

```math
2^{\Omega(R)},\qquad R=\min\{\sqrt m/\log m,\ m/(d+1)\}\longrightarrow\infty .
```

Each gate applies an increasing bit to an arbitrary finite ordered list, with weight counting **positions**. It is zero at weights below an integer $a$ and one above $`a+d`$ for integer $`d\ge0`$. The middle layers may encode an arbitrary increasing table. Charge one per gate, including binary AND and OR. Constants, wires, fan-out and descriptions are free. Allow arbitrary nesting, shared subcircuits, depth and nonuniform redesign. There are no NOTs. The output is a single bit on the full cube.

The [review record](../../results/lb-check-width.json) gives my prior exposure and adverse test, frozen before the revision was disclosed, and all eleven source hashes. I previously reviewed the disjoint ceiling and two native half-clique claims. The tests here focus on concentrating many correlated positions in the flexible layers, repeated values in the polynomial image and the effect of averaging circuits.

## Two fixed input laws

Draw the coefficients of $P$ independently and uniformly. Use the set of its $k$ values as $Y$, keeping even draws with tiny images. Write $`\tau=k/m`$. Interpolation at distinct positions gives independent uniform values through order $c$. Assigning prescribed distinct values to evaluation positions in at most $`k^{|A|}`$ ways gives

```math
\Pr[A\subseteq Y]\le\tau^{|A|}\quad (|A|\le c).
```

The expected number of equal pairs is $`\binom k2/m`$. An image too small to certify itself costs more than $`k/2`$ such pairs, so $`\Pr[h(Y)=0]\le(k-1)/m`$. This avoids conditioning away the collisions.

Take $`H=5`$, $`p=2^{1-H}=1/16`$ and independent product sets $`N_1,N_2`$ of density $p$. Write $`N=N_1\cup N_2`$. Union bounding over polynomials gives $`\Pr[h(N)=1]\le m^c(2p)^{k/2}\le 2^{-k}`$. A single fresh product set $Z$ of density $p$ is used inside the closure tests. These laws do not depend on a circuit or its random coins.

## Scales and the gate invariant

Set $`\ell=\lceil\log m\rceil`$, $`w=\lfloor\eta k/\ell\rfloor`$, $`B=w\ell`$, $`L=\lfloor B/H\rfloor`$, and $`D_b=2^{16}b/p`$. Take fixed $`\eta\gt0`$ small enough for $`1024w\le c`$ and $`D_B\tau\le 2^{-16}/H`$ eventually. The hypotheses on $c$ and $`k^2/m`$ allow both. Use

```math
v=\min\left\{w,\left\lfloor\frac{B^2}{256H(d+1)}\right\rfloor\right\},\qquad
u=\left\lfloor\frac B{4Hv}\right\rfloor,\qquad M=uB .
```

Here $`B=\Theta(\sqrt m)`$ and $`v=\Theta(R)`$ tends to infinity, even when the second term grows slowly. Eventually $`8Hw\le B`$ so $`u\ge B/(8Hv)`$, $`2uv\le L`$ and $`32(d+1)\le M`$. This handles the crossover and $`d=0`$ with the same formulas.

In topological order apply the actual gate operation to the **labels** of all its inputs. Call the resulting increasing bit on the original cube $g$. The new label $f$ is an increasing disjunction of conjunctions of at most $v$ variables. These labels are auxiliary objects used to prove the two local error bounds

```math
\Pr[g(Y)=1,\ f(Y)=0]\le2^{-v/4},\qquad
\Pr[f(N)=1,\ g(N)=0]\le2^{-62v}.
```

Only the number of gates will enter the union bound.

## Two sampling estimates

I checked the [pinned sampling argument](https://github.com/amcnamara/research-complexity/blob/fb7aa3d63777f89809b4401c09ad84d33b91a18e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy/sampling.md) at both scales. A hit means containing some set in the support, in full.

**Short sets.** Suppose a law on sets of size at most $s$ has containment probabilities at most $`D_b^{-j}`$ for each prescribed set of $`j\ge1`$ points. A product set of density $`p/2`$ misses with probability at most $`4^s2^{-512b}`$. We need $`(s,b)=(v,v)`$ and $`(512w,B)`$.

Use $`512b`$ independent masks of density $`z=p/(1024b)`$. Their union is dominated by the stated product set. A surviving label retains its original mass and carries a subset of its original set. The carried subset together with previously used masks contains a support member. At maximum allowed size $j$, maintain total mass at least $`1-2^{-j-1}`$. On a fresh mask $Q$, a label carrying $T$ can switch to $`T\cap T'`$ for any current carried set $`T'\subseteq Q\cup T`$ with $`|T\cap T'|\lt j`$. This preserves both invariants on the sets, even if the supplying label is later discarded.

A label that cannot switch has $`|T|=j`$, and $T$ is the unique distinct carried set inside the image $`Q\cup T`$. Otherwise another carried set would intersect $T$ in fewer than $j$ points. For each image the total possible lost mass is thus at most $`D_b^{-j}`$ by containment in the original labels. Forcing $T$ into a mask multiplies its probability at any image by at most $`z^{-j}`$. Hence expected lost mass is at most $`64^{-j}`$. With probability at least $`3/4`$ it is at most $`2^{-j-1}`$. In that case discard losses and decrease the size bound by one, preserving the mass requirement. Otherwise skip the mask. With $a$ trials left, induction bounds failure by $`4^j2^{-a}`$, since the two branches contribute at most $`(1/4)4^j2^{-(a-1)}+4^{j-1}2^{-(a-1)}=4^j2^{-a}`$. At zero size some label survives, giving a hit.

**Long sets.** Suppose instead that the sets have size at most $L$ with containment at most $`(64\tau)^j`$ only through $`r_0=512w`$. Then $Z$ misses with probability at most $`2^{-128B}`$. On a first mask of density $`p/2`$ make the same switch directly to size at most $`r_0`$. At each image choose any original member contained there. Every lost label mapping there overlaps that member on more than $`r_0`$ points. A union bound on subsets of the member, followed by the forcing cost, gives expected loss at most

```math
(2/p)^L 2^L (64\tau)^{512w}
\le 2^{B+L-512B/3}\le 2^{-160B},
```

since $`64\tau\le2^{-\ell/3}`$ eventually. Except with probability $`2^{1-160B}`$ at least half the mass survives. After normalization, the retained intersections have containment at most $`2(64\tau)^j\le D_B^{-j}`$ through their full size range. Apply the short estimate to a second independent mask of density $`p/2`$. Its failure bound $`4^{512w}2^{-512B}`$ is at most $`2^{-256B}`$ eventually. The two masks together complete an original support member and are dominated by $Z$.

## One closure, two orders of conditioning

Starting with $g$, add the conjunction on $A$ by OR whenever $`|A|\le2v`$, the current function $F$ vanishes at $A$, and $`\Pr[F(Z\cup A)=0]\le2^{-64v}`$. Fix the order independently of the test inputs. Each addition permanently changes at least one value. At termination call the function $C$ and label by

```math
f(X)=1\quad\Longleftrightarrow\quad
\exists A\subseteq X,\quad |A|\le v,\quad C(A)=1 .
```

Thus $`f\le C`$ with equality on sets of size at most $v$. Raw inputs and constants already obey the rule.

On $`g(N)=0,C(N)=1`$, take the first added term contained in $N$. Conditional on the union, each present element lies in $`N_1`$ independently with probability $`1/(2-p)`$. The chosen term lies in $`N_1`$ with probability at least $`2^{-2v}`$. On this subevent it is the first term contained in $`N_1`$ as well. Fixing $`N_1`$ alone now specifies the index and its preceding function. That function is zero on $N$ and therefore on $`N_2\cup A`$. By independence and the trigger the subevent has probability at most $`2^{-64v}`$. Dividing gives the desired $`2^{-62v}`$ local error. Simply replacing the first index on the union by the first index on the first mask without the extra containment event would be invalid.

## Conditioning once for all the incoming wires

If the local miss $`E=\{g(Y)=1,f(Y)=0\}`$ has probability above $`2^{-v/4}`$, maximize $`(2\tau)^{-|S|}\Pr[S\subseteq Y\mid E]`$ over sets of size at most $c$. The empty set scores one and the score is at most $`2^{v/4-|S|}`$. Hence $`|S|\lt v/4`$. Condition on $E$ and $`S\subseteq Y`$ to get a single law $`\mu`$. By maximality and $`|S|+512w\le c`$,

```math
\Pr_\mu[A\subseteq Y\setminus S]\le(2\tau)^{|A|}\quad (|A|\le512w).
```

Since $`f(S)=C(S)=0`$, stability implies $`\Pr[g(Z\cup S)=0]\gt2^{-64v}`$. If a fraction at least $`1/32`$ under $`\mu`$ admits a witness $`T\subseteq Y\setminus S`$ of size at most $L$ with $`g(S\cup T)=1`$, select one per success and condition on success. Its containment bounds are at most $`32(2\tau)^j\le(64\tau)^j`$ for nonempty sets through order $`512w`$. The long estimate then contradicts stability. Call these rows short. Their mass is less than $`1/32`$.

**Cost of an incoming position.** For any incoming label $`f_i`$ zero at $S$, define $`e_i`$ to be the least number of extra points from $`Y\setminus S`$ needed to turn it on, or zero when it is off at $Y$. There are at most $`(2D_v)^j`$ inclusion-minimal extensions of size $`1\le j\le v`$.

To verify the count, start with the closed function underlying that label, at a base $`S'\subseteq S`$ where it vanishes. If there are more than $`D_v^j`$ minimal extensions of size $j$, choose one uniformly, say $U$, and maximize $`D_v^{|A|}\Pr[A\subseteq U]`$. The empty set scores one, every full extension scores less, and a maximizer is a proper subset. Conditioning on containing it and deleting it yields containment at most $`D_v^{-h}`$ at every positive order $h$ by maximality. The short estimate forces acceptance at $`S'\cup A`$ by closure, since the base with the added points has size at most $`2v`$. This contradicts minimality.

If $`|S|+j\le v`$, agreement on small sets transfers the count directly. Otherwise a witnessing term for the shortened label must contain all the extension by minimality. Its remaining elements give a base $`S'\subseteq S`$ where agreement applies, and $`2^{|S|}\le2^j`$ pays for all choices. No minimal extension needs more than $v$ points. Consequently

```math
\Pr_\mu[f_i(Y)=1]\le\mathbb E_\mu e_i
\le\sum_{j=1}^v j(4D_v\tau)^j\le\frac{v}{256HB}.
```

Indeed $`D_v/D_B=v/B`$ and the geometric sum extended to infinity is $`x/(1-x)^2`$ at $`x=4D_v\tau`$. This is the gain in equation (14) of the pin. The cost counts each occurrence, including repeated copies of one wire.

## Independent gate check by a conditional first moment

For $`X\supseteq S`$ let $`I(X)`$ consist of positions off at $S$ and on at $X$. If $b$ positions were already on, set $`t=\max(0,a-b)`$. Acceptance implies $`|I(X)|\ge t`$ and rejection implies $`|I(X)|\le t+d`$. This also handles negative $a$, constants, and arbitrary behavior inside the allowed interval. Every draw under $`\mu`$ passes the gate.

Fix **any** set of positions $A$ with $`|A|\le t+d`$. Choose a scale $r$ depending on the gate and the common base only. I claim

```math
\Pr_\mu[|I(Y)\setminus A|\ge r]\ge15/16,\qquad
|A|\le r\lfloor B/4\rfloor .
```

1. When $`32t\le M`$ take $`r=u`$. Then $`|A|\le M/16`$. The expected total extension cost on $A$ is at most $`uv/(256H)`$. Its chance of exceeding $`L/2`$ is at most $`1/(256H)`$. On the remaining rows, if fewer than $u$ positions turn on outside $A$, their witnesses cost at most $`uv\le L/2`$ more. The union of all these witnesses, added to $S$, keeps every active position on. Monotonicity of the gate gives a short row, of mass less than $`1/32`$. The sum of exceptional probabilities is below $`1/16`$. Also $`uB/16\le u\lfloor B/4\rfloor`$ eventually.
2. When $`32t\gt M`$ take $`r=\lceil t/2\rceil`$. Then $`|A|\le2t\le4r`$. The expected overlap of $`I(Y)`$ with $A$ is at most $`2tv/(256HB)`$. Fewer than $r$ positions outside require overlap at least $`t/2`$, of probability at most $`4v/(256HB)\le1/16`$. Here too the size bound follows for $`B\ge16`$.

Sample a random subset $J$ of positions independently of $Y$ and $Z$, omitting each position independently with probability $`\rho=((2r-1)/(2r))^2`$. Bernoulli's inequality gives $`1/4\le\rho^r\le1/2`$. For example, $`(1-1/(2r))^r\ge1/2`$ and the reciprocal is at least $`1+r/(2r-1)\ge3/2`$. Define $`q(J)=\Pr_\mu[J\cap I(Y)\ne\varnothing]`$ and call $J$ good if $`q(J)\ge1/4`$.

Condition the mask on avoiding the fixed $A$. Outside $A$ its trials are unchanged. Every row with at least $r$ active positions outside is hit with probability at least $`1/2`$. Thus the conditional mean of $`q(J)`$ is at least $`15/32`$. If the conditional good fraction is $z$, this mean is at most $`1/4+3z/4`$, forcing $`z\ge7/24`$. Therefore

```math
\Pr_J[J\text{ good},\ J\cap A=\varnothing]
\ge (7/24)\rho^{|A|}\ge (1/4)\,4^{-\lfloor B/4\rfloor}\ge 2^{-B}.
```

The **unconditioned** mask law is identical for every $A$. Conditioning only calculated a probability. In particular it did not choose a distribution after inspecting $Z$.

For each fixed good $J$, choose on each hit one witnessing extension of a hit position. Its size is at most $`v\le L`$ and conditioning on the hit costs a factor at most four in the containment estimates. The long sampling estimate forces $`J\cap I(Z\cup S)\ne\varnothing`$ except with probability at most $`2^{-128B}`$. In the other order fix $Z$ on rejection and use $`A=I(Z\cup S)`$. The joint probability of rejection and a good mask avoiding the active positions is strictly above $`2^{-64v-B}`$ by stability. Fixing $J$ first just bounded the same probability by $`2^{-128B}`$. This contradicts $`v\le B`$ and proves the local miss bound.

**Comparison with the pin.** The small-threshold proof there takes $B$ independent positive draws. While their active union has size below $M$, the preceding cost argument applies with any set of size at most $M$. Growth by at least $u$ has probability at least $`15/16`$. Thus the multiplier for the weight $`2^{-|\mathrm{union}|/u}`$ on paths still below $M$ is at most $`17/32`$. Paths crossing $M$ contribute at most $`2^{-B}`$ in total. For large thresholds the pinned proof truncates to $t$ positions. Two independent rows have expected intersection at most $`tv/(256HB)`$ by summing squared marginals. The chord used there is valid on $`[0,1]`$. Both moment arguments check out. The conditional calculation above avoids both moment estimates.

## Full circuit and finite coins

For each input, in the absence of local misses the output label dominates the circuit on $Y$. In the absence of local false positives the circuit dominates the output label on $N$. These are separate inductions by monotonicity. Each bad event is charged once per gate, regardless of depth or use count. If the final label accepts the empty set it accepts all $N$. Otherwise the extension count at the empty base and the original containment bound on $Y$ bound its acceptance on $Y$ by $`v/(256HB)`$. This last step uses the unconditional law.

Every deterministic circuit $F$ of size at most $`2^{v/8}`$ therefore satisfies

```math
\Pr[F(Y)=1]-\Pr[F(N)=1]
\le \frac{v}{256HB}+2^{v/8}(2^{-v/4}+2^{-62v})=o(1).
```

In particular the gap is eventually at most $`1/8`$. Exact computation would have gap tending to one. For a finite input-independent distribution average this inequality with its actual probabilities. Each outcome obeying the size cap gives the same upper bound, even when the circuits and their labels differ. Pointwise success at least $`2/3`$ forces the averaged gap to be at least

```math
\frac23\Pr[h(Y)=1]-\frac13-\frac23\Pr[h(N)=1]
\ge \frac14
```

when the two contamination probabilities are at most $`1/16`$. This contradiction handles arbitrary real coin weights and includes success exactly at the endpoint. The conclusion concerns a cap on every outcome. It does not require each circuit in the mixture to be correct.

## Attribution and verification boundary

[Kardeş v1, p. 6](https://arxiv.org/pdf/2612.00464v1#page=6) specifies the value-set seed. [Cavalar, Kumar and Rossman v2, Lemmas 2.4–2.5 and Definitions 2.6–2.8](https://arxiv.org/pdf/2012.03883v2#page=7) give the input estimates and closure framework for monotone circuits. [Nunley v1, section 3, p. 6](https://hexagonmath.org/pdf/2612.04373v1#page=6) supplies the shrinking-mask and two-mask selection ideas. [Beimel and Nir, abstract, 8 October 2026](https://opencryptology.org/2026/2415) state the multislice model and a formula lower bound. Expanding a shared DAG into a formula can charge the same gate many times. The reviewed inequality counts each gate once.

Priority stays open. The public and program indexes, semantic search with lexical fallback, primary texts and citation checks were used for comparison. The [journal record](https://doi.org/10.1007/s00453-022-01000-3) and preprint of Cavalar, Kumar and Rossman shared 24 indexed citations and 24 references. The multislice record had 44 references and no indexed citing work. The local S2AG CS snapshot is dated 10 November 2026, Crossref links July 2026, and arXiv updates run through 25 December. Recent records have missing links. The ECCC multislice page was unavailable, so I used the authors' abstract. I rely on no external hardness premise for this check.

| Evidence | What was verified |
|---|---|
| [Avoid.lean](Avoid.lean) | `outsideRows` bounds the exceptional fraction from a rare short witness and a cost bound. Use twice the extension sum with limit $L$ in the small case and twice the overlap with limit $t$ in the large case. `omission` proves the rational power inequalities. `conditional` proves the conditional good fraction by counting hits in a matrix with arbitrary dependencies. Repetitions implement the finite rational laws. |
| [Scales.lean](Scales.lean) | `baseline` allows signed lower thresholds. `scales` and `price` prove the finite rounding and mask cost inequalities. `incompatible` checks the final numerical contradiction after clearing a common denominator. Linearity for arbitrary real coin weights is a hand argument. |
| [stress.py](stress.py) | 42,304 correlated mask cases, 2,818 gate and base tests including 821 at width zero, five polynomial experiments, and 2,171 nonempty ordered promotion paths on three bits under biased product laws. In the six-evaluation example over seven elements, 49 of 2,401 coefficient draws have too few values, including nonconstant examples. |

Two adverse checks were decisive. With 32 repetitions, one coin for all occurrences hits with probability below half while independent position coins hit with probability above half. During promotions the first index on a union can differ from the first on the first mask. Every tested case with the required extra containment passed the preceding-function check.

I replayed the pinned `check.py` and `Accounting.lean`. The new seven Lean declarations passed Lean 4.19.0 at zero trust with warnings treated as errors. Axiom reports contain only `propext` and `Quot.sound`, with `Classical.choice` additionally for `omission` and `baseline`. No `sorryAx` appeared. The sampling and closure estimates, construction of the common base, application to arbitrary gates and induction over the DAG remain hand proofs. Finite checks test selected steps. Reassess on a changed proof or model.

### Replay from the repository root

```sh
set -eo pipefail
t=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets
d=$t/lb-check-width
pin=fb7aa3d63777f89809b4401c09ad84d33b91a18e
python3 -B "$d/stress.py"
git show "$pin:$t/lb-copy/check.py" | python3 -B -
(
  cd lean
  for f in Avoid Scales; do lean --trust=0 -DwarningAsError=true "../$d/$f.lean"; done
  git show "$pin:$t/lb-copy/Accounting.lean" | lean --trust=0 -DwarningAsError=true --stdin
)
node graph/github_math.cjs "$d/review.md"
node --test graph/test_markdown_math.cjs
```
