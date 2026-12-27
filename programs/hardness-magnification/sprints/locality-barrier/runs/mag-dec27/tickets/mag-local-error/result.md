# How much does a one-sided miss weaken reverse encoding?

**LOCAL · local obligation · candidate partial bounds.** At miss probability $`m^{-3}`$ I obtain a polynomial lower bound for both decoders. I have neither a proof of depth exponent one in full generality nor an encoder of fixed exponent below one. There is an exponent-one result at smaller error and for several restricted models at the requested error. For almost all seeds, even an encoder with unrestricted query depth still needs nearly as many gates as there are input bits.

## Model and quantitative answer

Let $w$ be a positive integer, $`m=2^w`$, $`N=2wm`$ and $D$ the set of ordered lists of $m$ distinct $2w$-bit words. A common seed independent of the input fixes one nonuniform map on all lists. Each of its $`L=2^n=m^{1+o(1)}`$ bits has its own adaptive affine parity tree on the whole input with worst-case depth at most $d$. The decoder sees only this one string and the seed. Every seed rejects every list in $D$. For **each** list outside $D$ the miss probability over seeds is at most $`\varepsilon`$.

Use $`K\ge1`$ as a common upper bound on the number of attainable accepted images per seed, and $`k=\lceil\log_2 K\rceil`$. Consider two decoders.

* One exact test accepts the full truth table precisely when some De Morgan circuit on $n$ bits has size at most $`n^2`$. Every binary AND, binary OR, unary NOT and constant costs one, with free inputs, fan-out and output selection. Use $`k=O(w^2\log w)`$ by the [reachable-gate count](https://github.com/amcnamara/research-complexity/blob/6c541067a98033c7425e02d6a9352ecb87347b35/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-local-reverse/support.md#counting-and-the-choice-of-block). A single small circuit must witness the whole table on a successful input.
* Allow an arbitrary seed-dependent decoder accepting at most $`2^{w^4}`$ images, so one can take $`k=w^4`$. This relaxation is free.

At $`\varepsilon=m^{-3}`$ the [spectral calculation](spectral.md) gives
```math
 (d+w)\sqrt{L(k+w)}=\Omega(m^{2/3}w^{1/3}).
```
The [exact reverse solution](https://github.com/amcnamara/research-complexity/blob/6c541067a98033c7425e02d6a9352ecb87347b35/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-local-reverse/support.md#applying-the-projection) supplies the upper bound for the first decoder. For the second take $`g=\lfloor w^2\rfloor`$ groups of nearly equal size. One internal collision bit per group and one intersection bit per pair of groups use $`\binom{g+1}{2}\le w^4`$ changing positions. Pad by zeros and accept exactly the nonzero patterns on these positions with correct padding. A bit reads at most $`4w\lceil m/g\rceil`$ fixed raw bits. Both upper bounds have zero error.

| Decoder | Lower bound on depth at $`m^{-3}`$ | Available upper bound |
|---|---|---|
| Exact square cutoff | $`\Omega(m^{2/3}/(\sqrt L\,w^{2/3}\sqrt{\log w}))`$ | $`O(m/\sqrt{\log w})`$ |
| Arbitrary with stated cap | $`\Omega(m^{2/3}/(\sqrt L\,w^{5/3}))`$ | $`O(m/w)`$ |

Both lower bounds are $`m^{1/6-o(1)}`$ in exponent terms. With unrestricted length the [elementary estimate](bounds.md) $`2^d(k+1)=\Omega(m)`$ still holds. The spectral estimate can also use the number of nonaffine output functions up to complementation in place of $L$ and a corresponding logarithmic cost. The bounds apply to the reduction. They leave unrestricted decision complexity open.

## Error tradeoff and restricted models

**General error tradeoff.** Write $`E=\log_2(1/\varepsilon)`$ for positive error. The [several-plant test](planting.md) and [adaptive interpolation](scores.md) give
```math
 \frac{E}{k+w}\longrightarrow\infty
 \quad\Longrightarrow\quad d\ge m^{1-o(1)}
```
for near-linear length and $k$ polynomially bounded in $w$. This includes $`E=\omega(w^2\log w)`$ at the square cutoff and $`E=\omega(w^4)`$ for the arbitrary decoder. At $`E\ge C(k+1)w`$ for a sufficiently large absolute constant $C$, they give $`d=\Omega(m/(k+1))`$. The single-point degree test at $`m^{-3}`$ yields only a degree budget of order $w$. At zero error the sharper [earlier depth bound](https://github.com/amcnamara/research-complexity/blob/6c541067a98033c7425e02d6a9352ecb87347b35/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-local-reverse/result.md) applies directly.

**Additional cases at $`m^{-3}`$.** Each condition below independently yields the bound on its line.

1. If at most $a$ adaptive reads of the encoded string [identify every attainable accepted image](scores.md#when-the-polynomial-miss-rate-suffices) for each seed, then $`(a+1)d=\Omega(m)`$. Identification is only promised on accepted images. This covers $`a=m^{o(1)}`$ even with many redundant coordinates.
2. If each parity reads at most $a$ raw bits, then $`ad=\Omega(m/(k+1))`$ by [simultaneously activating private switches](bounds.md#bounded-parity-supports). This includes all individual-bit trees. For unrestricted parities this support bound alone is weak.
3. With a [common adaptive prefix](sharing.md) of $r$ parity queries and at most $a$ raw input positions per residual path, $`(r+1)(a+1)=\Omega(m/(k+1)^2)`$. Taking $`r,a\le d`$ forces $`d=\Omega(\sqrt m/(k+1))`$.
4. Suppose every distinct list maps to one reference string per seed and accepted images differ from it in at most $h$ positions, with $h$ polynomially bounded in $w$. Then [growth of activity](activity.md) gives $`d=\Omega(m/h)`$, even with unrestricted changes on missed lists.

The [signed layer example](obstruction.md) shows why one cannot simply delete the error cost in the interpolation proof. Two abstract output laws can agree exactly on all tests of $`m^{o(1)}`$ positions while one always rejects and the other almost always accepts into a sparse set. This is an obstruction to that method. Realizing such laws by a **single** local encoder, or proving that the input dependencies prevent it, is a separate problem.

## Preprocessing and transfer

At $`\varepsilon=m^{-3}`$ the [component argument](gates.md) gives for all sufficiently large $w$
```math
 \Pr_{\mathrm{seed}}[G\ge 2wm-k-1]\ge 1-\frac{1}{2\sqrt m}
```
for the size $G$ of the full encoder, with no restriction on depth or sharing. For the exact cutoff, [shared sorting and merging](https://github.com/amcnamara/research-complexity/blob/6c541067a98033c7425e02d6a9352ecb87347b35/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-local-reverse/gates.md#computing-the-flags-with-sharing) give $`G=O(mw^3\sqrt{\log w})`$. The same formula with $`g=w^2`$ gives $`O(mw^4)`$ gates for the arbitrary decoder construction. Constant padding is shared. These costs concern the maps, with the seed fixed as advice. No random seed is needed for the upper bounds.

One exact decision circuit of size $C$ yields a composed collision circuit of size at most $`G+C`$ per seed. It preserves the stated error distribution. The price of computing the entire map cannot be subtracted from the cost of a circuit redesigned to produce just the decision. See [verification and sources](checks.md) for the boundaries of the hand proof.
