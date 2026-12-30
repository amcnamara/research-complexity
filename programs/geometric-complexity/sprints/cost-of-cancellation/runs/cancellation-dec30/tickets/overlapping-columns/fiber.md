# A single fiber of any small linear observation contains the simultaneous test

Use the **full** balanced fractional family $K$ in [the model](split.md). The weight interval is $[1-\delta,1+\delta]$ for any fixed $0\lt\delta\lt1$, with a common penalty above the largest total. There are $t$ selectors, $m$ payload labels in two parts and $n=t+m$. All three groups of selectors in the core and wings test and both payload sizes are bounded below by a fixed positive multiple of $n$. Constants here may depend on this proportion and the contrast. The core and two wings can be prescribed before anything else.

**Author lemma.** For sufficiently small $c\gt0$ and large $n$, give any linear observation $P_0$ of the price of rank
```math
                       k\le c n^2.                            \qquad (20)
```
There is one fiber of $P_0$ with the following tests, all together.

* At $\Theta(n)$ selectors, including $\Theta(n)$ in **each** of the three groups, there are ordinary blocks of $s$ left and $s$ right labels per selector, $s=\Theta(n)$. Blocks can depend on the selector. They are fixed before the assignments or the sampled weight matrix.
* With $h$ the number of all payload edges, there is a single set $`E\subseteq\{-1,1\}^h`$ of size at least $`2^{h-0.005s^2}`$. There is one matrix per sign vector, with
```math
       X(\sigma)=\mathbf 1+(\delta/2)\sigma+e(\sigma),\qquad\space
                    \|e(\sigma)\|_\infty\le 2^{-20}\delta.                        \qquad (21)
```
* At **each** such matrix every independent tuple of fractional assignments on the blocks has a completion in this same fiber. All crossings to the complementary labels pay the complementary endpoint. Thus for a word selecting just one tested selector with payload contained in its block, the loss is exactly the internal loss. At a fixed matrix these internal choices can vary simultaneously on both wings. Only the complementary payments are used to balance their effects on the observation.

The conclusion is for every observation, including one chosen from the given lifted system. Entries and singular values of the observation are unrestricted. A fixed weight matrix with no room to move could suffice for the selector part of the lemma. The weight cell is needed to constrain the numerical columns.

## Balanced coordinates from signs on a cube

The following elementary observation applies to any linear map $L$ of rank $b$ out of $\mathbb R^N$. Put $Z=L[-1,1]^N$. At every fixed $0\lt\epsilon\lt1$, the sign vectors have a class $\mathcal F$ with
```math
        |\mathcal F|\ge 2^N(1+2/\epsilon)^{-b},\qquad\space
        L\mathcal F\subset z+\epsilon Z                               \qquad (22)
```
for one $z\in Z$. Indeed take a maximal set in $Z$ with distances greater than $\epsilon$ in its own unit ball norm on the image. Its disjoint open balls of radius $\epsilon/2$ fit in $(1+\epsilon/2)Z$. Compare volumes and take a most populated covering ball. At rank zero take the whole class. This does not constrain the scale or conditioning of the map.

Use $N=tm$ coordinates for selector totals. Take $L$ to be the restriction of $P_0$ to those coordinates together with the $t$ sums of the totals within each selector. Write $V$ for its row space. In (22) take $\epsilon=1/4$, so
```math
                   |\mathcal F|\ge 2^N 9^{-(k+t)} .                    \qquad (23)
```
A set of coordinates is shattered if every sign pattern there occurs in $\mathcal F$. At least $`|\mathcal F|`$ sets are shattered, by the strengthened Sauer counting lemma. For completeness, split the family on the last bit and take the union and intersection of the two traces. Every set shattered by the union is shattered in the full family. Every set shattered by the intersection is shattered with the last bit appended. Induct on $N$, since the two new sizes sum to the old size. The empty family and the zero-dimensional case are immediate.

