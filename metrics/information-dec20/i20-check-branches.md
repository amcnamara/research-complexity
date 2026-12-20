# Checking the number of shared choices for announced pairs

CHECK · 20 December 2026 · `i20-check-branches` · starting `a4d53e6ad`. I confirm [VALUE](i20-value-branches.md) `710e73824`. Prior exposure was [my review](i20-check-subsets.md) `445f7a961` of the announced-pair criterion and the ticket synopsis. I flagged adaptive wrong-tag guesses, hidden shared choices in the records, boundary priors and possible dependence of the slack on the example.

The criterion permits a prior-specific lottery over one-site experiments, with a conditional information cap in each branch and independent uses within a branch. An arbitrary joint decoder sees the two records and observations. Compare each output law to the product target in marginal TV **after** mixing. The baseline elsewhere is constant. For each $`m\ge2`$ there are fixed finite alphabets at tolerance $`e=2/5`$ for which the price cannot be reached with fewer than $m$ branches. The allowed slack in the proof depends on $m$. This counts choices in that criterion only.

## Independent construction of the tag perturbations

Use the notation of the pin. Write $`B=b^2=.81`$, $`N=9m`$ and $`c=1/(20(2N+1))`$. Index nonanchor lows and highs separately from zero through $`N-1`$. Give them weights $`u_j=.8+(2j+1)c`$ and $`B/v_j`$ where $`v_j=u_j+c`$, and equal base masses $`a_j=1/(8N)`$. Let $`K_{st}=(B-\ell_s\ell_t)_+`$ and $`D_{st}=\mathbf1_{\{\ell_s\ell_t\lt B\}}`$ on these tags.

Here is a closed form for one signed direction in each block starting at $`q=0,9,\ldots,N-9`$. Let $`d_j`$ put coefficients $`(1,-2,1)`$ at consecutive low indices beginning at $j$. Take low and high portions

```math
\alpha=\frac{1/v_q+1/v_{q+1}}{1/v_{q+1}+1/v_{q+2}},\qquad x=d_q-\alpha d_{q+1},\qquad y_k=\frac{v_k}{2\alpha Bc}(1,-3,3,-1)_{k-q-2}\quad(q+2\le k\le q+5).
```

All other high entries vanish. On the low side the vectors $`\mathbf1,\ell,Da`$ are affine in the index, by counting active highs. Against a high column $k$ the second difference $`d_j`$ of $K$ gives $`Bc/v_k`$ at $`k=j,j+1`$ and zero elsewhere. Indeed the positive part there is $`Bc(2(k-j)+1)_+/v_k`$ before differencing. The low-low terms are affine. Hence $x$ kills $`Ka`$ as well. On the high side, multiplying each constraint by $`v_k`$ makes it at most quadratic in $k$. In particular $`v_k(Ka)_k=Bc(k+1)^2/(8N)`$ by summing odd integers, and $`(Da)_k=(k+1)/(8N)`$. The third difference kills all four constraints. Only column $`q+2`$ contributes to the cross pairing of $x$ and $y$, giving $`-1/2`$.

Thus for the concatenated vectors $`z_i`$, $`z_i^\top Kz_j=-\mathbf1_{\{i=j\}}`$. Between blocks the mixed rectangles are fully active or empty, so the constant and first moments suffice and $`z_i^\top Dz_j=0`$ for distinct blocks too. This yields the required signs without choosing bases of null spaces.

Use the pin's small $`\delta`$, nonanchor masses $`a+\delta z_i`$, anchor mass $`3/4`$, $`\rho=\delta^2/(15/16+a^\top Da)`$, and

```math
d^2=B-e+a^\top[(\ell_s\ell_t-B)_+]_{s,t}a-\delta^2,\qquad \ell_0=\tfrac43(d-a^\top\ell).
```

Here the matrix uses entrywise positive parts. The correction before subtracting $`\delta^2`$ is between zero and $`(1.0125^2-B)/16`$. With $`\delta\le .001`$ this places $d$ between $.63$ and $.66$, and the anchor weight between $.5$ and $.63$. All anchor products are active throughout $`[B-\rho,B]`$. By first moments the fallback mass is $d$ in each class. The weighted positive part $`g_{ij}(B)`$ of the pin is $`e+\delta^2-\delta^2\mathbf1_{\{i=j\}}`$ by expansion. Off diagonal its slope down to $`B-\rho`$ is exactly $`15/16+a^\top Da`$, since nonanchor gaps exceed $`\rho`$. Thus $`g_{ij}(H_{ij})=e`$ at $`H=(B-\rho)J+\rho I`$ with $J$ all ones.

## Reachability including boundary priors

For class prior $p$, rotate a square factor of $H$ on the right so the weighted mean row is constant with norm $`h_p=\sqrt{p^\top H p}`$. This uses just equality of norms, valid at vertices too. Draw a uniform column scaled by $`\sqrt m`$ to give erasures $r$. Then $`p^\top r=h_p\ge h=\sqrt{B-\rho+\rho/m}`$ in every branch and $`\mathbb E rr^\top=H`$. Differences within the column are bounded by $`\sqrt{2m\rho}\lt.01`$, so $`.88\lt r_i\lt.91`$ even at classes absent from the prior.

