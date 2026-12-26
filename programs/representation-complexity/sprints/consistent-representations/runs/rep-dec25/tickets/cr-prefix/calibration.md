# Preparing calibration without the partition

Use the [physical experiment and notation](lower.md#model-and-notation). We will draw an unbiased estimator of a smooth coefficient only **after a singleton hit**. Its expected cost given a hit may diverge like $`1/p`$ at small positive mass. The probability of paying that cost is of order $p$.

## Split by two observable ratios

Drop site indices and put $`q=q_1`$, $`Q_t=q_t/\eta`$, $`s=Tp`$, $`A=Q_1/p`$. At $`p\gt0`$ let

```math
 a=q_2/q,\qquad b=q_T/(Tq),\qquad
 \ell=\lfloor T/3\rfloor,\qquad D=2q_{2\ell}-q_\ell-q_{3\ell}.
```

Use $`\lambda,\nu`$ for the slow and fast rates, respectively. For large $n$ they are distinct throughout the mass range. Write $`f(p,\gamma)=\lambda/p`$. From the oscillator equation,

```math
 \lambda=\frac{8(\arcsin\sqrt p)^2}{\gamma+\sqrt{\gamma^2-16(\arcsin\sqrt p)^2}},
 \qquad \nu=\gamma-\lambda,\qquad
 2 Q_t=1-e^{-\lambda t}-\frac{\lambda}{\nu-\lambda}(e^{-\lambda t}-e^{-\nu t}).
```

Thus $`f,A,Q_2/p`$ are smooth through zero with boundary values $`4/\gamma,c_1,c_2`$, where $`c_t=2(t/\gamma+(e^{-\gamma t}-1)/\gamma^2)`$. In particular $`q\asymp p`$, $`q_t\le Ctp`$ and $`\nu\ge 3/4`$. The [long second difference](../cr-early/acquisition.md#a-screened-sample-with-paid-inclusion-probabilities) at `f811b73867047803d167a13f3fec04392fc4fefd` satisfies

```math
 D=\eta J+e,\qquad
 J=\frac{\nu}{2(\nu-\lambda)}
         e^{-\lambda\ell}(1-e^{-\lambda\ell})^2,\qquad
 |e|\le C p n^{-6},\qquad J\le C s^2 . \qquad (4)
```

Indeed the omitted term in $D$ is $`-\eta\lambda e^{-\nu\ell}(1-e^{-\nu\ell})^2/(2(\nu-\lambda))`$, and $`\ell\ge8\ln n-1`$.

**Smooth split.** There is a smooth cutoff $`0\le\chi(a,b)\le1`$ equal to one at $`s\le1`$ and zero at $`s\ge2`$ on physical inputs. There are functions $`F_T(a,b),P_T(a,b),G(a,b,q,q_T)`$ with bounded values, gradients and Hessians uniformly in $n,T$ on their whole Euclidean spaces, satisfying

```math
 \frac{\eta J}{T^2 q}F_T=\chi p,\qquad
 \frac{P_T}{T}=\chi p,\qquad
 q G=(1-\chi)p . \qquad (5)
```

We may take all supports inside fixed compact sets. These are identities for positive mass. A zero-mass site never has a hit. We derive both small-mass formulas because (4) has an additive transient even when the intended signal is smaller.

### Choice of cutoff

As $n$ grows the ratio pair is uniformly close to

```math
 a_0(\gamma)=c_2/c_1,\qquad b_0(\gamma,s)=\frac{1-e^{-4s/\gamma}}{2s c_1}.
```

The error is $`O(p+1/T)`$ even on the unbounded range of $s$. Substitute $`\lambda T=f s`$ in the exact solution, use $`|f-4/\gamma|\le Cp`$, and bound the coefficient of the fast correction after division by $s$ by $`C/T`$. The removable value at $`s=0`$ is understood. The first coordinate has derivative strictly negative and bounded away from zero by the [short-time integral estimate](../cr-early/acquisition.md#common-physical-facts-and-a-way-to-weight-a-count). The second is strictly decreasing in $s$ with derivative negative even at zero. For $a$ near the physical range compute $`v=a_0^{-1}(a)`$ using a slightly enlarged damping interval. Smoothly interpolate from zero below $`b_0(v,5/3)`$ to one above $`b_0(v,4/3)`$. The compact gaps give the two claimed plateaux for large $n$. Extend smoothly with cutoffs outside a fixed neighborhood of possible ratio pairs.

### Small arguments

On $`1\le\gamma\le2`$, $`0\le s\le2`$ use $`p=s/T`$. The exact map $`(\gamma,s)\mapsto(a,b)`$ converges through two derivatives to $`(a_0,b_0)`$. For clarity, in $b$ the main quotient $`(1-e^{-fs})/s`$ equals $`f\int_0^1 e^{-vfs}\,dv`$. The correction after division by $s$ has factor $`f/T`$. The fast exponential absorbs up to two powers of $T$ from differentiation. This reasoning holds on a slightly larger rectangle using smooth continuation in $p$ near zero. Compare the [boundary calculation](../cr-timing/upper.md#short-shots) at `ad669091d733719af0f0b925e857553f11587bcf`.

The limiting triangular map has a Lipschitz inverse there, by first bounding the change in damping by the first coordinate and then the change in $s$ by both. Integration along segments preserves this lower Lipschitz bound up to a factor two for all large $T$. Hence the finite inverse exists and has bounded first and second derivatives by inverse differentiation. There is a uniform positive distance between the smaller image and the boundary of the larger image.

Use the **exact** recovered $s$ and damping to set $`P_T=\chi s`$, $`F_T=\chi A/(J/s^2)`$. The denominator extends smoothly and stays bounded away from zero there, since $`\lambda\ell=s f\ell/T`$ and $`\ell/T`$ is bounded away from zero. These give (5) by substitution. A smooth bump on the larger parameter rectangle, equal to one on the smaller, transported by the inverse and extended by zero makes these definitions global. Values on physical inputs beyond the smaller rectangle are zero whenever needed because of the common cutoff.

### Saturated responses

Using only the preceding inverse on arbitrarily large $s$ would lose derivative control. Instead use $`w=1/s\in[0,1]`$ for $`s\ge1`$. Introduce an auxiliary response $`R=Q_{1/(pw)}`$ allowing $w,p$ to vary independently. In this expression the slow and fast exponentials are $`e^{-f/w}`$ and $`e^{-\nu/(pw)}`$. They extend smoothly by zero across the faces where their exponent tends to minus infinity. In particular this gives bounded derivatives on a compact neighborhood of the indicated faces by extending the second exponential as zero if either argument is nonpositive. Here $R$ is bounded away from zero. In an auxiliary three-dimensional map use

```math
 (\gamma,w,p)\longmapsto
 \left(\frac{Q_2/p}{A},\ \frac{wR}{A},\ \frac{pA}{R}\right).
```

On physical inputs these are $`(a,b,q/q_T)`$. At $`p=0`$ the coordinates are $`a_0(\gamma)`$, $`w(1-e^{-4/(\gamma w)})/(2c_1)`$ and zero. The second has strictly positive $w$ derivative including at zero, since $`1-(1+t)e^{-t}\gt0`$ for $`t\gt0`$. The third has positive $p$ derivative. The map is therefore injective along the compact zero face and has nonsingular full derivative there. On a sufficiently small neighborhood it is injective with bounded inverse derivatives. Otherwise colliding preimages approaching the compact face would converge along a subsequence to a common point, contradicting local invertibility. All actual $`p\le n^{-1/2}`$ eventually lie in this neighborhood.

Recover $`R,A`$ using this inverse and set $`G=(1-\chi)R/(A q_T)`$. This gives the last identity of (5). Here $`q_T=\eta R`$ has a positive lower bound. As above use smooth cutoffs supported within the inverse chart and with $`q_T`$ bounded away from zero, equal to one for all these inputs. Extend by zero. On smaller $s$ the factor $`1-\chi`$ already vanishes. No calibration parameter is known to the experimenter.

## An unbiased coefficient after a hit

Conditional on a hit, $`p\gt0`$ and fresh shots are independent of the hit. Generate a vector with mean $`(a,b,q,q_T)`$. For $a$ run independent duration-one singleton trials until the first success, and for each such trial count one independent duration-two hit indicator. Return the sum of these indicators. For $b$ use a separate such waiting time. On each trial independently take a shot of duration $T$ with probability $`1/T`$, counting zero if skipped. Return the sum. These coordinates have the asserted means by the geometric mean waiting time $`1/q`$. Both have uniformly bounded fourth moments. Indeed for a waiting time $N$, $`\mathbb E N^j\le C_j q^{-j}`$, while the success probabilities in the two independent streams are $`q_2,q_T/T\le Cq`$. Condition on $N$ and use the first four binomial factorial moments. For the last two coordinates simply sample fresh bits. The vector has expected duration $`O(1/p+T)`$.

Apply the antithetic multilevel estimator of [Blanchet and Glynn, 2015, Theorem 1 and preceding construction](https://web.stanford.edu/~jblanche/papers/wsc15B_G_5_Revised.pdf#page=6). We give the needed moment proof because our functions have globally bounded second derivatives and the cost of one draw is random. For either function $F_T$ or $G$ write $h$ for its extension on four coordinates, ignoring unused ones. Starting with one independent $`h(X)`$, add $`\Delta_j/\pi_j`$ at an independently chosen integer $`j\ge1`$ of probability $`\pi_j\propto2^{-3j/2}`$. Using two fresh half-sample means $U,V$ from $`2^{j-1}`$ vectors each, take

```math
 \Delta_j=h((U+V)/2)-(h(U)+h(V))/2 .
```

The bounded Hessian gives $`|\Delta_j|\le C\|U-V\|^2`$. Independence and the fourth-moment bound give $`\mathbb E\Delta_j^2\le C2^{-2j}`$ by expanding centered fourth powers. Thus $`\sum_j\mathbb E\Delta_j^2/\pi_j`$ and $`\sum_j 2^j\pi_j`$ are bounded. The expectations telescope to $`h(\mathbb E X)`$ by convergence of sample means and boundedness. We have produced estimates $`\widehat F,\widehat G`$ of uniformly bounded second moments with the exact means in (5) and expected duration at most $`C(1/p+T)`$ together. The randomness in duration does not change the law of a completed vector. Levels are drawn before their samples.

Consequently $M$ duration-one trials at **each** site, buying this procedure independently for every hit, cost in worst expectation at most

```math
 n M+C M\sum_{p_i\gt0} q_i(1/p_i+T)\le C' n M, \qquad (6)
```

using $`\sum p_i=1`$ and $`T\le n`$. A fixed number of extra independent geometric waits per hit is included by increasing the constant. Empty sites trigger none of these calls. A rare site can have high conditional cost, which is why the unconditional stage budget matters.
