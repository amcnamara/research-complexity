# Sharing one packet at a time after averaging past receptions

**Candidate theorem.** For $K\le2$, arbitrary $N\ge K$, $L\ge3$ and arbitrary reception probabilities in $[0,1]$, the [true probability and the all-receiver redraw](fibers.md) satisfy $T\ge R$. This works over every finite field. The inequality is strict exactly when $N\gt K$, every $p_j\gt0$, and at least two $p_j$ are below one. In particular the averaged comparison survives at the very dimension where [the fixed pattern fails](../sb-volume/decoder.md#the-fixed-pattern-product-inequality-fails).

## An exact comparison for any dimension

For $0\le t\le N$ use the actual shared transmissions on the first $t$ positions. On the remaining positions use the redraw rule, sharing a row only when everyone receives it. The endpoints are $R$ and $T$. To advance by one position, condition as follows.

* Fix the current recipient set $J$. If it is all receivers, empty or a singleton, the two experiments have identical laws at this step.
* Fix all future reception masks and the values of future rows received by everyone. Project by their span, leaving dimension $d\le K$. Receiver $i$ has $b_i$ further independent private rows in this quotient. Leave their values random.
* Fix the projected first $t$ row values $X$, **without fixing their reception masks**. These masks remain independent between receivers and positions with the original probabilities. This uses the stated erasure law essentially.

For $i\in J$ and projected row $y$ put

```math
F_i(y)=\Pr[\text{the received rows of }X,\ y\text{ and } b_i\text{ private rows span}].
```

For $i\notin J$ let $H_i$ be the success probability without $y$. These probabilities average each user's independent past masks and private row values. Let $\mathbb E_y$ use one uniform row in the quotient. The conditional difference at this step is exactly

```math
\left(\prod_{i\notin J}H_i\right)
\left(\mathbb E_y\prod_{i\in J}F_i(y)-\prod_{i\in J}\mathbb E_y F_i(y)\right). \qquad (1)
```

Conditional independence given $y$ proves the first term. Giving the active users independent copies of $y$ proves the second. The dependence of future masks through whether a row is common has not been replaced by independent counts. The formula applies after the entire future pattern has been fixed.

## A common order in a plane

For $d=0$ there is nothing to test. For $d=1$ all nonzero $y$ guarantee success and zero can only be worse. For $d=2$ and $y\ne0$, let $n(y)$ count rows of $X$ outside the line through $y$. Given $y$, failure means missing every one of those rows and having every private row inside that line. Thus

```math
F_i(y)=1-q^{-b_i}(1-p_i)^{n(y)} .
```

Here $q$ is the size of the field and a zeroth power is one. Replacing $y=0$ by any nonzero $y$ can only help, even for fixed other observations. Hence every $F_i$ is nondecreasing in the same score, zero for the zero row and $1+n(y)$ otherwise.

For any two functions $f,g$ increasing in one score the covariance is half the mean of $(f(y)-f(y'))(g(y)-g(y'))$ for independent copies, hence nonnegative. The product of nonnegative increasing functions is increasing. Induct to get nonnegativity of (1), then telescope. [Ordered.lean](Ordered.lean) proves the covariance and product inequalities for a uniform finite sample with rational function values. The same identity applies to real probabilities.

## Strictness and equality

If some reception probability is zero, both sides vanish. If $N=K$, everyone needs every row. If at most one user can miss a row, its receptions are exactly the common ones, and once these span all users succeed. Equality follows in each case.

Otherwise choose distinct users $i,j$ with reception probabilities below one. Consider $t=0$ with everyone except $i$ getting the first row, everyone except $j$ getting the second, and every other row received by all. Condition on those last $N-2$ rows having rank $K-1$, a positive probability since $N-2\ge K-1$. This leaves dimension one. The inactive user $i$ can succeed with its one private row with probability $1-1/q$. Among the active users, $j$ needs the current row to be nonzero and all others have one private row as well. With one shared current row, their simultaneous success has probability $1-1/q$. With independent current rows the probability is $(1-1/q)(1-q^{-2})^{L-2}$. This is a strict gain on a positive-probability conditioning. All other terms are nonnegative for $K\le2$.

## What already fails at dimension three

In binary dimension three take the previous rows $(1,4,4,4,6,6,7)$, using the three-bit expansion of each integer. Take no private rows. For reception probability $1/10$ the success values at $y=1,2$ are $0.073441$ and $0.0837118$. At probability $9/10$ they are $0.998001$ and $0.9899982$. The order reverses. The active users can have precisely this prefix, for instance with one additional inactive receiver and no future rows. This defeats the common-order proof, without making the pair covariance negative. [order.py](order.py) computes both comparisons exactly and checks the plane formula and order on 1512 cases.

The argument uses a common matrix genuinely. Redrawing all occurrences, or simply applying Jensen to identical receiver probabilities, would lose the comparison with the specified $R$.
