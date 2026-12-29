# A stronger lower bound for fixed Boolean questions

Use the [same hidden triple, exact answers and total candidate budget](pools.md). Suppose the Boolean functions are fixed in advance. Verification may still depend on their answers and stop on success. For $`1\le L\le 2^n-3`$, write $`q`$ for the number of questions. Then

```math
n-\log_2(3L)\ \le\ Rq+1.1\sqrt q,
\qquad 4.0672\lt 1/R\lt4.0673.
```

For $`L=n^2`$ this gives a leading coefficient strictly above four. The proof charges only the recovery of **one** true word. It does not require outputting an intersecting family, identifying the triple, or using a common witness for the actual replies.

All entropies and logarithms below are in bits except where $`\ln`$ is written. Put $`r=237/1000`$ and let $h$ be binary entropy. For $`-1\le u\le1`$ put

```math
a=\left(\frac{1+u}{2}\right)^3,\qquad
b=\left(\frac{1-u}{2}\right)^3,\qquad
g(u)=(a+b)h\left(\frac{a}{a+b}\right),
\qquad R=1-h((1+r)/2)+g(r).
```

Here $u$ is a signed bias. The two cubes are the probabilities of a forced plus or minus sign on three independent draws. The parameter $r$ is just one convenient numerical choice.

## From a list hit to a logarithmic charge

Remove identical questions by replaying the same reply. It suffices to prove the bound for the resulting length, since the right side is increasing. Write $`c(x)\in\{-1,1\}^q`$ for the answer string of one word $x$. The strings can coincide for different words. Define $D(x_1,x_2,x_3)$ as the set of reply strings whose sign in each position occurs on at least one of the three words.

For every $y$ collect in $T(y)$ all names attempted on the negative verification continuation, using the fixed string $y$. Truncate at the budget and pad or ignore unused questions. If $`y\in D(x_1,x_2,x_3)`$, then $T(y)$ must contain one of the three names. This holds **even allowing repetitions** among them. Otherwise pad their set outside $T(y)$ to three distinct names and use $y$ on the queried functions. This is possible because $`2^n-L\ge3`$. Any unqueried function can be answered at a fixed member of the padded set. The same reasoning applies if a negative continuation appeared infeasible before truncation. The proposed failure would make it feasible.

Let $P$ denote any probability law on names, and draw $`X_1,X_2,X_3`$ independently from it. Set $`M=\max_i P(X_i)`$. For **any** probability law $B$ on reply strings independent of the draws,

```math
\mathbb E\left[\frac{B(D(X_1,X_2,X_3))}{M}\right]\le3L.
```

Indeed fix $y$. On the event $`y\in D`$ at least one draw belongs to $T(y)$. Upper bound the indicator divided by $M$ by the sum of the three hit indicators divided by the corresponding $`P(X_i)`$. Each term has expectation at most $L$. Average over $B$. This inverse-mass weighting will let us use highly nonuniform laws on names.

Take $B$ to be the product law whose plus probability at position $j$ is $`a/(a+b)`$ evaluated at $`u_j=\mathbb E_P c(X)_j`$. At a mixed position either answer is possible and there is no cost. At a unanimous position the contribution to $`-\log_2 B(D)`$ is the negative logarithm of the probability of the required answer. Its expectation is exactly $`g(u_j)`$. Even at bias of magnitude one the mass is positive almost surely. Jensen's inequality gives

```math
\mathbb E[-\log_2 M]\le \log_2(3L)+\sum_{j=1}^q g(u_j).\qquad (1)
```

The product on replies uses fixed questions. The uniform law on names already gives $`q\ge4(n-\log_2(3L))`$ by $`g(u)\le1/4`$, proved below. We can make the charge smaller by paying a little of the entropy of the names.

## Conditioning on a noisy copy

Draw one name $X$ uniformly and form $`Z_j=c(X)_j E_j`$, where the independent signs $E_j$ are independent of $X$ and have mean $r$. This is a proof device. Nobody observes $Z$ in the task.

