# Disjoint prefix windows and a uniform bound for one bad length

This is an independent check of the two error estimates in [the forward comparison](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/forward.md) and [the reverse comparison](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/shell.md). I take the specified calls and the literal frame lengths as given here. The counts below avoid both logarithmic losses from listing all possible shifts. The subpolynomial term from the new table lengths remains.

## A prefix argument belongs to at most one selected pair

Use $`p=2d`$, $`\rho=1/(2p)`$ and $`S(j)=2c(2j+4+(j+2)^d)^2`$. At horizon $`2^h`$ assign to each point $`(h,x)`$ with $`0\le x\lt2^h`$ weight

```math
 \mu(h,x)=2^{-h}\sqrt h\,2^{-\rho h}\lvert H_{2^h}(x)-C(x)\rvert .
```

The sum at that horizon is $`z_h`$. Even if two horizons give conflicting answers at the same argument, their points are different.

Suppose some table fails at data length $r$ in the shell $`[M,2M)`$. Select one failing table. A promised error forces absolute error at least $`1/6`$ in the estimated fraction. Select one of its two calls whose mixed count has absolute error at least $`2^r/12`$. At this step either sign is allowed. Existence of a selection suffices for the bound. The procedure need not detect failures.

Write $k$ for the selected **new** description length, $`a(r)=\lfloor(1+\eta)\log_2(r+1)\rfloor`$ and $b$ for the common delay exponent. Its band and horizon are

```math
 \ell=2k+2r+a(r)+b+2,\qquad h=p\ell+h_0 .
```

With $`J=2^\ell`$ the bin $`[A,A+D)`$ has $`D=2^{\ell-2k-1}`$ indices. Let $`Q=DJ^{p-1}/4`$. The selected set $`P_r`$ consists of the points at exponent $h$ whose arguments lie in either of the windows of length $Q$ starting at $`S(A)`$ and $`S(A+D)`$. Use sufficiently large $M$ so that $`D\ge4`$. In this band consecutive gaps are at least $`J^{p-1}`$ since the polynomial has nonnegative coefficients, degree $p$ and leading coefficient at least one.

For every such argument $x$, take the greatest index $j$ with $`S(j)\le x`$. Then $j$ lies in the first quarter of the appropriate bin, including when $x$ is **off** the image. The next bin is in the same band and has the same length field because a valid description is never all ones. The numeral for $j$ starts with one followed by exactly $k$ ones and a zero. We can therefore read the same $k$ from **both** windows. The first two tail bits are zero. The first would complete the empty word and the second violates the required suffix, so both windows are constant in the true count. Their difference is the selected mixed total. This remains true when the next description is invalid.

A common point of two selected sets forces the same $h$, hence the same $\ell$, and the same decoded $k$. Consequently $`2r+a(r)`$ is the same. This function is strictly increasing, so the lengths agree. Thus the selected $`P_r`$ are pairwise disjoint. Knowing just $h$ would not suffice.

By the triangle inequality, the sum of the absolute errors in the two windows is at least $`Q2^r/12`$. Inverting the normalization gives

```math
 \frac1{12}\le
 \frac{2^{h+\rho h-r}}{Q\sqrt h}\,\mu(P_r)
 =2^{h_0+3+(b+2)/2+\rho h_0}\,
   2^{3k}\sqrt{2^{a(r)}/h}\,\mu(P_r).
```

For the original length bound $`\eta\log_2 M`$ and gate constant $`C_g`$, the coefficient is at most $`M^{(3C_g+1/2)\eta+o(1)}`$. The factor $`2^{3k}`$ charges both the window width and the conversion to a fraction. Each failed length therefore costs at least the reciprocal of twelve times this upper bound. All points have $`2pM\le h\le5pM`$ eventually. Cover this interval by a fixed number of dyadic shells of comparable base, so the available total mass is $`O(M^{1-\delta})`$. Summing over the disjoint sets proves the claimed failure bound with no factor counting tables or offsets.

## One bad data length across all receiving bands

Let $`W(\ell)=2^{\ell/2}/\sqrt\ell`$ and now take $`M\le\ell\lt2M`$. Fix $r$ and a description $e$ of length $k$. One exponent $a$ determines just one band $`\ell=2k+2r+a+2`$. Even an arbitrary answer clipped to the word capacity costs at most

```math
 \frac{2^r}{W(\ell)}
 =2^{-k-1}\sqrt{\ell/2^a}.
```

We only charge terms outside the exact part, so $`(k+1)2^a\gt\ell\ge M`$. Let $`a_0`$ be the least nonnegative integer with $`(k+1)2^{a_0}\gt M`$. Then $`a=a_0+i`$ for some $`i\ge0`$. The bound above is at most

```math
 u_e(i)=2^{-k}\sqrt{k+1}\,2^{-\lfloor i/2\rfloor}.
```

This follows by squaring, using $`\ell\lt 2M`$. Set the actual charge to zero at missing terms. The majorant obeys $`2u_e(i+2)=u_e(i)`$. Each finite partial sum plus twice the next two terms equals twice the first two terms. Thus the total charge for this description over all the receiving bands is at most $`4\cdot 2^{-k}\sqrt{k+1}`$. By the unary grammar bound $`n_k2^{-k}=O((100/101)^k)`$ for the number $`n_k`$ of valid tables,

```math
 \sum_{M\le\ell\lt2M}
 \sum_{\substack{e,a\text{ charged at }r\\[0pt]2|e|+2r+a+2=\ell}}
 \frac{2^r}{W(\ell)}
 \le4\sum_{k\ge0} n_k2^{-k}\sqrt{k+1}=O(1).
```

This bounds the contribution to the **sum** of normalized band losses from any single exceptional $r$. It allows all tests for that length to be wrong. In the part requiring accurate replies there are $`O(M^{1-g/2})`$ such lengths in the three relevant shells, where $`g=\min(1,\gamma)`$. Their contribution to the shell mean is $`O(M^{-g/2})`$. No independence of errors or alignment with a fixed parity is needed. The remaining terms and the later horizon weights must still be bounded separately.

## Formal and finite checks

[Charges.lean](Charges.lean) proves `sameSource` and `charge` for any monotone deadline exponent given the two decoded fields and a mass lower bound per selected pair. The lemmas `tailTwo` and `column` prove the partial sum inequality and its use for arbitrary dominated finite losses. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports `propext` and `Quot.sound` for `sameSource`. The other three also use `Classical.choice`. The decoder, mass lower bound, geometric majorant and infinite grammar sum are hand deductions.

[weights.py](weights.py) uses integer gaps, framed subsets and exact rational weights. Its endpoint check puts the same synthetic tail set in both bins to test leakage even from the following bin. This choice need not be a valid second description. It compares 360 pairs, concentrates a spike at the last endpoint in 120 cases and checks the integrated delay at 720 cuts. In 24 deliberately crowded horizons, up to 108 lengths shared one horizon but the intervals were disjoint. Both ends decoded correctly in 2,880 checks. The sizes stress the field argument independently of a compiler length promise.

The weight test checked 194,660 contributions including 5,236 at the first possible exponent, 18 exact next-shell queries, and up to 22 receiving bands at fixed length and description size. Dropping the exact-part cutoff would make the initial cap too small in 48,102 comparisons. The checks use supplied counts and lengths only.

```sh
set -eo pipefail
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-shell
python3 -B "$here/weights.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin < "../$here/Charges.lean"
)
node graph/github_math.cjs "$here/charges.md"
```
