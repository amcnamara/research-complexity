# A support bit needs high approximate degree even on unsigned encodings

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · author method bound. Use the [registered grid](../../../../MODEL.md) with each subtracted field set to zero. The [paired-field construction](bands.md) at `b60e23eb618c20235a7080d1ba196fd96e5397cc` loses its degree obstruction on these encodings, as shown below. A different family works. It requires only the endpoint labels of the [path construction](path.md) at `c0a9a058e396b8c5eb1e1b566acc738fe75b333a` to read each prediction.

## Decision

Use the [ordered support lift](../cc-rational/support.md#an-explicit-joint-lift) at `e164d7cda9791564bddd32837af59085c47966dd` with singleton floor $`1/b`$, $`b\ge2`$ integral. Allow arbitrary real component witnesses and tie breaking on the entire bit string. Let $P$ be the maximum number of slots offered, padding if necessary. Suppose an ordered rule covers every required input. At constant $b$, for sufficiently large $r$ and $`\log(P+1)=o(r)`$, some membership bit has real approximate degree at error $`1/3`$ at least
```math
                        \Omega_b\left(\frac{r}{\log(P+1)}\right)
```
on genuine inputs **with unsigned encodings and a law positive on every mask**. For $b$ polylogarithmic and $P$ quasipolynomial an alternative bound is $`\exp(\Omega(\log r/(1+\log\log r)))`$. Even the approximants only need to work on the exhibited encodings. In particular no cheap preprocessing of the signed fields can avoid the latter restriction by merely computing the canonical unsigned fields first and proposing slots by low-degree readouts of those fields.

These are restrictions on membership functions. Exact readouts with polynomially many Boolean gates cover the examples. The earlier degree bound is larger on its paired encodings at fixed cutoff. The new assertion controls how the readout depends on the **decoded** bits.

## A shorter path at fixed cutoff

Take $t$ independent paths with $m$ steps each and arbitrary step parities $`u_{ji}\in\{0,1\}`$ for $`1\le j\le t`$ and $`1\le i\le m`$. Use
```math
 q=2b+3,\qquad L=2q+1,\qquad C_b=2^{6L},\qquad C_b tm\le r .
```
In each path take the binary law from [the construction](path.md#genuine-arrays-with-very-simple-input-bits). Its starting vector $`X_0`$ is uniform on $L$ bits. Each independent vector increment $`D_i`$ is uniform with its required parity. The next vector is $`X_i=X_{i-1}+D_i`$ in binary coordinates. Omit the path index here.

Include only domains contained in a single group of variables of the following form, one group per step,
```math
 \mathcal B_i=\{X_{0,l}, X_{i-1,l}, X_{i,l}:1\le l\le L\}\cup\{D_i\}.
```
An increment is a single whole-vector variable. For each domain of size at most $q$ name all tuples by distinct labels, sharing the same labels on repeated domains of a path. Include empty domains. Different paths have disjoint labels. A whole mask contains the realized tuple for every named domain. There are fewer than $`(1+2^L)3^{3L}\le C_b`$ labels per step, by allowing each state coordinate to be omitted or assigned either value. Pad masks to $r$ by fixed labels and the ground set to $`3r`$.

Use $`2^{16r}`$ times the sum over all $`2^{t(L+m(L-1))}`$ equally likely samples plus the sum of all $r$-mask indicators, in edge coordinates. The entries use $`O(r)`$ bits here, fitting the grid, and the normalized uniform addition has mass at most $`2^{-13r}`$. Each input bit is a function of at most **two** of the step parities. Indeed each of the two named labels can specify at most one increment. Given the specified increments, every run of joined times exposes fewer than $L$ coordinates from its starting state. These are uniform regardless of the total parity, by the [path locality calculation](path.md#genuine-arrays-with-very-simple-input-bits). Prescribing starting coordinates in later groups does not affect this bound, since two domains still inspect only $`2q`$ variables altogether. Two labels from different paths use independence. Counts, scales and the uniform addition are independent of the parity choices. Each raw bit thus has an exact polynomial of degree at most two in the step parities.

## Transferring a prescribed state between adjacent steps

In one **common positive slot for all paths** impose the conclusions of the [one-hit error argument](path.md#a-component-exposing-the-path), now with $`\delta=1/(16b^2)`$. There are polynomially many errors. The weighted mean of their sum is at most $`\mathrm{poly}(r)2^{-13r}`$, so such a slot exists in every feasible allocation. All its supported tuples are individually possible in the clean law. Each positive singleton lies in $`[1/b,1]`$. For nested named domains, the singleton of a tuple differs from the sum of the singletons of its extensions by at most $`2\delta`$. This proves both extension and restriction of support between these domains. All these tests concern the original whole masks and use no auxiliary consistency assumption on the private variables.

Call a prescription on some variables of $`\mathcal B_i`$ admissible if each of its restrictions of size at most $`b+1`$ is supported. **Every admissible prescription extends to an assignment on $`\mathcal B_i`$ all of whose restrictions of size at most $`b+1`$ are supported.** The empty prescription is admissible.

Start with the empty tuple. Among the prescribed variables, whenever the current tuple has two or more supported single-variable extensions on one of them, append its prescribed value. Admissibility supplies that extension while the tuple has size at most $b$. Each such split lowers the singleton by at least $`1/b-2\delta`$, since another positive child pays at least $`1/b`$. There cannot be $b$ splits, since the remaining singleton would be at most $`2b\delta\lt1/b`$. When there are no more such splits on prescribed variables, every prescribed value is forced, either in the tuple or by its unique extension. Restrictions preserve these choices.

Continue on the other variables of $`\mathcal B_i`$, choosing any positive child at a split. The **total** number of splits is still less than $b$. Now all remaining variables have unique values. To see that any $`b+1`$ of the resulting coordinates have a supported joint reading, extend the final tuple to include them. Its enlarged size is at most $`2b\le q`$, and the extension has the forced values by restriction. This proves the assertion. Every step equation and the increment parity hold in the assignment since each uses at most three variables and every supported tuple is individually possible.

Consider all assignments on the endpoints $`X_0,X_m`$ with supported restrictions of size at most $`b+1`$. At least one exists by the empty prescription on $`\mathcal B_m`$. Every such assignment extends backwards across all steps. After applying the assertion on $`\mathcal B_i`$, pass the values of $`X_0,X_{i-1}`$ to $`\mathcal B_{i-1}`$. The same restriction labels occur in both groups. At the first step the initial coordinates are literally the starting variables. Consequently **every** candidate endpoint pair gives the same difference parity, the sum of the step parities on that path.

This gives a Boolean prediction from at most $`K=3^{2L}`$ membership bits per path and slot. Enumerate the endpoint pairs and test the indicated restrictions, returning the sign of even versus odd on the first passing pair, with any default on failure. No selection of an actual slot from the continuous allocation is needed. A suitable single slot predicts all $t$ signs on every input.

## Keeping the bound at polylogarithmic cutoff

For this variant let
```math
 s=\lceil\log_2 b\rceil+2,\quad q=2s+3,\quad L=2q+1,\quad
 m=\lfloor r^{1/(4q)}\rfloor,\qquad t\le\sqrt r .
```
Use all domains of at most $q$ variables **within each path**, as in [the first path proof](path.md#genuine-arrays-with-very-simple-input-bits). Their label count over all paths is at most $`tr^{1/4}\exp(O(q^2+q\log(q+1)))=o(r)`$. The sample counts still fit, and the same uniform addition and one-slot estimates apply. Each raw bit now depends on at most $`2q`$ step parities.

For a given path, among the endpoint variables find any supported tuple of size at most $s$ giving a unique supported extension to each other endpoint variable. Such a tuple exists in the good slot. At every split keep a child with singleton at most half the parent plus $`\delta`$. After $s$ such steps the singleton would be at most $`2^{-s}+2\delta\lt1/b`$. This procedure proves existence. The bit prediction tries endpoint tuples and checks uniqueness, without access to singleton values.

Starting with **any** tuple passing this endpoint test, continue the same halving on arbitrary variables of the path. There are fewer than $s$ further splits even if the endpoint tuple started at mass one. The original endpoint values persist by restriction. The resulting tuple can be extended by any three variables, since the total size then is at most $`2s+3`$. Thus all equations and parity readings hold on its unique single-variable extensions. Every candidate tested successfully gives the correct sign. This again uses at most $`K=3^{2L}`$ endpoint bits, now $`b^{O(1)}`$. The extra domain budget permits an arbitrary passing tuple in the readout.

## Simultaneous predictions force degree

Let $`d_*`$ bound the error-$`1/3`$ degree of all the individual support bits on the family. Set $`a=2`$ in the adjacent construction or $`a=2q`$ in the second one. Substituting the step parities gives degree at most $`a d_*`$. Apply [the bounded polynomial amplification](bands.md#from-membership-bits-to-predictions) with $`v=O(\log(K+1))`$ repetitions per bit. For each slot and path, take the expected sign of its Boolean endpoint prediction on the resulting independent bits. Make the probability of a wrong bit at most $`1/(8K)`$. This gives polynomials $`p_j`$ in all step parities of degree at most $`a d_* v K`$, bounded by one in absolute value. Wherever a slot predicts the correct parity sign $`\sigma_j=(-1)^{\sum_i u_{ji}}`$, it has $`\sigma_j p_j\ge3/4`$.

If $`a d_* v K\lt m`$, for independent fair step bits and any nonempty set $J$ of paths we have
```math
 \mathbb E\prod_{j\in J}\sigma_j p_j=0,\qquad
 \mathbb E\prod_{j=1}^t(1+\sigma_j p_j)=1 .
```
Each monomial of the product of the polynomials has degree less than $`m|J|`$ and thus misses a step bit of one of those paths. Averaging over that bit cancels the signed monomial. The second identity follows by expansion. The product is nonnegative everywhere and at least $`(7/4)^t`$ when all predictions are correct. A union bound over positions gives
```math
                   P\ge(7/4)^t
          \quad\text{or}\quad d_*\ge m/(a v K).
```
Take $`t=1+\lfloor\log_{7/4} P\rfloor`$ for $`P\ge1`$, with $`m=\lfloor r/(C_b t)\rfloor`$ in the adjacent version. These choices imply the stated estimates. No independence between the predictions or regularity on other corners is assumed. A membership circuit given an implicit index is subject to the same conclusion by fixing each index.

For these path examples a polynomial-size ordered list with unrestricted Boolean readout still works. Use the [prefix shifts and compressed partial sums](path.md#opposing-construction-with-unrestricted-depth) with a separate prefix shift for each path, retaining the readings for every pair including those crossing paths. Each pair sees at most $`2qL`$ scalar forms before compression. Thus $`2^{2qL}`$ is constant at fixed cutoff or $`r^{o(1)}`$ in the logarithmic variant. The proof there charges the circuit, generator, precision and all slots, including a pure list for the uniform addition. This extends to all encodings of the constructed arrays. The original [sound signed protocol](rounds.md#one-separator-for-the-stated-family) at `d49d7e35a2d3fc947eae8ecf69289e83c9002a74` always uses all fields and one allocation, preserves zero and cancellations and the common winner with every tie and strict loss, excludes all strict violations and leaves the gap free. Neither path result prices all genuine inputs under arbitrary readouts.

## Why the first digit example needs the paired fields

Change **only** the encoding of the arrays in [the bands example](bands.md#put-independent-choices-into-the-signed-fields) to their positive differences, with zero subtracted fields. Use that example's symbols. In a group $i$ inspect the two unsigned entries
```math
 R=Y_{x_0,y_0}=U+\mathbf1_{\mathrm{identity}} M g u_i,
 \qquad T=Y_{x_0,\bar a}=U+M g(u_i-1).
```
Indeed the complementary marker occurs with $`x_0`$ only in the individual law, before the uniform addition. Write $`R_l,T_l`$ for binary digits starting at zero. For $`l_j=d_0+Bj+\nu_2(g)`$ the indicator of identity equals
```math
                      \sum_{j=0}^{q-1} R_{l_j}(1-T_{l_j}) .
```
At a shift every tested digit of $R$ is zero. At identity these digits are exactly the selected positions, because the bands are wider than the bits of $g$ and $`U\lt Mg\lt2^{d_0}`$. To obtain $T$ from the sum of the occupied bands with no uniform addition, subtract the positive amount $`Mg-U`$. This clears its lowest set bit and leaves all higher bits unchanged. Precisely the first selected position contributes.

The [opposing pure list](bands.md#tightness-for-this-family) has membership bits constant or determined by a single orientation. Thus the same arrays on canonical fields admit exact degree at most two with polynomial list length. The actual membership wires may use a disjunction over the terms, costing polynomially many gates. The low-degree identity is required only on these canonical encodings. The paired-field lower bound and this upper bound can therefore hold simultaneously.

## Verification

[Exact checks](endpoints.py) with `python3 -B endpoints.py` keep three endpoint patterns and discard 125 ambiguous ones, make 21 backward transfers, test 63 prescribed splits on stars, 322 exact product cancellations and 20,460 unsigned digit comparisons. The small projection and split controls use illustrative lengths, independent of the asymptotic label budget. [Endpoints.lean](Endpoints.lean) checks the prescribed-child decrement, its stopping estimate and the product mean given cancellation of all nonconstant terms. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The local construction, transfer between neighboring steps, Boolean extraction, degree argument and prices are hand proofs. Only parity orthogonality and elementary amplification enter the new degree bound. The external circuit estimates cited in the earlier path result are unnecessary here. Independent review and priority remain open.
