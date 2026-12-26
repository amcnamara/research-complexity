# Many simultaneous pivots in a conservative vector

**Claim.** Let $P$ independent fair bits feed one fixed increasing Boolean vector $F$. A coordinate is allowed at most $k$ essential inputs. Assume $`k\to\infty`$, $`k^2=\Theta(P)`$ and

```math
|F(x)|=c+2|x|\quad\text{on the entire cube}. \qquad (1)
```

Fix **one** set of required coordinates. Let $`\mathcal B`$ be the event that all required coordinates are high and at least $`P/8`$ present bits are pivotal for their conjunction. Here a present bit is pivotal if deleting it makes some required coordinate low. Then for all sufficiently large $k$,

```math
\Pr[\mathcal B]\lt\exp\left(-\frac{P}{k}\frac{\ln\ln k}{4096}\right). \qquad (2)
```

Take $`P=\Theta(v^2)`$ and $`k=\lceil Cv\rceil`$ for fixed $`C\gt0`$. This is $`\exp(-\omega(v))`$, contradicting [the necessary condition (14)](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/single.md#what-an-unrestricted-one-weight-escape-would-need) at linear enlargement. Coordinate supports can overlap arbitrarily. The proof needs no size bound on a description.

## Loss and the cost of conditioning

On a cube with $m$ free bits write $G$ for the **number of low required coordinates**. All restrictions used below fix some bits to constants. On each restricted cube (1) holds with a new offset. By monotonicity every insertion changes exactly two coordinates from zero to one. Thus $G$ is decreasing and changes by at most two on an edge. From the two extreme words the number of nonconstant outputs is exactly $`2m`$. Constants can be discarded on any cube containing a member of the event. A pivotal free input of a surviving word remains pivotal after further fixing other bits to their values in that word.

Use natural logarithms. For a nonempty family $`\mathcal A`$ on $m$ free bits let

```math
D=\ln(2^m/|\mathcal A|).
```

This is the relative entropy of its uniform law from the fair product law. Two elementary facts will be used.

* For any law $Q$ on $l$ bits and the fair law $U$, if $g$ changes by at most two per bit then

```math
|\mathbb E_Qg-\mathbb E_Ug|\le\sqrt{2l\,D(Q\Vert U)}. \qquad (3)
```

Indeed the martingale of successive conditional means under $U$ has increments taking two opposite values of magnitude at most one. Since $`\cosh t\le\exp(t^2/2)`$, the centered exponential moment is at most $`\exp(lt^2/2)`$. Jensen applied under $Q$ to the exponential divided by the likelihood ratio gives a bound $`D(Q\Vert U)/t+lt/2`$ on the mean difference, for $`t\gt0`$. Optimize and apply to both signs. The constant cases follow directly.

* Fixing a set $S$ to pattern $u$ lowers the deficit of the uniform family by exactly

```math
\ln\left(2^{|S|}\Pr_{\mathcal A}[x_S=u]\right) \qquad (4)
```

whenever the resulting family is nonempty. The remaining cube has $`m-|S|`$ free bits. Averaging (4) with the family's own pattern probabilities gives the relative entropy of that marginal from uniform.

## One scale

Let $M,K$ be positive real reference sizes with $`M/K=R=P/k`$, $`K\ge1`$. Suppose the actual number of free bits is at most $`2M`$ and all current supports have size at most $`2K`$. Every member of $`\mathcal A`$ satisfies the requirements and has at least $`M/16`$ pivotal free bits. Use a parameter $`A\gt0`$.

### Step 1. Fix patterns of excess density

Whenever some nonempty $S$ and pattern $u$ satisfy

```math
2^{|S|}\Pr_{\mathcal A}[x_S=u]\gt \exp(A|S|/K),
```

fix that pattern. Each such operation spends more than $`AR |S|/M`$ of the deficit by (4). The loop terminates. The pivot bound must still hold after the fixes. Below we ensure this by a **single cumulative bound** on the number of fixed bits divided by the reference size in their own round.

After termination every nonnegative function of at most $`2K`$ bits has expectation under the uniform remaining family at most $`\exp(2A)`$ times its fair product expectation, by summing over its support patterns. This applies separately to arbitrarily overlapping sets of inputs.

### Step 2. A uniform completion has many missing requirements

For a required output $h$ and an essential free input $i$, let $`d_{hi}=h(x_{i\gets1})-h(x_{i\gets0})`$. It is a zero-one function on at most $`2K`$ bits. Put

```math
I(p)=\sum_{h,i}\mathbb E_p d_{hi},
```

where the sum counts only required outputs and the product bias is $p$. For each input, the derivatives over **all** outputs sum to exactly two at every word. Thus $`I(p)\le 2m\le4M`$. On the surviving family each pivotal input contributes at least one unit. Step 1 gives

```math
I(1/2)\ge \exp(-2A) M/16. \qquad (5)
```

For $`0\le t\le1/(4\sqrt K)`$, compare biases $`p_\pm=1/2\pm t`$. On any particular pattern on $`b\le2K`$ bits, the geometric mean of its two probabilities is

```math
2^{-b}(1-4t^2)^{b/2}\ge 2^{-b}/2.
```

Indeed $`(1-4t^2)^b\ge1-4bt^2\ge1/2`$. Sum over the patterns with derivative one, retaining separate copies for each pair $`h,i`$. Cauchy gives

```math
I(1/2)^2\le4 I(p_+)I(p_-),\qquad
I(p_+)\ge 2^{-12}\exp(-4A) M .
```

Differentiating the finite product expectation gives $`-\frac{d}{dp}\mathbb E_p G=I(p)`$, since differentiating in each individual bias gives its expected discrete difference. Integrate from $`1/2`$ to $`1/2+1/(4\sqrt K)`$. Nonnegativity of $G$ gives the key lower bound

```math
\mathbb E_U G\ge\gamma\,M/\sqrt K,\qquad
\gamma=2^{-14}\exp(-4A). \qquad (6)
```

It is important that the same sum has an upper bound at the **opposite** bias, even if the required outputs change their pivotal inputs with context.

### Step 3. Exposing most bits must spend deficit

Choose a set of live bits of size $`l\le2pM`$ for a small retention rate $p$. Its complement will be exposed. For this step one may first discard at most half of the family, increasing the deficit by at most $`\ln2`$. Denote the resulting uniform law by $Q$ and its deficit by $`D'`$. The lower bound (6) remains a statement about the whole current cube, so the discard does not affect it.

Let $Y$ be the exposed bits, $`D_Y=D(Q_Y\Vert U_Y)`$ and $`D_y`$ the deficit of the remaining family on the $l$ live bits when $`Y=y`$. By (4),

```math
D_Y+\mathbb E_{Q_Y} D_y=D'.
```

Let $`g(y)`$ be the expected value of $G$ after completing $y$ by **uniform independent** live bits. It changes by at most two per exposed bit. On each conditional family $G$ vanishes, so (3) on the live cube gives $`g(y)\le\sqrt{2lD_y}`$ for each occurring $y$. Apply (3) also to the exposed marginal and use concavity of the square root. We obtain

```math
\gamma\,M/\sqrt K\le\mathbb E_U G
\le\sqrt{2m D_Y}+\sqrt{2lD'}
\le 2\sqrt{M D_Y}+2\sqrt{p M D'}. \qquad (7)
```

Suppose $`B\ge1`$, the deficit before the discard is at most $`BR`$, $`R\ge1`$, and set $`p=\gamma^2/(64B)`$. Then $`D'\le2BR`$, and the second term is at most $`(\gamma/2) M/\sqrt K`$. Therefore $`D_Y\ge\gamma^2 R/16`$. Some exposed pattern leaves a nonempty family of deficit at most $`D'-\gamma^2 R/16`$. If $`\ln2\le\gamma^2 R/32`$, the **net** deficit decrease, including the discard, is at least $`\gamma^2 R/32`$. The choice of live bits will ensure all retained words meet the next pivot bound.

## Iteration with one deficit budget

Assume contrary to (2) that the starting family $`\mathcal B`$ has deficit at most $BR$. Set

```math
B=\frac{\ln\ln k}{4096},\quad A=64B,\quad
\gamma=2^{-14}\exp(-4A),\quad
p=\gamma^2/(64B),\quad
r=\lceil64B/\gamma^2\rceil,\quad \eta=1/(128r).
```

Use sufficiently large $k$ so $`B\ge1`$. For $`0\le j\le r`$ let $`M_j=Pp^j`$ and $`K_j=kp^j`$. We have

```math
\gamma^2=2^{-28}(\ln k)^{-1/8},\qquad
r\ln(1/p)=O((\ln k)^{1/8}(\ln\ln k)^2)=o(\ln k).
```

Hence $`K_j\ge\sqrt k`$ throughout, $`\eta^2 K_j/\ln P\to\infty`$ uniformly and $`\gamma^2 R/32\ge\ln2`$ eventually. These estimates only require $`P=\Theta(k^2)`$.

In round $j$ use $`M=M_j`$, $`K=K_j`$ and Steps 1–3. Maintain the following invariants before Step 1.

1. The actual dimension is at most $`(1+\eta)^j M_j`$ and each support has size at most $`(1+\eta)^j K_j`$. These are below twice their reference sizes.
2. Every surviving word has at least $`u_j M_j`$ pivotal free bits. Start with $`u_0=1/8`$. If Step 1 fixes $`b_j`$ bits in total, take

```math
u_{j+1}=(1-\eta)(u_j-b_j/M_j).
```

At all completed rounds the deficit decreases, with Step 3 paying for its own discard. Including any current Step 1 fixes, (4) and nonnegativity of the remaining deficit therefore give

```math
\sum_{i\le j} b_i/M_i\le BR/(AR)=1/64 .
```

Fixing the $`b_j`$ bits can remove at most that many pivots from any surviving word. Immediately after the fixes we still have

```math
u_j-b_j/M_j\ge (1-\eta)^j/8-1/64\gt1/16 ,
```

using $`j\eta\le1/128`$. Thus Step 2 applies. This accounting uses only past rounds and the current fixes.

To implement Step 3, mark each remaining bit independently with probability $p$. Keep the marked ones live. With high probability the new dimension and all new support sizes meet invariant 1 for $`j+1`$. For each count the mean is at most $`(1+\eta)^j`$ times the next reference size. The probability of exceeding the specified bound is at most $`\exp(-\eta^2 K_{j+1}/3)`$ by the binomial upper tail, and there are at most $`2P+1`$ counts.

For any one surviving word, the marked pivotal count has mean at least $`(u_j-b_j/M_j)M_{j+1}`$. The chance of failing invariant 2 for that word is at most $`\exp(-\eta^2 M_{j+1}/32)`$ by the binomial lower tail. The expected fraction of failing words has this same bound. By Markov we can fix one marking meeting invariant 1 while losing at most half the family. Discard the failing words **before** selecting the exposed pattern. The pivot count on every remaining word then survives any compatible choice of that pattern. The selection in Step 3 is legitimate and pays the stated net cost. This proves the invariants by induction.

After $r$ rounds the total decrease is at least $`r\gamma^2 R/32\ge2BR`$, exceeding the entire initial deficit. This contradiction proves (2).

The logarithm in (2) is iterated. The argument does not identify the optimal exponent. It uses a single family under successive restrictions and never counts different witnesses as one conjunction.
