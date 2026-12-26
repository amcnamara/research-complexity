# Large slack with prescribed local counts

The [shifted test](slack.md) can exclude more than globally sparse active inputs. It works with a polynomial list of degree profiles **on either sign**. The lists may depend on the projection, the link and even the active weight. No index needs to be visible after mixing. The claim here uses componentwise hardness.

## Counting above a fixed profile

Write $m$ for the number of active flags. Partition them into nonempty groups of width at most a fixed integer $q$. For each group $i$ fix a floor $`r_i`$ between zero and its width. Let $`R=\sum_i r_i`$. A word $x$ fits this profile with allowance $L$ if each group contains at least its floor in ones, and $`|x|\le R+L`$. Neither the host row partition nor a minimum degree promise is required.

For any increasing predicate $F$ with polynomial ordinary size, there is a positive test at each weight $a$ with $`R\le a\le R+L`$ which

* accepts every yes word with the prescribed floors and weight at least $a$,
* rejects every no word of weight at most $`a+d`$.

Its price for $`d\ge1`$ is at most
```math
P=(m+2)^{c_0} 2^{c_1 d\log_2(2+L/d)} . \qquad (10)
```
Here the constants may depend on $q$ and the ordinary size degree. Set the output to zero on failure of the positive floor guard. Under the guard use the threshold tokens for all counts strictly above the floor, with total $`|x|-R`$. In the [auxiliary construction](slack.md#resolving-row-choices-with-signed-lower-counts) take $`p_i`$ equal to $`r_i`$ plus the number of unmasked high tokens in group $i$. Permit the empty set when the count is zero. An exact count still gives a unique subset and any other count from this rule permits at least one subset. A mask concealing at most $d$ high tokens leaves at most $d$ groups ambiguous. The sum check now uses names of $q$ bits and at most $`2^{2qd}`$ sum vectors. Every surviving unique word is still a subword. The [elimination of negative signs](slack.md#eliminating-the-negative-count-inputs) therefore applies unchanged with $`l=a-R`$ and at most $m$ tokens. This proves (10).

For a no-side profile apply the same result to the increasing dual $`F^*(z)=1-F(1-z)`$. Fit is tested on the **missing** flags. Dualize the resulting positive circuit by interchanging AND with OR and zero with one. At original weight $b$ the new circuit rejects every fitting no word of weight $b$, and accepts every yes word of weight at least $`b-d`$. It costs exactly the same. This uses independent positive tests, without a NOT on the actual input.

## Shifting only covered mass

Use lists of at most $M$ profiles at each weight on each sign. A word is covered if it fits at least one profile for its weight and sign. Profiles with the wrong total range at this weight can be discarded. The following applies separately to each component of [the alternating list](hall.md). Set $`e=d+1`$ and suppose, allowing enough for thresholds,
```math
s\ \ge\ 2(m+1)^2+2e(M+1)(P+2) . \qquad (11)
```
For each cut $`1\le t\le m+e`$, start with the positive threshold at $t$. For every $`a\in[t-e,t-1]\cap[0,m]`$ include by OR the tests (10) for weight $a$ on the yes list. On a no input below $t$ each rejects since $`a+d\ge t-1`$. A covered yes word of weight $w$ now passes all $w$ original cuts and also all $e$ extra cuts from $`w+1`$ through $`w+e`$. Other yes words still pass at least $w$ cuts. Applying the gap and summing yields
```math
\mathbb E|Z|-\mathbb E|Y|\ \ge\ e\,\Pr[Y\text{ covered}]-(m+e)\epsilon .
```
Apply the same argument on $`1-Z,1-Y`$ for the dual. The gap assumption holds because dualizing a positive test preserves its price and reverses its order on complements. The left side is unchanged. Thus we may use the **larger** of the two covered probabilities at each component. No requirement is imposed on the other sign.

Average this maximum over components of a uniform forward link to obtain $`\rho`$. Charging repeated flags and the intervening native wires gives the same inequality as (8),
```math
K\big(e\rho-(2N+e)\epsilon\big)\le N. \qquad (12)
```
For $`M\le N^B`$ with fixed $B$, $`L\le C\log_2 N`$ with fixed $C$, fixed group width and $`J\ge1`$, a sufficiently large fixed price exponent depending on the ordinary degree, $q$ and $B$ suffices. As in (7), choose $`d=\lfloor\delta\log_2 N\rfloor`$ with $`\delta`$ small enough. Thus $`K=O(N/\log N)`$ whenever $`\rho`$ is bounded below by a positive constant. A constant number of profiles per weight already suffices if one such profile fits with fixed positive probability. Work is per cut, without jointly charging all cuts to a single test.

For example, all the following give the order bound if they hold on a fixed fraction of the corresponding mass.

* A positive word has at most $`C\log N`$ extra flags **above any listed row totals**. There may be a linear number of extras above a perfect matching. The floor-one case recovers [the initial slack bound](slack.md).
* A negative word has at most $`C\log N`$ absent flags. Use zero floors on the dual. The same applies near any of the listed missing-flag profiles.
* There are polynomially many profiles of exact group counts for one sign at each weight. Which flags in each group are high can still range over exponentially many possibilities.

In the [series example](series.md) there are $`2t-2=\Theta(v)`$ missing flags, so the second case with zero floors does not apply. Its equal weights already allow a one-layer test at large price.

This extension does not assert a polynomial profile list for general laws. A large support by itself settles neither the fit probability nor the positive circuit cost.
