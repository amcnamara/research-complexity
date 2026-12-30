# Full span and frequent changes can share one address

**Signed · author control.** The sparse example [(3)–(6)](corners.md) admits a stronger test. Keep the same forced assignments and calibrations. Now on almost every edge of the setting cube all $e$ assigned labels change their output lines. Even the scalar functions of the centered assigned aggregate can be nearly orthonormal. They can simultaneously be nearly orthogonal to the true mixed signs. Only $`O(r+s+e+d)`$ extra comparisons are used, with every old label still charged. All calculations concern the same two-bank price table.

## Necessary movement in a static description

For a set $I$ in [(1)](corners.md) put $`j_g=\dim\mathop{\mathrm{span}}\nolimits_w(\Delta v_g)(w)`$. After subtracting **any** separate functions of the two banks, let $`k_g`$ be the dimension of the affine hull of the residual response vectors. Then

```math
                         u(I)\le\sum_{g\in I}j_g
                                   \le\sum_{g\in I}k_g .                   \qquad (13)
```

Indeed one anchored difference per gate is multiplied by just one fixed forward row. Four-corner differences cancel translations and separate terms. The least $`k_g`$ is exactly $`j_g`$, attained by the anchored row. A union of $`K_g`$ affine lines has affine dimension at most $`2K_g-1`$. For lines through the origin the upper bound is $`K_g`$. Thus full assigned span needs at least $`N/2`$ affine line incidences summed over labels, even under arbitrary separate subtractions. A common menu may be reused. If $`|I|=O(n^2\log n)`$ at balanced sizes, near-full span forces average dimension $`\Omega(n^2/\log n)`$. A common cap $K$ gives $`G\ge u(I)/(2K)`$.

