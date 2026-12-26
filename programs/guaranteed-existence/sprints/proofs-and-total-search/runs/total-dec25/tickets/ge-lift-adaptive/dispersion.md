# A sharp comparison for dispersed deficits

LIFT · candidate theorem · [notation](comparison.md)

There are two ways for a law to be expensive. If most heavy words reach the uniform control's cap, that cap suffices. If a nonconstant deficit is dispersed well enough across quadratic threshold sets, a score chosen from the deficit locations can be much more expensive. This gives a **strict leading separation** from the unrestricted fixed benchmark for a precisely defined restriction on the approximating laws. It also rules out using typical random deletions to get a single law at the fixed leading value.

## A deterministic test

Put $`A=H-\epsilon=221/400`$. For any $`Q\in\mathcal B`$ define the capped relative probabilities and their variation by

```math
 x_z=\min(Q_z,h)/h\quad(z\in C),\qquad
 \mu=\frac1m\sum_{z\in C} x_z,\qquad
 \Delta=\frac1m\sum_{z\in C}(\mu-x_z)_+ .
```

The capped mass is $`H\mu\ge A`$ because TV bounds all lost mass. In particular $`\mu\gt0`$. Let $`D=\{z\in C:x_z\lt\mu\}`$ and $`d=|D|/m`$. For all nonempty strict quadratic threshold sets $`S=\{z\in C:p(z)\gt0\}`$ define

```math
 L(D)=\max_S\frac{(d|S|-|D\cap S|)_+^2}{|S|}.
 \qquad (7)
```

The polynomial $p$ may use any fields and cross interactions. The empty deficit gives $`L=0`$. For a nonempty deficit there is a singleton threshold outside it, so $`L\gt0`$.

For the adaptive value $V$ in (1),

```math
 4 A b_n^2 V(Q)\ge 2A-1-H\Delta,\qquad
 \mu L(D)V(Q)\ge m\Delta^2 . \qquad (8)
```

**First bound.** At $`t=A/m`$, the shortfall of the clipped hit mass from $A$ is at most $`h\sum_z(\mu-x_z)_+=H\Delta`$ where the sum is over $C$. Miss mass is at most $`1-A`$. Apply (2) at this cap.

**Second bound.** Take $`\Delta\gt0`$. For $`\gamma=\Delta/(2\mu)`$ use coefficients $`c_z=d-\gamma-\mathbf1_D(z)`$ on $C$. Since $`\Delta\le d\mu`$, these are positive outside $D$ and negative inside it. Define the score

```math
 R(u)=\sum_{z\in C\setminus D} c_z\min(u_z,h)+\sum_{z\in D}c_z u_z .
```

Scores vanish on other cells. This is subadditive. The negative terms are linear, so at every input $`R(u)\le\sum_{z\in C}c_z\min(u_z,h)`$. At $Q$ equality holds because no deficit word reaches $h$. Thus $`R(Q)=hm(\Delta-\gamma\mu)=hm\Delta/2`$.

For a finite weighted component $u$, each set $`\{z\in C:u_z\gt t\}`$ for $`0\lt t\lt h`$ is a quadratic threshold or empty by taking logs. Its coefficient sum is at most

```math
 \sqrt{L(D)|S|}-\gamma|S|\le\frac{L(D)}{4\gamma} .
```

Integrate from zero to $h$. The price is at most $`h L(D)/(4\gamma)`$ for every weight and extends to limits by continuity. Dividing gives (8). There is no dependence on which labels produced $Q$.

## What a simultaneous example would require

For any sequence with $`b_n^2 V(Q)\to7/150`$, (8) forces

```math
 \liminf\Delta\ \ge\ \frac{2A-1-4A(7/150)}{H}
 =\frac{56}{16875},\qquad L(D)=\Omega(m/n). \qquad (9)
```

In particular a quadratic threshold of size at least order $`m/n`$ has unusually few deficits in the precise sense of (7). This condition is necessary. A large discrepancy on some threshold need not give a cheap law.

More quantitatively, restrict the infimum in $`A_n`$ to $`L(D)\le\ell_n`$ with $`0\le\ell_n=o(m/n)`$. The resulting adaptive leading coefficient, in units of $`1/b_n^2`$, is exactly $`21/442`$. The uniform control belongs to the restriction and proves the upper bound. For the lower bound it is enough to consider $`V(Q)=O(n)`$ by (3). Then $`\Delta\le\sqrt{\ell_n V(Q)/m}=o(1)`$ uniformly, and the first inequality in (8) applies.