The decoder knows the class from the observation. The class-dependent flag conveys no additional information given this observation. Transmitting the retained primary costs at most $`L(1-h_p)\le R`$ even with correlated strings at a site. Output that primary or the observed fallback. Both-primary mass is at most $`1-2(.88)+B=.05`$. Mixed-kind mass divided by the corresponding tag probability is at most $`.91-B+\rho\lt.11`$. These fall below the target masses in the same units, respectively $`(1-d)^2`$ and $`\ell_s(1-d)`$. Fallback pairs therefore account for all TV and give exactly $e$ at each state pair.

## A decoder-selected tag test

Use independent uniform classes and strings, at two distinct positions. Assume mixed row error at most $`e+\eta`$ and information at most $`R+\eta`$ in every branch, $`0\le\eta\le 1/L`$. First fix one branch. Write $`Y=(G,S,W_S)`$, primary $V$, complete fallback list $W$, record $U$. Even if the decoder jointly picks a tag after seeing both sites, the chance it names a **correct** fallback at an unobserved tag on either site, conditional on any two classes, is at most

```math
\omega'=\frac{2(m(R+\eta)+1)}{L^2}.
```

Indeed, for the first site replace $U$ by an independent draw from its marginal given $Y$, preserving everything else upstream and using the same decoder kernel. Conditional on the classes, the divergence in bits to this reference is $`I(V,W;U\mid Y,G=i)\le m(R+\eta)`$ by averaging over the first class. Under the reference, all unobserved strings remain independent uniform given both records and decoder output. A correctly named unobserved string has probability at most $`2^{-L^2}`$, regardless of the tag selection. For actual probability $z$ of this event the binary divergence is at least $`zL^2-1`$ by the one-bit entropy bound, also valid on null events by absolute continuity. Sum the two site bounds. This avoids a union over tags.

For the primary estimate alone supply the full lists. Let $`r_i`$ now be minimum primary error from $`(U,W)`$ in class $i$. Adding the tag cannot help given these data because the encoder never sees the tag. Expanding the conditional information first in $W$, and encoding the primary by a guess error bit and the full string on error, gives

```math
R+\eta\ge I(V;U\mid W,G)\ge L(1-\bar r)-1,\qquad \bar r=m^{-1}\sum_i r_i\ge h-2/L.
```

To bound unavoidable losses, fill each unnamed primary with an arbitrary guess, leaving named primaries unchanged. Condition on both extended records, classes, tags and decoder draw. The two primary posteriors still factor. The conditional probability **both** guesses fail is at least the product of the two local minimum conditional errors. Averaging given the tags and classes gives at least $`r_i r_j`$, since the records and lists are independent across sites and the tag does not bias either posterior error. This includes equal classes. No extra lists were supplied for the earlier divergence calculation.

For a set $E$ of observed tag pairs, reject incorrect reports and every fallback pair with tags in $E$. On actual tags in $E$ and both guesses failing, acceptance would need a correct wrong-tag fallback. Thus, averaging over branches and strings, the rejection probability is at least $`M_{ij}\sum_E a_i(s)a_j(t)-\omega'`$ with $`M=\mathbb E rr^\top`$. Target rejection is $`\sum_E a_i(s)a_j(t)\ell_s\ell_t`$. Each test is legal row by row, including string coincidences. Maximizing the difference over $E$ gives $`g_{ij}(M_{ij})\le e+\eta+\omega'`$. The anchor pair alone contributes slope $`9/16`$ above $`H_{ij}`$.

## One quadratic test

Let $`A=H+\lambda J`$ with $`\lambda=2(1/L+\omega')`$. Then $`A-M`$ is entrywise nonnegative. Since $`\mathbb E\bar r^2\ge h^2-4/L`$,

```math
\sum_{ij}(A-M)_{ij}\le m^2(\lambda+4/L)\lt\rho .
```

The last step follows from the length (2) at the pin, since $`R+\eta\le2L`$ and $`\omega'\le6m/L`$. For every unit vector $x$, $`x_ix_j\le1`$, so $`x^\top(A-M)x\lt\rho\le x^\top A x`$. Hence $M$ has full rank. Independent record draws inside one branch contribute one outer product even with arbitrary hidden alphabets. Mixing over fewer than $m$ shared choices is impossible. The two-class bound at [`c191719ce`](i20-value-lottery.md) has a ceiling of rank at most two in its analogous erasure test. The tag perturbations here supply the full set of independent directions.

The uniform prior alone suffices for necessity even when the lottery varies with prior. The attainable cap bounds the unrestricted price from above, so the lower bound also applies at that price with sufficiently small positive slack for this fixed experiment. No alphabet-independent slack, exact price, or block-code randomness lower bound follows.

[Exact Python](i20-check-branches.py) verifies all 190 class pairs for $`m=2,4,7,11`$. [Lean](i20-check-branches.lean) checks the finite quadratic estimate from the one-sided hypotheses and the polynomial cancellation at trust zero with standard axioms. The information arguments and realization are hand proofs. Parent Python and Lean diagnostics also passed.

```sh
python3.13 -B metrics/information-dec20/i20-check-branches.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-branches.lean)
```
