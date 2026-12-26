# A bound for entire conjunctions of clauses mixed with shorter cuts

**HOST · family · deterministic candidate.** Here we remove the need to postulate small direct certificates for a class of circuits. For example, allow a polynomial OR of arbitrary conjunctions of clauses, each clause an OR of raw bits and clipped tests. There is **no** limit on how many raw bits a branch must use in an accepting proof. Even allowing arbitrary positive computation on unmasked shorter cuts, with the raw clauses as specified below, width is at least $`\Omega(m/(d+1))`$ for a maximum of $d$ weights per input interval. Polynomially many small deletions have a related bound.

This uses the [seed and clipped inputs](exchange.md#parameters-and-access) and [the same comparisons](adjacent.md#what-the-common-rank-forces). It uses a different exchange. The set of still present image points can shrink on a step where the rank stays put.

## Precise scope

Keep positive constants $`A,C`$ fixed, $`0\le d\le CL`$ integral, $`L=\log_2 n`$, $`\ell=\log_2 L`$. Use one fixed polynomial bound $`n^A`$ for each of the lists below over the entire table, enlarging $A$ once if needed. Actual gate costs are separate and include all the implementations. Define

```math
B=\left\lceil M L/\log_2\ell\right\rceil,\qquad
R_0=\left\lfloor k/(16B)\right\rfloor,\qquad
w_0=\lfloor\epsilon_0\log_2\ell\rfloor .
```

Take a sufficiently large fixed $M$ depending on the constants below and a sufficiently small fixed $`\epsilon_0\gt0`$. Use these inputs to a positive decoder.

* There may be any of the listed clipped inputs, including pure count thresholds. We distinguish the case $`W=\varnothing`$ throughout from the case of listed deletions of size at most $`m/\ell^\lambda`$ for fixed $`\lambda\gt 3/2`$.
* Each listed **branch** is an AND of clauses. A clause is an OR of a fixed raw function and a positive function of the clipped inputs. These latter functions may have arbitrary positive DAGs. Each raw function is increasing and has a certificate of at most $`w_0`$ ones at every true word. Equivalently it is a monotone DNF of that width. Its number of terms is immaterial to the argument. Bound the number of distinct raw functions and of branches by $`n^A`$ each.
* In the unmasked case an even more general clause is allowed. Use any increasing function of raw bits and clip signals whose restriction after the clip substitutions below has raw certificate width at most $`w_0`$. Include the resulting raw functions for all possible total weights in the list, at most $`m+1`$ per clause. In particular, clips may be required **inside** individual terms together with the raw bits.
* In addition to constant leaves, a decoder proof may use at most $`R_0`$ distinct branch outputs, along with arbitrarily many clipped inputs. There is no count on clauses retained within a branch. A raw literal by itself can be a branch. Direct raw observations outside this model are excluded.

For a polynomial OR of such branches the branch bound holds automatically, with one branch. A proof using only positive postprocessing of clips needs zero branches. The conclusions hold even with all listed helpers supplied for free. These are restrictions on a representation of the answers. Ordinary gates still have the binary basis, unrestricted depth and arbitrary reuse.

At every true $X$ with $`i=r(X)`$ assume **either** of the following alternatives.

1. One such proof of the actual odd answer $`G_i`$, with no other cut granted for free.
2. One such proof for $`E_i`$ and one for $`H_i`$, correct on level $i$, where $`H_i`$ may also use both signs of every other comparison answer as in [the adjacent test](adjacent.md#what-the-common-rank-forces).

Thus an entire exact table of odd cuts in the displayed OR of branches class satisfies the hypothesis by itself if the rank is nondecreasing. Take a sufficiently small constant $`\rho\gt0`$. One needs the proofs only at true inputs of weights between $`\lfloor\rho m\rfloor`$ and $`2\rho m+k`$. Put

```math
D=\begin{cases}
d+1 &\text{without deletions},\\[0pt]
d+2B+1 &\text{with the listed deletions}.
\end{cases}
\qquad
T=\lfloor \rho m/D\rfloor .
```

**Claim.** There is a sequence of true words $`X_0,\ldots,X_T`$ for which

```math
u\ \ge\ r(X_T)-r(X_0)\ \ge\ T-k
=\Omega(m/D). \qquad (1)
```

The words themselves need not be nested. Their backgrounds are nested, and their ranks are nondecreasing. In particular the unmasked case reaches linear width for bounded $d$, even with every ordinary weight threshold available. If there are **no** clip signals, even weight thresholds, the specified representation is impossible at any width. We prove that separately below.

## Backgrounds and small blocking sets

Choose a uniform random permutation of all $m$ positions. Let $`P_t`$ be its first $`\lfloor\rho m\rfloor+tD`$ positions for $`0\le t\le T`$, and write $`Z_t=P_{t+1}\setminus P_t`$. The backgrounds will be fixed **before** choosing the polynomial image. We impose three properties.

First, every valid image has at least $`k/4`$ positions outside $`P_T`$. For a fixed set of $a$ positions the inclusion probability in $`P_T`$ is at most $`(2\rho)^a`$ by sampling without replacement. Thus the failure probability is at most $`m^c2^k(2\rho)^{k/4}=o(1)`$ for small enough $`\rho`$ by the seed margin.

Second, every $`Z_t`$ meets each listed deletion in at most $B$ positions. This is immediate without deletions. Otherwise the failure probability per pair is at most

```math
\binom D B\ell^{-\lambda B}\le
(\mathrm e D/(B\ell^\lambda))^B
\le\ell^{-\lambda B/2}.
```

Use $`D/B=O(\log_2\ell)`$ and take $M$ large enough to union bound over at most $`mn^A`$ pairs.

Third, for every listed raw function $f$, every $t$, and **every** set $J$ of at most $B$ guessed positions, if $`f(P_t\cup J)=0`$ there is a set of at most $q$ zeros there blocking $f$. That means that even setting all the other bits to one keeps it false. Set

```math
p_0=\rho/2,\qquad
q=\left\lceil 16p_0^{-w_0}((A+2)L+(B+2)\log_2(m+1))\right\rceil .
```

To prove this, fix $`t,J,f`$ and first use independent bits of mean $`p=|P_t|/m\ge p_0`$ outside the forced ones in $J$. Inspect a viable positive term of $f$, meaning one not yet ruled out by a revealed zero. Query its unknown bits up to the first zero, or until it succeeds. Every new term tried succeeds with conditional probability at least $`p_0^{w_0}`$. When no term remains viable, the zeros found block every term. Consequently the probability of a false answer without a blocker of size at most $q$ is at most $`\exp(-qp_0^{w_0})`$.

For the comparison with sampling without replacement, generate **all** $m$ independent bits first and override $J$ only in the evaluation. Conditioning on the original total being $`|P_t|`$ costs at most $`m+1`$, since this is a mode of the binomial law. There are at most $`(m+1)^B`$ choices of $J$ by listing with padding. The union over all times, guesses and functions costs $`o(1)`$ in failure probability. This is an elementary one-sided use of term inspection. Compare [Immerman, §13.1, p. 258, canonical decision tree](https://people.cs.umass.edu/~immerman/book/ch13.pdf#page=2). We need one small zero certificate at a false word and prove the bound directly.

Fix backgrounds satisfying all three properties and choose blockers deterministically whenever needed. In particular, choose them independently of any as yet unknown hidden positions. With $`p_0^{-w_0}\le\ell^{1/4}`$, achieved by choosing $`\epsilon_0`$ sufficiently small, we have

```math
q=O_{A,M,\rho}\left(L\ell^{5/4}/\log_2\ell\right),\qquad
qk/m\le\ell^{-1/8}
```

eventually since $`k/m=\Theta(1/(L\ell^{3/2}))`$. The exponent slack will pay for all paths through a branch.

## Which clauses require raw positions?

At time $t$ write the current input as $`X=P_t\cup K_t`$, where $`K_t`$ is disjoint from $`P_t`$ and contained in a single valid image $S$ yet to be chosen. We will ensure $`|S\cap W|\le B`$ for every listed deletion. Put $`b=0`$ without deletions and $`b=B`$ otherwise. In the proof use the **integer** $`l=|K_t|`$, without revealing the set. Substitute the bit

```math
[|P_t\setminus W|+l\ge a]
```

for a clipped test starting at $a$, including any length $`d'\le d`$. This bit majorizes the answer at $X$. **On steps with $`Z_t\cap K_t=\varnothing`$** it is in turn dominated by the answer at every

```math
Y=(X\setminus\{v\})\cup Z_t,\qquad v\in K_t\setminus Z_t .
```

Indeed $`|K_t\cap W|,|Z_t\cap W|\le b`$, and disjointness gives

```math
|Y\setminus W|\ge |P_t\setminus W|+l+D-1-2b
=|P_t\setminus W|+l+d.
```

Thus each substituted one forces an above-interval activation. Overlap steps will have a separate accounting.

For a branch, discard each clause whose clip part evaluates to one under the substitution. Only its fixed raw functions in the other clauses remain. More generally in the unmasked case take the stated restricted raw functions using total weight $`|P_t|+l`$. This gives a conjunction of listed raw functions **fixed by the branch, time and integer $l$**. All its conjuncts are true at $X$ if the branch was true there. If they hold at $Y$, the whole branch holds at $Y$ as well. This two-direction use of the substitution explains the restriction on mixing a raw function with masked signals. The preselected raw list must obey the blocker bound. For exempted comparisons in the second alternative, freeze them to their values at the true word of level $i$ in the outer proof. We will only invoke their survival at rank equality.

### Choosing the image after the backgrounds

For every branch, $t$ and $`0\le l\le k`$, start with $`J=\varnothing`$. If the resulting raw conjunction is true at $`P_t\cup J`$, stop this path. Otherwise take the first false function in it and branch on adding one element of its chosen blocker to $J$. Stop also at depth $B$. All guesses are distinct and outside the background, since they are zeros at the queried word. No position of $S$ is used in constructing this tree. A blocker can be empty, in which case there is no successor.

Choose the coefficients defining $S$ uniformly and independently as in [the first exchange](exchange.md#a-set-of-necessary-positions). For any specified $`a\le c`$ positions the probability of containing them is at most $`(k/m)^a`$ by assigning them distinct evaluation indices and using interpolation. In particular $`B\le c`$ eventually. The chance that **some** depth $B$ path has every guess in $S$ is at most

```math
n^A(m+1)(k+1)(qk/m)^B=o(1).
```

For each deletion, the chance $S$ hits it at least $B$ times in distinct positions is at most

```math
\binom kB\ell^{-\lambda B}
\le (\mathrm e k/(B\ell^\lambda))^B
\le\ell^{-(\lambda-3/2)B/2}.
```

Here $`k/B=O(\ell^{3/2}\log_2\ell)`$. This is where the lower bound on $`\lambda`$ enters. For instance $`M=128(A+2)(1+1/(\lambda-3/2))`$ suffices for the union bounds, with $`M=128(A+2)`$ in the unmasked case. Invalid images cost $`o(1)`$ by the expected equal-pair count. Fix an image with all required properties.

Now take **any** $`K_t\subseteq S\setminus P_t`$ of the specified size on which the conjunction holds after adjoining $`P_t`$. Every false raw function encountered while guessing from $`K_t`$ has a blocker hit by $`K_t`$, since otherwise that function would still be false at $`P_t\cup K_t`$. Follow any such hit. No path can reach depth $B$ by choice of $S$. Thus for each active branch some fewer than $B$ positions of $`K_t`$ suffice together with $`P_t`$ for the entire required conjunction. The certificate can vary with the branch and the word. This inference holds simultaneously for all subsets without a union bound over them.

## Moving through true words

Start at $`X_0=P_0\cup S`$. Given true $`X_t=P_t\cup K_t`$, let $`i=r(X_t)`$ and note $`|K_t|\ge k/4`$ by the property of $`P_T`$. If $`Z_t`$ hits $`K_t`$, simply take $`X_{t+1}=X_t\cup Z_t`$. Then $`K_{t+1}=K_t\setminus Z_t`$ is strictly smaller, and the rank cannot decrease.

Otherwise choose the required proof or pair of proofs at $`X_t`$. The raw certificates for all their selected branches together retain at most $`2R_0 B\le k/8`$ positions in $`K_t`$. Choose $v$ outside those certificates in $`K_t`$ and form $Y$ as above. The raw certificates stay true and the clip comparison applies. In the first alternative $`G_i(Y)=1`$, so $`r(Y)\ge i`$ and equality implies $`h(Y)=1`$. In the second alternative the even proof gives $`r(Y)\ge i`$. At equality all comparison answers other than $`G_i`$ agree at the two inputs, so the level proof implies $`h(Y)=1`$.

* When $`r(Y)\gt i`$, take the full extension $`X_{t+1}=X_t\cup Z_t`$, retaining all of $`K_t`$. Its rank rises by at least one and it is true.
* At equality take **the exchanged word itself**, $`X_{t+1}=Y`$. This retains the rank and strictly reduces the remaining set of image points.

The second alternative needs $`E_i`$. The lower odd alone can also pass a true word at rank $`i-1`$. The [fixed-face argument](adjacent.md#what-individual-proofs-must-retain) knows the deletion is false and therefore allows either comparison. Here we lack that knowledge. A further reason for changing the argument is that a minimal set outside $`P_T`$ might need part of $`P_T\setminus P_0`$ as witness padding at the start. Supplying such padding based on $S$ would invalidate the fixed-tree count.

Each step increases $`r(X_t)-|K_t|`$ by at least one, proving (1). If there are no clips at all, use a single background $`P_0`$ and the same blocker and image estimates for it. No addition is needed. Take $`X=P_0\cup S`$, delete an unretained image point outside $`P_0`$, and continue. The rank cannot increase under deletion. The proof above forces equality and a true word each time, which contradicts the required $`k/4`$ points outside $`P_0`$. This conclusion concerns only the stated circuit class.

### Slow weight boundaries

For $`r(X)=\lfloor |X|/z\rfloor`$, $`z=\lceil L\rceil`$, the rank difference in (1) is at most $`TD/z+1`$ since at most $D$ ones are added per step. If $`d\le(1-\delta)z`$ with any fixed $`\delta\gt0`$, then $`D/z\le1-\delta/2`$ eventually, while $`k=o(T)`$. This contradicts (1). Even if only the level tests were subject to the branch condition, the even cuts of this rank are among the unmasked count thresholds.

### Checks

[Schedule.lean](Schedule.lean) verifies the count substitution, the rank alternatives, the lower odd boundary example and the telescoping with a decreasing remainder. Its largest axiom set is `propext`, `Classical.choice` and `Quot.sound`. The random permutation and image estimates and the certificate argument remain hand proofs.

Run `python3 -B schedule.py` here. [The finite controls](schedule.py) test 713728 evaluations with forced bits, including 80409 blockers, and 66912 binomial tail inequalities at half density. On six positions 2850 active collections give 7076 survival checks, with 1449 instances using up the entire hidden set in the finite search. The latter illustrate why the large-image bound is needed. On small scalar triples there are 30 successful cases and nine lower-odd counterexamples. The potential inequality passes 9841 paths. These checks verify the algebra and test the finite rules without supplying the asymptotic probability estimates.