There is also a literal change count. On any connected traversal visiting all settings, write each residual response as a point on its chosen line. With $`a_g`$ changes of the line index, at most $`1+a_g`$ lines are visited. Hence $`\sum_{g\in I}a_g\ge(u(I)-|I|)/2`$. Neither index changes nor incidences are additional physical maxima. In the [parent folded graph](https://github.com/amcnamara/research-complexity/blob/045dc46dc0f371c6a6c05674581ddcac9f98a8fc/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/matched-flips/folds.md) the eligible labels share one output direction and $`u\le e`$. At zero reference in the [corner graph](corners.md), each assigned response takes zero and the $d$ address units. Thus $`j_g=d`$, and the optimum is $`\lceil(d+1)/2\rceil`$ affine lines by pairing points, or $d$ linear lines. The exceptional settings have exponentially small probability.

## A common moving output

Take balanced sizes sufficiently large. Partition the $`r+s`$ disagreement bits from the nominated reference into $`b=\lceil\log_2 d\rceil`$ blocks. Give each block at least three bits of **each** bank outside its first two rows. Distribute all remaining bits arbitrarily. Let $`J_*`$ be the integer with those block parities as binary digits, starting with the least significant. Number destinations from zero for this section. Set

```math
       \psi=J_*\bmod d,\quad p_i=\Pr(\psi=i),\quad
       \chi_{ab}=(-1)^{A'_{1a}+A'_{2a}+C'_{1b}+C'_{2b}},                   \qquad (14)
```

where primes denote disagreement bits. Each $`p_i`$ is between $`1/(2d)`$ and $`2/d`$. The address changes when **any one bit** flips. A change by a power of two less than $`2^b`$ cannot be a nonzero multiple of $d$, since $`2^{b-1}\lt d\le2^b`$. Each bank separately supplies an independent uniform block word. Given all first-two-row bits on both banks, $`J_*`$ remains uniform.

To see the significance of this statistic, define scalar functions indexed by destination $i$ and data position $h$,

```math
                  \Phi_{i,h}=\mathbf1_{\{\psi=i\}}\chi_h/\sqrt{p_i}.         \qquad (15)
```

These $N$ functions are orthonormal by the conditional uniformity and orthogonality of distinct products of signs. They are centered on each bank and orthogonal to the entire space $W$ of [mixed sign entries](https://github.com/amcnamara/research-complexity/blob/045dc46dc0f371c6a6c05674581ddcac9f98a8fc/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/matched-flips/scalar.md). Indeed an address indicator expands in the products of block parities, by the orthogonal sign basis on $b$ bits. The constant term times $`\chi_h`$ uses two bits on each bank. Every other term still uses at least three outside bits on each bank. No term is separate or uses just one bit on each side.

## A graph that realizes the changes

Use (3)–(4) with the original data coordinates. Change only the address inputs to the **first** copy. The formulas below are identities of the supplied function on all prices. Realize parity of two bits scaled by $P$ by the absolute value of their difference, and iterate within the blocks. Thus the signal denoted $`J_P`$ equals $`P J_*`$ at tests. Similarly take $`q_h=P\chi_h`$ by computing the two row parities per column and their parity for each $h$. These interpretations are needed only on the tests.

Form signals

```math
 \begin{aligned}
     D_h&=\tilde x_h-x_h,\qquad L=\sum_h |D_h|,\\[0pt]
     S_*&=\sum_h\left(2([D_h+q_h]_+-[q_h]_+)-D_h\right),\\[0pt]
     Q_j&=\min\{R-B,P/3-|J_P-jP|\}-L,\quad 0\le j\lt 2^b,\\[0pt]
     Z_j&=[S_*+Q_j]_+-[Q_j]_+ .                                            \qquad (16)
 \end{aligned}
```

For any fixed $`\gamma\gt0`$ add $`\gamma Z_j/\sqrt{p_i}`$ to address $`i=j\bmod d`$, for each $j$. At **every** raw price $`|S_*|\le L`$, by monotonicity and unit Lipschitz bound of the positive part. If $`R\le B`$, both positive parts defining $`Z_j`$ vanish. Otherwise $`\tilde x_h=x_h`$ for all $h$, so $`S_*=0`$. Thus every address delivered to the first copy is unchanged. Counting two positive parts per pair separately and one maximum per absolute value or minimum, the overhead beyond (4) is at most

```math
                 r+s-b+2m+4e+4\cdot2^b .                                  \qquad (17)
```

This includes every parity, the absolute values in $L$, the subtraction pairs and all the address choices. The shared data hinges are the same physical labels as in (3). There is no supplied discrete address.

On $`\mathcal L`$ the first copy is silent. At $o$ both positive parts in every $`Z_j`$ are strictly inactive. At every other setting, called ordinary below, $`R-B\gt P/3`$ and $`D_h=0`$. Exactly the pair at $`j=J_*`$ is active. Its contribution to $`Q_j`$ is zero because the two equal inputs use the same source. This kills any tie in the absolute values computing $L$ or the address. The analogous cancellation holds for $`q_h`$, with the strictly signed terms of $`S_*`$ transmitting $`\chi_h`$ to $`D_h`$. Through $`\tilde x_h`$ the active derivatives of $R$ again cancel. Hence the target gates $`g_h`$ have unchanged reference slopes and on ordinary settings

```math
                          v_{g_h}=\gamma \Phi_{:,h}.                         \qquad (18)
```

All the added gates have zero incoming differences at the reference and on $`\mathcal L`$, so none can calibrate. The old raw data gates still give (6), and are forced on every matching. All these statements hold for every choice of genuine incident words, since the only possible internal choices relevant to the extra paths have zero reverse incidence. The additional nonzero backward rows on ordinary settings are multiples of the selected address unit or a fixed address unit. The original rows inside the first copy are unchanged there. The polynomial line condition is preserved with at most $`d+r+s+N+1`$ additional lines per slot.

## What motion measures

Let $`p_{\rm exc}=(1+r)(1+s)2^{-r-s}`$ be the probability of the reference and exceptional corners combined. On any given bit flip, with probability at least $`1-2p_{\rm exc}`$ every assigned vector changes its line. For any fixed set of $k$ output directions, the span of those directions captures at most $`2k/d`$ of the ordinary address probability, counting ordinary and exceptional settings under the original uniform law and allowing another $`p_{\rm exc}`$ for the exceptions.

Even after separate subtractions a fixed low-dimensional approximation misses almost all settings. For one label, let $a$ be the fraction of settings on which its response, after any separate subtractions, lies within distance $`\gamma\sqrt d/8`$ of one fixed affine space of dimension $j$. Then

```math
                   a^4\le 4p_{\rm exc}+12/d+4j/d .                          \qquad (19)
```

Take two independent samples of each bank. All four corners belong to the good set with probability at least $`a^4`$ by two applications of Cauchy–Schwarz to its indicator. The four addresses from (14) are pairwise independent since each is a function of a sum of two independent block words modulo two. By a union bound the collision probability is at most $`12/d`$. Outside exceptions and collisions the alternating sum from (18) has norm at least $`\gamma\sqrt{2d}`$. Good corners put it within $`\gamma\sqrt d/2`$ of the linear direction space, hence its projection there has norm at least $`\gamma\sqrt d`$. For the ideal vector $`\gamma\Phi_{:,h}`$ the alternating sum has expected squared projection $`4j\gamma^2`$, by orthonormality and separate centering. Markov's inequality proves (19).

Thus extreme movement is possible with just $b$ bits specifying **all** ordinary directions together. This remains true when each physical maximum is paid for once. With the folded product as the supplied graph, the total stays $`6de+o(de)`$ at balanced sizes. With any supplied counting-size graph the expansion preserves the asymptotic budget. This distinction is essential.

## Near dependence and the omitted labels

At $`\gamma=1`$ the centered assigned aggregate differs from the orthonormal list (15) in summed squared function norms by at most $`6N p_{\rm exc}`$. Indeed before centering the two tables coincide off the exceptional set, have squared Frobenius norms at most $N$ and $`2N`$ there, and centering is a contraction. Thus its synthesis singular values differ from one by at most $`\sqrt{6N p_{\rm exc}}`$. Its scalar span has vanishing overlap with $W$ even in trace, since the projection onto $W$ of the entire list has squared norm sum bounded by the same error and the smallest singular value tends to one.

The omitted aggregate is the true table $`Z/4`$ minus the assigned one, where $Z$ is the orthonormal mixed sign table. In the ideal pair $`\gamma\Phi,Z/4-\gamma\Phi`$ the two spans have every principal cosine $`\gamma/\sqrt{\gamma^2+1/16}`$ by orthogonality. At fixed $`\gamma`$ the true pair differs in operator norm by $`O((1+\gamma)\sqrt{N p_{\rm exc}})`$ per list. The same cosines therefore hold up to $`o(1)`$, by normalizing the two Gram matrices and taking singular values of the normalized cross matrix. Equivalently the Gram matrices converge in operator norm to the indicated scalar multiples of the identity, whose inverse square roots are continuous there. The statement also applies to polynomially growing $`\gamma\ge1`$ by dividing both lists by $`\gamma`$ first. This permits near dependence at no comparison cost. It concerns the aggregate spaces, which can be smaller than the full spans of the individual scalar responses.

In fact the omitted **labels** include the original first-copy terms. Their sum is $`(M_w-M_o)`$ outside $`\mathcal L`$ and zero on it, before centering. This follows from the unanchored triangular pairing in [the parent equation (4)](https://github.com/amcnamara/research-complexity/blob/c4af289580a0276041083cf577ecb2ca30b82225/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/two-changing-banks/crossed.md#one-physical-graph) and the unchanged first input map. If $E$ is the scalar span of the omitted labels, projection of the centered first-copy terms gives

```math
          \mathop{\mathrm{tr}}(P_W P_E)
                       \ge N-16N p_{\rm exc}.                              \qquad (20)
```

Indeed each entry of $Z$ is approximated by four times the corresponding centered sum in $E$. The total squared residual is at most $`16N p_{\rm exc}`$. The same argument holds for the original [rare corner expansion](corners.md). In both cases the [parent angle proof (45)](https://github.com/amcnamara/research-complexity/blob/045dc46dc0f371c6a6c05674581ddcac9f98a8fc/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/matched-flips/angles.md) can start with the trace (20) instead of $`N-u=0`$, since the recursive inequality holds for any fixed target projector. Hence at polynomial line count a balanced tree of the omitted labels with $`O(G_{\rm total}\log^2 n)`$ nontrivial principal cosines above $`1-2^{-1/3}`$ forces $`\Omega(n^3/\log^{3/2}n)`$ total maxima. The principal cosines here are between the child spaces at merges, with exact intersections excluded. No uniform bound on them follows from the two aggregate spans.
