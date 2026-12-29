# Smaller overhead and every NOT budget

With [the local decoder](decoder.md), the following sharpens [the shared calculation (27)](width.md). At arbitrary nullity, for a fixed binary matrix with $n$ columns and $`O(n)`$ rows, a fixed mark, and **any** single interval $`[a,a+g)`$ of integer weights with $`0\le a\le n`$ and $`1\le g\le n`$, the physical positive size is at most
```math
                   n^{7/2}\,2^{g+O(\sqrt u+\log_2(1+g))},
              \qquad u=\lceil\log_2(n+2)\rceil .                       \qquad (35)
```
Here the only inputs are the original permissions. All additional signals, including those representing both values of an observation, are internal positive flags. The circuit is deterministic and nonuniform, and works on both signs at every mask of the interval, with no requirements outside it.

## Scaling the same equations

The following changes specify all width dependences. To distinguish the digit depth from the unrelated $`h=g`$ of the central promise, use $H$ for the former. Take
```math
 \begin{aligned}
 s&=2^{\lceil\log_2\max(\sqrt n,g)\rceil}, &
 p&=2^{64}s,\quad H=\log_2 p,\quad a_*=2,\\[0pt]
 \Lambda&=8s, &N&=4s\lceil(n+\Lambda+1)/(4s)\rceil,\\[0pt]
 f&=2\lceil\sqrt{48u}\rceil,\quad d=2f+6,\quad t=16u+1,\qquad&
 q_0&=g+d+2f+6,\quad q=q_0+\lceil\log_2(4q_0)\rceil .
 \end{aligned}
```
Use (29) with $H$ in place of the product-code depth. Now $`s=\Theta(\sqrt n+g)`$, $`p=O(n)`$, $`N=O(n)`$, $`B=\Theta(s/u)`$, $`K=O(u)`$. Absolute constants from the code length are absorbed here. The networks have $`O(pu)`$ directed changes per renewal. No height or tensor parameter from the earlier code remains.