For each $Z$ take the conditional law of $X$ given $Z$ as $P$ in (1), resampling the three names independently given $Z$. The law of each pair $`(X_i,Z)`$ is the original law of $`(X,Z)`$. With $`p=(1+r)/2`$, put $`V_i=-\log_2\Pr(Z\mid X_i)`$, evaluating the conditional probability at the drawn values. Each $V_i$ has mean $`q h(p)`$ and variance $`q p(1-p)\log_2^2(p/(1-p))`$, since its marginal law is a sum of the independent noise costs. Bayes' rule gives

```math
-\log_2 M=n+\log_2\Pr(Z)+\min_i V_i.
```

Use $`H(Z)\le q`$ and bound the expected shortfall of the minimum from the common mean by the sum of the three expected absolute deviations. Each is at most the corresponding standard deviation. Thus

```math
\mathbb E[-\log_2 M]\ge n-q(1-h(p))-1.1\sqrt q.\qquad (2)
```

No independence of the three costs is needed.

For coordinate $j$, condition first on every noisy sign except $`Z_j`$. Let $x$ be the conditional mean of $`c(X)_j`$. After seeing sign $`s\in\{-1,1\}`$ at $j$ its conditional mean becomes $`(x+sr)/(1+srx)`$, with probability $`(1+srx)/2`$. The following one-coordinate inequality therefore gives $`\mathbb E\,g(u_j)\le g(r)`$.

```math
\sum_{s\in\{-1,1\}}\frac{1+srx}{2}\,
g\left(\frac{x+sr}{1+srx}\right)\le g(r)
\quad(-1\le x\le1).\qquad (3)
```

Combining (1), (2) and (3) proves the bound. The noisy copy and the inverse mass in (1) avoid any assumption that the fixed functions produce independent columns on a random word.

## The one-coordinate calculation

The function $g$ is even, nonincreasing on $[0,1]$ and concave on $[0,0.37]$. Here are details for both shape assertions. Set $`F=(\ln 2)g`$, $`v=(1+u)/2`$ and $`H(v)=(\ln 2)h(v)`$. Differentiating $`F=(a+b)\ln(a+b)-a\ln a-b\ln b`$ twice on the interior gives

```math
F''(u)=\frac32\big(\ln(a+b)+3H(v)\big)
-\frac94\,\frac{1-u^2}{1+3u^2}.
```

Since $`H((1+u)/2)\le\ln 2-u^2/2`$ by its second derivative and $`\ln(1+3u^2)\le3u^2`$, the first term is at most $`(3/2)(0.7+1.5u^2)`$. At $u=0.37$ this is strictly less than the subtracted quantity, which decreases on the interval while this upper bound increases. Hence $F$ is concave there, and $`F'(0)=0`$.

For $`0.37\le u\lt1`$, write $`w=(1-v)/v`$. The derivative divided by $`3v^2/2`$ equals $`\ln(1+w^3)-w^2\ln(1+w^{-3})`$, at most $`w^2(w-\ln 2)\lt0`$. Continuity includes the endpoint. This proves the assertions and the bound $`g(u)\le g(0)=1/4`$.

By symmetry in (3) take $`x\ge0`$. For $`0\le x\le0.14`$, both updated biases have absolute value at most $`(0.14+r)/(1+0.14r)\lt0.37`$. Their weighted mean **in absolute value** is exactly $r$ since $`x\lt r`$. Apply concavity and evenness. For $`x\ge0.14`$, the positive observation has probability at least one half and updated bias at least $`(0.14+r)/(1+0.14r)\gt0.36`$. Therefore the left side of (3) is at most $`(g(0.36)+1/4)/2\lt g(r)`$. This proves (3).

[constants.py](constants.py) checks the numerical comparisons, including $`g(0.36)\lt0.157`$, $`g(r)\gt0.20496`$, the deviation constant and the interval for $1/R$. It uses exact fractions and bounds natural logarithms of arguments $t\ge1$ by summing $`2\sum_{j=1,3,\ldots,161} y^j/j`$ with $`y=(t-1)/(t+1)`$ and bounding the tail by $`2y^{163}/(163(1-y^2))`$. For $`0\lt t\lt1`$ use reciprocation. Run `python3 -B -Werror constants.py` here.

This argument is a hand proof with checked rational inequalities. It does not give (3) for an adaptively chosen next question dependent on the observed reply path. The [adaptive lower bound](pools.md) handles that regime separately.