## Random placement and the two orders on the same restricted ball

Let $`k=1+2n+\binom{2n}2`$, and take

```math
 \ell_n=(k+3)\log(m+1).
```

For any fixed multiset of heavy-cell probabilities, assign it to the $m$ heavy words by a uniform permutation. The TV distance is unchanged. The deficit set is now a uniform subset of its size. For $`n\ge3`$,

```math
 \Pr[L(D)\gt\ell_n]\le (m+1)^{-k-5}. \qquad (10)
```

Here are details independent of any sampling assumption on the labels. There are at most $`(m+1)^k`$ threshold sets. Each sign choice is a region of the arrangement of $m$ linear evaluation hyperplanes in coefficient space of dimension $k$. Zeros can be made strictly negative by a small decrease of the constant. Adding a hyperplane creates at most the number of regions cut out on it by the previous ones, giving the binomial sum through $k$ by induction. Subsets of size at most $k$ can be listed in $k$ slots with a padding symbol.

Sample independent Bernoulli variables of mean $d$ on $C$, then condition on their sum being $`md`$. This binomial mode has probability at least $`1/(m+1)`$, by the ratio of consecutive probabilities, with the deterministic cases immediate. For a fixed $S$ of size $s$ the unconditional lower-tail probability for a shortfall above $`\sqrt{s\ell_n}`$ is at most $`e^{-2\ell_n}`$. Indeed the log moment generating function of one centered Bernoulli variable has value and slope zero at the origin and second derivative at most $`1/4`$, the variance under exponential tilt. Sum the resulting quadratic bounds and apply exponential Markov with parameter $`2\sqrt{\ell_n/s}`$ in the lower-tail direction. Conditioning and union bounding prove (10).

Since $`\ell_n=O(n^3)`$, with the stated probability a profile with $`\Delta`$ bounded below by a positive constant has $`V(Q)=\Omega(m/n^3)`$. This includes the concentrated full deletions placed uniformly at random. Such a law can be realized by point labels. The large lower bound concerns this law alone.

**Same-domain comparison.** On the restricted ball $`L(D)\le\ell_n`$ the adaptive coefficient is $`21/442`$ while the fixed coefficient is still $`7/150`$. To see the latter, use the deletion and promotion test in [the fixed proof, (7)–(8)](https://github.com/amcnamara/research-complexity/blob/fc7e769ce2aab2a6a17b744871884ecd9065b868/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-mixtures/ceiling.md#the-loss-allowed-by-tv). Delete $`2j`$ distinct uniform heavy words and raise $`3j`$ uniform words of the second cell from $`h/3`$ to $h$ with $`j=\lfloor\epsilon/(2h)\rfloor`$. Condition the heavy subset on (10)'s good event. This event has positive probability and is invariant under all coordinate flips preserving the two parities, since they carry quadratic threshold sets to quadratic threshold sets. These flips act transitively on $C$. Thus the conditional probability of deletion for each heavy word is still exactly $`2j/m`$. When $`j=0`$ the law already has empty deficit.

The expectation of every wordwise score uses only these single-word marginals. It is unchanged even for scores with no lower bound. Equations (7)–(8) of the fixed proof therefore give the very same upper estimate on the restricted ball. The lower bound (2) is uniform. This proves a strict gap on the **same restricted family**, with no inference from a typical law to the unrestricted infimum.

**Even one orbit can exhibit an exponential separation.** Choose one of the good deletion sets above and any prescribed promotion set of size $`3j`$. Take as the whole domain only the images of this one law under the group of sign flips preserving both parities. Every image has the same discrepancy and the same positive limiting variation $`\Delta\to(4/225)(1-4/225)`$ because the capped heavy profile has just values zero and one. Thus the adaptive guarantee is at least order $`m/n^3`$ uniformly on this orbit. The point-mass list gives at most $`4m`$. Under a uniform group element each cell is transitive, so each heavy word has deletion probability $`2j/m`$ and each second-cell word has promotion probability $`3j/m`$. No independence is needed. The fixed leading term remains $`7/(150 b_n^2)`$ on this very orbit. This also explains why even exact sign symmetry cannot exchange the two optimizations.