1. The [common sequence and rank estimates](blocks.md#fixed-data-and-good-events) need $N$ divisible by $`4s`$ and the margins of $s$ forms. Both hold. At every relevant rank, $`r+\Lambda\ge\rho_i+s`$ by $`s\ge g`$. The boundary injection on the kernels and on the enlarged space for membership therefore survives. The same is true during each change because the early units are retained. The two-stage mixings are independent across versions conditional on the common sequence, with the same union over $`O(n)`$ prefixes and $`O(N)`$ ranks. A padded extension still meets at most two groups. The blocked renewal and the single-position updates are unchanged, even when only a final partial block fits.
2. Under the rank bounds every kernel to be labeled has dimension at most $`g-1+d+2f=q_0-7`$. The routing price in **probability** remains at most $`q2^{q_0-7-q}\lt1/64`$ per branch space, since $`q\le2q_0`$ eventually. The difference space for fixed endpoints is independent of the auxiliary and inclusion guesses. Even a union over $`2^{d+1}`$ such guesses fits. The estimates for good lists, maps and route majorities in [the transport proof](bundle.md#work-and-probability) still give at most $`n^{-10}`$ failure per version or per directed change between good endpoints. Indeed there are $`O(n^2)`$ prefix and rank pairs, $`O(s)=O(n)`$ stages per change, polynomially many choices in $u$ of lists and maps, and no union over strings of labels. All random choices are fixed before reading any mask.
3. With $`p=O(n)`$ and $`O(pu)`$ changes we can use $`n^2`$ in place of $n$ as the eventual bound on either number in [the fixing calculation](width.md#fixed-circuit). The two terms $`n^{-9B}`$ become $`n^{-8B}`$. Since $`s/B`$ tends to infinity, the common failure and these terms together are at most $`2^{-B/2}`$ eventually. The sample graph works since $`s/(4p)=2^{-66}`$. All path counts, the stable set (31) and the reliable separate bit argument apply with binary digits and $H$ levels. Use (33)–(34) in place of the product decoder. The same $F$ trials fix a circuit on all masks, with $`Fp=O(nu)`$ even at the largest widths.

## Physical count

Let $`R=(1+g)^{O(1)}2^{O(\sqrt u)}`$. The label and guess factor is $`2^{q+d}\le R2^g`$. The index moduli are still $`g+1`$ and $`g+d+2`$ and the proofs of no aliasing at a good version are unchanged. The number of slot pairs, all operations linear or polynomial in $q$, and all votes over lists, changes or routes incur only factors polynomial in $`u+g`$. The sampler vote has size polynomial in $K$. These factors fit $R$. In particular the affine transforms still use $`O((q+1)2^q)`$ per bit. There is no additional enumeration of all possible values of one label for each value of a second label.

The ordinary cost per version per physical input is at most $`R2^g n(s+n/s)`$. Each renewal costs at most $`R2^g p n s^2`$ per trial. For this latter claim use (28) with $`l\le2p`$, stages $`O(s)`$ and the two networks of $`O(pu)`$ edges. Extraction and voting fit as in [the gate count](width.md#count-every-physical-gate). Decoding and literal selection cost at most $`O(p\log_2(2s)+s^2)`$ per row for both groups. There are $`\lceil n/s\rceil=O(n/s)`$ renewals since $`s\le2n`$. Thus including terminal and threshold costs and enlarging $R$ by polynomial factors in $u$,
```math
 \begin{aligned}
 \mathrm{size}
 &\le R2^g\left(n^3s+n^4/s\right)+O(n^2+Fp^2+F^2)\\[0pt]
 &\le n^{7/2}2^{g+O(\sqrt u+\log_2(1+g))}.
 \end{aligned}
```
Here $`n^3s=O(n^{7/2}+n^3g)`$ and $`s\ge\sqrt n`$. This proves (35). In the logarithmic width range the overhead in the exponent is just $`O(\sqrt u)`$. The [simultaneous producer corollary](controls.md#comparison-with-a-simultaneous-result-on-marks) then has common cost $`n^{7/2}2^{g+O(\sqrt u)}`$ as well, with unchanged added cost per mark. Indeed the terminal encoding there costs only $`u^{O(1)} Fp n 2^q O(s^2)`$ with $`s=O(\sqrt n)`$ in this range.

## Full decision

Let $`C_k(P)`$ be the minimum physical size with at most $k$ NOTs in [the fixed comparison](matrix.md#scope-and-the-escape). Recall the [width review](../l3-review-width/review.md#separate-full-decision-and-cap-checks) at `799403e877bde559ed06c6eb1d52d21765f54b8e` for the previous coefficient four. The same padding and width substitution give, **uniformly for integers $`k\ge0`$**,
```math
     \log_2(2C_k(P)+1)
        \le \tfrac72\ell+w+O(\sqrt\ell+\log_2(1+w)),\qquad
                        w=1+\lfloor P/2^k\rfloor .                    \qquad (36)
```
Indeed $`P/w\lt2^k`$, so $`D_w=1+\lfloor P/w\rfloor\le2^k`$. In [the one-interval selector](transfer.md#the-two-signs-and-one-shared-selector) use width $w$ itself with $P$ added zero columns and $`n=2P`$. The weights lie in $`[P,P+w)`$, with $`1\le w\le P+1`$. The computation of the padded mask costs $`O(P^2)`$ and at most $`\lceil\log_2D_w\rceil\le k`$ NOTs. The direct supplier needs none. Both closures and the singleton charge are unchanged. This gives (36) including $`k=0`$, where there is only one leaf. This uniform assertion uses unrestricted nullity.

Returning to exactly (1) take $`h=g`$, $`16\le g\le\ell`$ growing and $`n=2M`$. All prices and conclusions in [the two transfers at linear label cost](width.md#consequences-at-the-fixed-ports) now hold with $`E(P)=2^{g+O(\sqrt\ell)}`$. The middle supplier size is at most $`P^{7/2}E(P)`$. The promised-only receiver therefore costs at most $`P^{11/2}E(P)/g^2+O(P^3)`$ and the direct receiver at most $`P^{7/2}E(P)+O(P^2)`$. This retains the same leading degree thresholds and strict literal eighth-power comparison, with no subsequence restrictions. In particular (36) and the narrower price do not claim the endpoint at the exact degree $`7/2`$.
