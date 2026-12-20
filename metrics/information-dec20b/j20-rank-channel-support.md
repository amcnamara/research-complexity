# Channel support test by the FRDN run probabilities

RANK · `j20-rank-channel-support` · 20 December 2026 · start `d150e7c15`. Stopped at the requested corollary. The positive direction depends on [the stationary noise result](j20-rank-stationary-noise.md) `33356a11e`. Independent review of this transfer and priority remain open.

For a finite observation channel $`W(y\mid x)`$ applied independently to each site, the following are equivalent assuming that positive direction.

* Every stationary input with finite Hankel rank gives an output with one exact homogeneous finite hidden Markov model at all lengths.
* The output support is identical for all input letters.

Indeed delete globally absent outputs. Common support is exactly entrywise positivity on the remaining alphabet, so [the bound (5)](j20-rank-stationary-noise.md#pricing-the-observation-channel) applies. The channel need not be invertible. State count may depend on the input law.

**Converse.** Pick two inputs $`a,b`$ and one output $y$ with $`W(y\mid a)=0`$ and $`W(y\mid b)=s\gt0`$. Use the binary Fox–Rubin–Dharmadhikari–Nadkarni process as given in [Fanizza, Lumbreras and Winter, v2, Section 2.3, equation (9) and Theorem 5](https://arxiv.org/pdf/2209.11225v2#page=5). The underlying stationary obstruction is credited there to references [13] and [14]. Theorem 5 gives a qutrit realization, in particular finite ordinary Hankel rank. No other input letters need be used.

At zero the chain emits $a$ and jumps to $`\ell\ge0`$ with probability $`h_\ell`$, where for $`\ell\ge1`$
```math
 h_\ell=\lambda^\ell\sin^2(\ell\alpha/2),\qquad
 0\lt\lambda\lt1/2,\qquad \alpha/\pi\notin\mathbb Q .
```
The remaining mass is at zero. At positive states the chain emits $b$ and decrements. The stationary masses are $`\pi_j=\pi_0\sum_{\ell\ge j}h_\ell`$ for $`j\ge1`$, with $`\pi_0=(1+\sum_\ell\ell h_\ell)^{-1}`$, by direct balance. Thus for $`n\ge1`$,
```math
 \begin{aligned}
 P_{\rm out}(y^n)
 &=s^n\pi_0\sum_{\ell\ge n}(\ell-n+1)h_\ell\\[0pt]
 &=\pi_0\sum_{z\in\{1,e^{i\alpha},e^{-i\alpha}\}}
       c_z\frac{(s\lambda z)^n}{(1-\lambda z)^2},
 \qquad c_1=1/2,\quad c_{e^{\pm i\alpha}}=-1/4 .
 \end{aligned}
```
The first equality uses that the initial countdown must be at least $n$. The second sums a weighted geometric series. In particular stationary initialization does not cancel either oscillatory term.

If a finite homogeneous model existed, use a stationary hidden initialization by averaging successive initial distributions and taking a Cesàro limit, since the output is stationary. Restrict to its positive support. With positive initial row $p$ and nonnegative letter matrix $M$ for $y$, the run sequence is $`p M^n\mathbf1`$. All three displayed bases must be eigenvalues by Cayley–Hamilton and linear independence of distinct geometric sequences. Moreover every row sum of $`M^n`$ is bounded by $`P_{\rm out}(y^n)/\min_i p_i=O((s\lambda)^n)`$. Thus the spectral radius is exactly $`s\lambda`$. The peripheral eigenvalues of a finite nonnegative matrix are the radius times roots of unity by Perron–Frobenius applied to its maximal-radius irreducible diagonal blocks. This contradicts the irrational angle.

**Scope.** The single-letter restriction and rescaling were predicted on the ticket after exposure to the positive-channel argument and the FRDN suggestion. The necessity argument is a direct transfer of the established obstruction. Only exact realization by one finite model for all lengths is tested. The witness can omit input letters. No necessity for a specified source, approximate simulation or finite-horizon model follows here. The argument is by hand.
