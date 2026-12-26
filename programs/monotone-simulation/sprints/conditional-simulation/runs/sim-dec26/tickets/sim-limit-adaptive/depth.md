# Fixed guard depth and the size of the transition charge

Use [the same model](reached.md), with fixed depth $`h\ge2`$. Write

```math
M=(\log_2 N)^{h-1},\qquad q_0=\lfloor\log_2(M+1)\rfloor,\qquad K=2^q-1.
```

For $`1\le q\le q_0`$, depth $h$ itself suffices for the lower construction below. Under the premise of positive bands of $D$ weights, where $`KD=o(N)`$, there are finite laws of worst-case polynomial binary size with

```math
2\Pr(y(x)=f(x))-1=\Omega_h(KD/N),\qquad
\Pr(y(x)=1,\ y(x+e)=0)=\Omega_h(K/N). \qquad (15)
```

The first guarantee is on every word. The second is on every central edge, using the same draw at both ends. A fixed multiplier on the bound $`K\le M`$ is also allowed, with size degree and constants allowed to depend on it. This sharpens [the elementary comparison](calibration.md) in its depth dependence. That comparison gives explicit absolute constants and exact finite estimates.

For $`q=q_0+r`$ with $`r\ge1`$ and $`2^q`$ polynomial, a circuit distribution with depth-$`h`$ frozen tests can give actual drops of order at least $`rM/N`$ at every central edge. Here the distribution alone has mean acceptance $`1/2`$ everywhere. Mixing it equally with **any** successful law in the same budget preserves half the advantage and at least half the drop bound. The rationale for this distinction is that a large charge need not make the prediction good. For either construction the new estimate can replace (9) in [the additive obstruction](calibration.md#which-repairs-this-limits).

## An adjustable positive test

We need a fixed positive formula on independent slots of density $z$ whose acceptance $`F(z)`$ satisfies, for every fixed $a$ and $`|z-1/2|\le a/K`$ in the interior region $`[1/8,7/8]`$,

```math
F(z),\ 1-F(z)=\Omega_{a,h}(1),\qquad F'(z)=\Theta_{a,h}(K). \qquad (16)
```

Take $`\ell=\max(2,\lceil K^{1/(h-1)}\rceil)`$. The formula is an alternating tree with $h$ levels, ending with an OR at the root. All slots are distinct before substitution. Use the [earlier balanced tree calculation](../sim-limit-shallow/alternation.md#parameters-and-balance) at `9a99866c5e800af2857eca8ea9f3e911494447ee` with all interior scale factors one. Here the product input law will be exact for each fixed word.

At an AND let the rare value be one, at an OR zero. With bottom fan-in $`\ell`$, let $`u_1(z)`$ be $`z^\ell`$ or $`(1-z)^\ell`$ according to the bottom type. For $`2\le i\le h-1`$ put

```math
s_i=\left\lfloor\frac{\ell}{u_{i-1}(1/2)}\right\rfloor,\qquad
u_i(z)=(1-u_{i-1}(z))^{s_i}.
```

At the root put $`m=\lfloor 1/u_{h-1}(1/2)\rfloor`$ and $`F(z)=1-(1-u_{h-1}(z))^m`$. At $`1/2`$ the intermediate rare probabilities after the first are $`\exp(-\ell+o(1))`$ by induction, since $`\ell u_{i-1}(1/2)=o(1)`$. Thus the number of slots and gates is $`\exp(O_h(\ell))`$, polynomial by $`K\le M`$.

Here are details for uniformity in (16). On the stated window the bottom absolute logarithmic derivative has order $`\ell`$. Inductively if $`|(\ln u_i)'|=\Theta(\ell^i)`$ there, then

```math
|\ln u_i(z)-\ln u_i(1/2)|=O(\ell^{i-h+1}).
```

For $`i\lt h-1`$ the ratio to the central probability therefore tends to one uniformly as $K$ grows. The next absolute logarithmic derivative is obtained by multiplying by $`s_{i+1}u_i(z)/(1-u_i(z))=\Theta(\ell)`$. At $`i=h-1`$ the ratio remains between positive constants. Now $`mu_{h-1}(z)=\Theta(1)`$ and $`F'(z)=m(1-u_{h-1}(z))^{m-1}u'_{h-1}(z)`$, giving (16). The last block is an AND with positive derivative. For bounded $K$ continuity and strictly positive derivative inside the compact region give the same conclusions after changing constants.

## One ordered family in a single draw

Write $`p=W/N`$ for the density of the input and $`c_j=j/(K+1)`$ for $`1\le j\le K`$. For each slot independently sample a uniform input position and an integer $u$ uniform on $`[1,2(K+1)]`$. To form test $`A_j`$ use one if $`u\le K+1-j`$, the sampled input bit if $`K+1-j\lt u\le 2(K+1)-j`$, and zero otherwise. Use the **same** choices for all $j$. For every word in a fixed draw the tests are nested decreasingly in $j$. For each fixed word and $j$ the slots are independent and have density $`(1+p-c_j)/2`$. Let $T$ count true tests. Then

```math
F_j(W)=\Pr(T\ge j)=F((1+W/N-c_j)/2),\qquad F_0=1,\quad F_{K+1}=0.
```

Here the two endpoint definitions replace the formula. For a fixed $j$ this probability is increasing in $W$. Every $`A_j`$ is depth at most $h$ after all substitutions.

Use $q$ NOTs to recover $T$ by binary search. Let the first $i$ answers represent $z$ in binary, $`P=2^i-1`$, $`d=2^{q-i-1}`$. Their complemented bits represent $`P-z`$. The next guard is

```math
\bigvee_{s=0}^P \left([P-z\ge P-s]\land A_{(2s+1)d}\right). \qquad (17)
```

The comparisons on the complemented bits are positive. After freezing **any** prefix this equals $`A_{(2z+1)d}`$ by nesting. Thus an auxiliary description of depth $h$ is valid, including at unreachable prefixes. The search invariant is $`2zd\le T\lt 2(z+1)d`$. Each answer halves the interval. At the end select $`T=t`$ by $`A_t`$ and the positive comparison of the complement value with $`K-t`$, using $`A_0=1`$. All weights in these binary counting tables are at most $K$, repeated wires are allowed and the $K$ formula copies have polynomial total binary cost. The final positive branch answers add at most $`K+1`$ copies of the band and weight-test cost.

## Comparison law at depth $h$

Draw a common independent uniform quantile $U$ and set $`T^*(W)`$ to the largest $j$ with $`U\le F_j(W)`$. This has exactly the law of $T$ at each word. Since only finitely many rational probabilities occur, a uniform integer over a common denominator divided by that denominator realizes the quantile, with $`0\lt U\le1`$. Equivalently store just the finite table of weight thresholds
$`L_j=\min\{W:U\le F_j(W)\}`$, with empty minimum $`N+1`$. The choice is external to the circuit. The circuit uses the integer thresholds only.

Use [the same fair comparison and side choice](calibration.md#comparison-with-a-synthetic-count), comparing $`T^*(W)`$ to $T$. In bucket $t$ the cut is $`L_t`$ or $`L_{t+1}`$. The unmodified mean is $`1/2`$ by exchangeability. Formula (10) there holds verbatim.

For each word take $j$ closest to $p$ in the sense of minimizing $`|c_j-p|`$ over $`1\le j\le K`$. This distance is at most $`1/(K+1)`$. For offsets in weight of at most $`D+1`$ inside the cube, the arguments of $F$ for $j$ are within a constant times $`1/K`$ of $`1/2`$ and in $`[1/8,7/8]`$ eventually. This also holds for $`j-1`$ when $`j\ge2`$. Indeed for the latter the distance between $p$ and $`c_{j-1}`$ is at most $`2/(K+1)`$ and if $`j\ge2`$ then $`K\ge3`$.

Two consequences of (16) are useful.

* $`\Pr(T=j-1)=F_{j-1}(W)-F_j(W)=\Omega(1)`$ by integrating across a gap of $`1/(2(K+1))`$ in the argument, or by the upper bound away from one when $`j=1`$. Even replacing $W$ in the first term by $`W-D`$ and in the second by $`W+D+1`$, when defined, leaves a constant gap, since $`KD=o(N)`$.
* For a step of $s$ weights on either side, $`1\le s\le D+1`$, the increase of $`F_j`$ is $`\Theta(sK/N)`$ by the derivative estimate.

For (10) take $`T=j-1`$ and strict mode. The probability that $`L_j`$ is in the desired $D$-weight interval is the corresponding increase of $`F_j`$, independently of $T$. If $`W\gt N-D`$ and the label is one, take $`T=K`$ and strict mode instead. Its probability is bounded below since $`F_K(W)`$ is bounded away from zero there. For $`W\lt D`$ and label zero take $`T=0`$ and inclusive mode, using $`1-F_1(W)`$. These cases establish the first part of (15).

For a central edge the probability $`A_j`$ switches from zero to one equals $`F_j(W+1)-F_j(W)`$ since each sampled test is increasing. Independently, with probability bounded below the quantile lies in

```math
F_j(W+D+1)\lt U\le F_{j-1}(W-D).
```

The synthetic bucket then stays $`j-1`$ throughout this padded interval. In inclusive mode the unmodified answer falls from one to zero, and neither band choice changes either endpoint. This proves the second part of (15). In particular one can force $`R=\Theta(K)`$ through the entire range $`K\le M`$.

## Additional NOTs beyond the first search

Now use $`q_0`$ initial tests as above with $`K_0=2^{q_0}-1=\Theta(M)`$. Let their bucket be $t$. For each of $r$ further tests take a **fresh** independent ordered family $`B_1,\ldots,B_{K_0}`$ with these parameters and query $`B_{\min(t+1,K_0)}`$. Implement it by OR over $`s=0,\ldots,K_0`$ of

```math
[K_0-t\ge K_0-s]\land B_{\min(s+1,K_0)}.
```

The first comparison again uses the initial NOT outputs. All later answers are ignored by the test. Freezing a prefix leaves exactly one of the depth-$`h`$ functions. Output the parity of the $r$ new answers or its complement by a fair external coin. Both polarities of each answer are available at the input and output of its NOT. Maintaining both parities by AND and OR uses $`O(r)`$ further positive gates. This gives mean $`1/2`$ on every word.

At any central edge choose the nearest $j$ for the initial grid. With probability bounded below the first search returns $`j-1`$ at **both** ends. Indeed the lower bound $`F_{j-1}(W)-F_j(W+1)`$ follows from monotonicity and the gap above. On this event each new test independently switches with probability $`\Theta(M/N)`$, and $`rM/N=o(1)`$. Exactly one switches with probability $`\Omega(rM/N)`$ and the coin makes this a drop half the time. Integrating over the pool gives $`R=\Omega(rM)`$. All size bounds remain polynomial.

For any fixed $`\epsilon\gt0`$, if $`q\ge(1+\epsilon)q_0`$, this matches [the upper bound](influence.md) up to constants. In the intervening range the lower order $rM$ and upper order $`\min(2^rM,qM)`$ can still differ when $r$ grows but $`r=o(q_0)`$. The [first-difference argument](levels.md) closes this gap for the transition count. At depth one the upper order $q$ follows directly from (13) and is attained by parity of $q$ distinct raw pool bits with a fair choice of polarity. These last examples establish sharpness for transition counts in the indicated regimes. They do not establish that every successful construction pays that price.

## Checks

[Nested.lean](Nested.lean) verifies selection by complemented prefix, the interval update, the constant synthetic bucket on a padded range and the cut-crossing identity. The [Lean setup](reached.md#verification) applies and the four printed axiom sets use only propext, Classical.choice and Quot.sound. Run `python3 nested.py` for [exact finite checks](nested.py) of 2,046 binary searches, 17,976 slot outcomes and 72,560 synthetic comparisons, with all distinct quantile breakpoints of a small depth-two example. The derivative, probability and circuit size bounds are hand proofs.