Among all $2^N$ sets, at most $2^N\exp(-c_0N)$ fail the following requirement for some constant $c_0\gt0$. In **each** prescribed group at least half its selectors have at least a quarter of each payload part present. Indeed in a uniform random set a particular selector fails with probability at most $2\exp(-\Omega(n))$ by the independent bit bound. Different selectors use disjoint bits. If half a group fails, a union bound over its sublists gives $\exp(-\Omega(n^2))$, as required. For small enough $c$ in (20), the lower count (23) exceeds the exceptional count. Choose a shattered set meeting the requirement. Trim to $s$ left and $s$ right coordinates at each good selector and zero elsewhere, retaining shattering. Here $s$ can be **any sufficiently small fixed positive fraction** of $n$ rounded down. Denote this set by $U$.

For every $v\in V$,
```math
                    \sum_{j\in U}|v_j|\space
                          \le 2\sum_{j\notin U}|v_j| .                \qquad (24)
```
Indeed choose two signs in $\mathcal F$ restricting to $`\mathrm{sign}(v)`$ and its opposite on $U$, breaking zero ties arbitrarily. Their half difference $d$ has $`\|d\|_\infty\le1`$ and $Ld\in\epsilon Z$. Hence $Ld=Le$ for some $`\|e\|_\infty\le\epsilon`$. Since $v\cdot(d-e)=0$, the active contribution is at least $`(1-\epsilon)\sum_U|v_j|`$, while the complementary magnitude is at most $`(1+\epsilon)\sum_{U^c}|v_j|`$. This proves (24). Importantly, $V$ includes **arbitrary constants per selector**. Thus (24) also holds after subtracting the mean of the complementary coefficients separately at each selector.

## Using complementary assignments to keep the observation fixed

At a matrix $X$ take as center the totals from half payments inside each block and its complement and whole payments to the complement on their crossings. On unused selectors take all half payments. Call the resulting visible price $w_0(X)$, affine in $X$. Changes on a block preserve its total, have each absolute coordinate at most $s$ and are supported on $U$. For any dual probe $v$ of the observation on totals, subtract its mean on each complementary part of the selector list, using **one mean over both shores together** at that selector. Call the resulting vector $\tilde v$. It lies in $V$, and this subtraction has no effect on balanced changes.

Both complementary shore sizes are at least $\beta n$ for some fixed $\beta\gt0$ independent of $s$ small. Inside each complement all changes of sum zero and coordinate magnitudes at most $a n$ are feasible, where $a=(1-\delta)\beta/16$. Indeed this is [the central cut calculation](../common-certificates/control.md) at `f0542890059f7167a35f5e8ed9f0a2192ce4b6e3`. A shore of smaller side size $b'$ has at least $\beta n b'/2$ crossing edges. The loss at half payments covers the possible decrease from these changes. The cut conditions suffice by the prefix support argument [for (1)](../continuous-walls/contact.md).

A feasible complementary displacement is $an/2$ times the sign vector of $\tilde v$ on each complement minus its own average, with the factor applied to the entire centered sign vector. Its evaluation is $an/2$ times the complementary absolute sum. Choose $s$ with $2s\le an/2$. Every change on the active blocks has evaluation of absolute value at most
```math
        s\sum_{j\in U}|\tilde v_j|\le 2s\sum_{j\notin U}|\tilde v_j|\space
                       \le\frac{an}{2}\sum_{j\notin U}|\tilde v_j| .   \qquad (25)
```
After applying the observation, the compact convex symmetric body of complementary displacements contains the negative image of **every** tuple of block changes by this support comparison in every dual direction. Thus the completions exist, always with observation $P_0 w_0(X)$. They may depend on the whole tuple. This is why full simultaneous freedom in the wings is useful.

## Keeping the same value as the matrix varies

Apply (22) again, now with $N=h$, the linear part of $X\mapsto P_0w_0(X)$ as $L$ and $`\epsilon=2^{-19}`$. Its rank is at most $k$. Since $s$ is already a fixed positive fraction of $n$, reduce $c$ in (20) so $k\log_2(1+2/\epsilon)\le0.005s^2$. Use this class as $E$. For each of its signs choose $u$ with $`\|u\|_\infty\le\epsilon`$ and $L(\sigma-u)=z$. Take $e(\sigma)=-(\delta/2)u$. This proves (21), stays inside the full contrast box and makes $P_0w_0(X)$ identical. Thus all completions work on **one** fiber. The observation may even mix weight coordinates and total coordinates. The [numerical proof](rank.md) deals with these constant-size perturbations by centering their effects over the subset queries.
