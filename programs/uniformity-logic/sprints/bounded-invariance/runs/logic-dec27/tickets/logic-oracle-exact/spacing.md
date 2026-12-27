# The space boundary for exact inspection

The [dyadic lower bound](exact.md#direct-access-still-costs-time) holds at **every sufficiently large row width**, so one may choose a different amount of padding for each width. This gives further consequences for the very same oracle $A$. Write $`\lambda(t)=\lceil\log_2(t+2)\rceil`$. Count cells per tape, including the query tape, through the accepting transition.

* **Checked cap.** There is a single fixed blank machine $V$ such that for every integer cap $h$ with $`h(t)/\lambda(t)\to\infty`$, exact acceptance at unary $t$ subject to $h(t)$ is outside deterministic polynomial time relative to $A$. The same holds with no check. All accepting runs of $V$ use $`O(\lambda(t)\log(\lambda(t)+2))`$ cells per tape.
* **Promised cap.** For every nondecreasing, unbounded, computable positive integer function $f$, there is a fixed blank machine $`V_f`$ hard for exact inspection whose accepting runs **all** use at most $`\lambda(t)f(\lambda(t))`$ cells per tape. No running-time bound on computing $f$ is assumed. The machine may depend on $f$. The oracle does not.
* **Logarithmic control.** A fixed logarithmic cap gives polynomial time per fixed description relative to every membership oracle.

The first two statements require different quantifiers. In the first, some positive rows may disappear under a particular cap. In the second, none of the represented positive rows disappear.

## Slowing the clock

Keep the raw words and row widths $k$ from the [original machine](exact.md#one-source-with-an-exact-clock). Take a positive integer function $d(k)$ bounded by $`1+\nu_2(k)`$, computable in $`O(k^3)`$ time and $`O(k^2)`$ space on unary input. First use equality, so that **every fixed positive integer** $D$ occurs infinitely often, at $`k=2^{D-1}(2i+1)`$ for $`i\ge0`$. Put

```math
j=\left\lceil k^2/d(k)\right\rceil,\qquad
t=2^j+2^k+\mathrm{val}(x).
```

Restrict to sufficiently large $k$ so $`j\ge k+1`$. Removing the leading power of two from $t$ recovers the old time $`2^k+\mathrm{val}(x)`$. This proves injectivity even when $j$ repeats or decreases. A time outside this image has no accepting run.

The machine still chooses $k$ in $2k+3$ steps, times the preparation with ten heads on the old intervals, and asks the same single raw question of length $`L=k^2+k+1`$. Change the countdown width to $j$. Use

```math
H'=(k+2)^{10}+L+2k+j+7,\qquad
t-H'=4u+r,\qquad 0\le r\lt 4.
```

The only change in fixed post-preparation time is the final underflow from $k+1$ to $j+1$. For all sufficiently large $k$, $`H'\lt 2^j`$ and $`0\le u\lt 2^j`$. The same $`2\,\mathrm{popcount}(u)+r`$ marks give exactly the stated time, including a legal terminal stay. Every other phase has its original cost. Preparation fits since even $`O(j^4+k^4)`$ work is $`O(k^8)`$, with $`O(j+k^2)`$ cells on each tape. The question, reply, countdown, setup, scratch, short unary delay and all destinations therefore fit a fixed $`Ck^2`$ per tape. In particular

```math
Ck^2 \le Cj\,d(k) \le Cj(1+\log_2 k),\qquad
\lambda(t)\ge j+1.
```

This proves the first space estimate. Each sufficiently large represented time is accepted precisely when its raw row is positive.

## Why a polynomial procedure fails

Suppose a correct cap-checked procedure for this fixed source takes $`O((t+1)^a)`$ time with $`a\ge1`$. Fix an integer $`D\gt a`$. On the infinitely many widths with $d(k)=D$, every run described above fits the cap for all sufficiently large $k$, since it uses at most $`CD\lambda(t)`$ cells per tape. This also handles the unrestricted problem.

Build a single deterministic procedure for the old exact slice. On these widths above a fixed threshold, convert the old unary time to the new one and invoke the supposed procedure. On other widths decide the old slice directly by enumerating its row, handling widths below the original start separately. The finite threshold may depend on the cap. No evaluation of an arbitrary cap is needed by this conversion.

Writing the new unary input takes at most $`2^j\,\mathrm{poly}(k)`$ time by binary counting. On every input of each selected block the total time is thus at most

```math
2^{aj+O(\log k)}=2^{(a/D)k^2+O(\log k)}
\lt L\,2^{k^2}/16
```

eventually. This contradicts the lower bound on more than half of **each** large block. A bound proved only at unspecified infinitely many widths would leave this step open.

## Meeting a promise everywhere

For the second claim, run one fixed computation printing $f(1),f(2),\ldots$ in delimited binary. On width $k$ simulate only its first $k$ steps. Let $b(k)$ be the last completely printed value, or one by default. The printing schedule is fixed, with at most one completed number per step. Thus $`1\le b(k)\le f(k)`$ and $`b(k)\to\infty`$. A direct simulation with output monitoring, capping at $k$ and elementary integer arithmetic fits the preparation bounds. Now choose

```math
d(k)=\min\!\left(1+\nu_2(k),\,\left\lfloor\sqrt{\min(k,b(k))}\right\rfloor\right).
```

Every fixed $D$ still occurs on all sufficiently late members of its old subsequence. Hence the time contradiction still applies. Meanwhile $`d(k)\le\sqrt{f(k)}`$. For all sufficiently large $k$,

```math
C k^2 \le Cj\sqrt{f(k)} \le j f(k) \le \lambda(t)f(\lambda(t)).
```

Choose that larger minimum width in the finite control, excluding smaller accepting runs entirely. The calculation of $d(k)$ and all tape routines can be fixed before this choice. This establishes the promise.

## The other side

For a given positive integer $c$ and a fixed description, constrain every move through time $n$ to the first $`c\lambda(n)`$ cells per tape. With one-sided unit moves from zero the visited set on each tape is a prefix. A cleared query tape starts again at zero and all visits before each clearing already passed the check. Store the pending bits and the next append position. The number of configurations is polynomial in $n+1$ per description, since all alphabets and the number of tapes are fixed and the combined contents have logarithmic length. Advance the reachable sets for exactly $n$ transitions, paying to rewrite and query each pending word on a reply. Discard illegal moves and never continue a halted path. This decides the cap-checked exact question in polynomial time per fixed source and also works under the corresponding promise. This argument uses charged query storage.

For comparison, [Chen, Müller and Yokoyama, Lemma 3.14, proof of part (ii), pp. 495–496](https://doi.org/10.1017/jsl.2024.44) use a second unary parameter for a logarithmic bound on combined work space, in a low-depth equivalence. Here the parameter determining the per-tape cap is the actual stopping time. The lower bound is relative to a specified recursive oracle and concerns unrestricted deterministic computation in polynomial time on a fixed slice.
