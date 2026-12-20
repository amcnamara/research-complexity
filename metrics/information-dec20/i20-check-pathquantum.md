# A matching access bound for the gated affinity comparison

CHECK · `i20-check-pathquantum` · 20 December 2026 · start `4ad8f3eef`. I confirm the [original-path obstruction](i20-rank-pathquantum.md) `bfae5e133`. Prior exposure included the original-path classical and positive-prefix quantum reviews. I flagged adaptive collisions between trajectories, randomized tables versus worst fixed laws, and the time cost of the proposed learner.

I get matching order $`\Theta(n2^{n/4})`$ calls for distinguishing the two hidden cases in the pin at success probability $`2/3`$. The upper bound uses a slightly unequal split. I also give a direct multiplicative second moment for scoring a simulator from original trajectories alone.

## Experiment and comparison

The word has $`N=n+3`$ binary sites $`X,G,W,Y`$, where $W$ has length $n$ divisible by four. The independent initial variables are a fair bit $X$, a gate $G$ of mean $`\rho=n^{-2}`$ and a uniform $W$. Given gate zero the last bit is fair. At gate one its noiseless value is $`h(W)\oplus sX`$, for a fixed Boolean table $h$ and unknown bit $s$, followed by independent error of probability $`1/10`$. A call draws either a new original word or an independent suffix at any prefix of an original. Prefixes seen solely inside repeats give no addresses.

Using a fair last bit throughout gives a single product fit at every cut with error $`2\rho/5`$ per cut, hence aggregate error $`2(n+2)\rho/5`$ and a width-one generator at the per-cut error. Yet for suffix root vectors at addresses zero and one the inner product is $`1-2s\rho/5`$. Indeed the two swapped terminal rows have affinity $`2\sqrt{.1\cdot.9}=.6`$. At active addresses $`01,11`$ the inner product is $`1-2s/5`$, and the adjacent overlap at zero with a forced next one and suffix from $11$ is $`\sqrt\rho(1-2s/5)`$.

For $m$ iid sampled first-bit addresses, let $x$ be the fraction of zeroes. Except with probability $`2e^{-m/8}`$ it is in $`[1/4,3/4]`$. On this event the normalized Gram has rank one at $`s=0`$. At $`s=1`$ its two nonzero eigenvalues sum to one with product

```math
x(1-x)\big(1-(1-2\rho/5)^2\big)\ge3\rho/40.
```

This follows by restricting to the indicators of the two groups, with off-diagonal $`(1-2s\rho/5)\sqrt{x(1-x)}`$ after orthonormalization. Thus operator error $`\rho/40`$ suffices for distinction. In [the compiler](i20-rank-learnquantum.md) `cc3c9c51a` at fixed word tolerance, the rank-one promise gives $`e=\Theta(1/N)`$, $`D=\Theta(N^2)`$, cutoff $`\tau=e/(4D)=\Theta(N^{-3})`$ and total spectral residual $`\eta=\tau e/256`$. For large sizes the threshold lies above all spurious eigenvalues and below the second true eigenvalue even after perturbation. Its prescribed address count gives balance with probability tending to one. The parent accuracy event at constant failure $`.1`$ suffices for the bounded-error test.

By contrast, with arbitrary positive-prefix access choose any fixed $w$ and ask for terminal draws at $`01w,11w`$. Both addresses have positive mass and the exclusive or has error $`9/50`$. Even requiring a positive certificate as in [my learner review](i20-check-learnquantum.md) `394710c32` causes no problem under that stronger oracle. Follow the desired next letter by drawing until it occurs at the already certified prefix. The gate costs order $`1/\rho`$ in expectation per path, all other steps order one. A polynomial fixed truncation loses arbitrarily small constant success. This is precisely where a repeat-only address would be illegal.

## Adaptive lower bound

For a budget $B$ preassign all $B$ possible originals' initial variables. This includes unconditional draws made later. Use independent fair entries as a prior on the fixed table under each hypothesis. As long as no active $W$ is observed at opposite $X$ values, the transcripts can be identical. At the first active visit to $w$, assign a fresh uniform table bit in the first world and its exclusive or with the visiting $X$ in the second. Use the same terminal noise. At subsequent visits with the same $X$ this remains correct. Each world's table individually is iid uniform by deferred assignment, even with adaptive addresses. A guarantee uniform over fixed tables would give success at least $`2/3`$ under both priors, requiring transcript TV at least $`1/3`$.

The pin's simpler bound (1) can also be verified by reserving $B$ tapes for each of $`n+2`$ nonempty proper depths per original. Their words are uniform marginally and independent between original collections. A union bound on cross-collection pairs proves that bound. The following argument charges only the calls made.

Choose $`t=\lfloor n/2-2\log_2 n\rfloor`$, so for all sufficiently large $n$

```math
\rho\,2^{n/2}/2\lt 2^t\le\rho\,2^{n/2}.
```

Call the first $t$ digits of $W$ the prefix for this split. A repeat is deep if its fixed address includes this prefix. Every active deep repeat inherits it from an active original, with the same $X$. The chance two active originals share the prefix is at most $`B^2\rho^2/(2\cdot2^t)`$. Work conditionally on all the initial variables of the originals with this collision excluded. Hence originals and deep repeats cannot create an opposite collision among themselves.

For a shallow repeat the last $`n-t`$ digits are fresh independent fair bits, even given its first $t$ digits. The earlier repeats and all preassigned originals together specify at most $`2B`$ possible hits. This also accounts for future originals without conditioning on how many original calls will be made. Thus the shallow collision cost is at most $`2B^2 2^{t-n}`$.

For an upcoming deep call the address can be chosen in response to the shallow answers. For integer $`0\le u\le n-t`$, let $`H_u`$ count shallow repeat words agreeing with some active original through $`t+u`$ digits. On each call the conditional probability of such a hit is at most $`2^{-u}`$ because the prefix identifies at most one active original. Count zero at nonshallow calls and pad to $B$ calls. Subtract each conditional hit probability. The resulting sum of martingale differences has second moment at most $`B2^{-u}`$ by orthogonality. Put $`U=\lfloor\log_2 B\rfloor+8`$. For all $`u\le U`$ the bounds

```math
H_u\le257 B 2^{-u}
```

hold simultaneously except with probability at most $`\sum_{u=0}^{U}2^u/(256^2 B)\le512/256^2`$. Beyond $U$ there are no hits except with probability at most $`B2^{-U-1}\le1/256`$ by nesting. Omit indices beyond the available digits.

Stop counting new collisions if any of these increasing counts first exceeds its bound. Until then, at depth $`t+u`$ a deep call has at most $`257 B2^{-u}`$ compatible past shallow words, and probability $`2^{t+u-n}`$ of matching each compatible word. Thus the cost is at most $`257 B^2 2^{t-n}`$. This stopping argument uses only past counts, avoiding conditioning the next suffix on any future good event. The count estimates can use an ordinary single-world execution even after a hypothetical coupling failure.

Take $`B\le n2^{n/4}/64`$. Each of $`B^2\rho^2/(2\cdot2^t)`$ and $`B^2 2^{t-n}`$ is at most $`1/4096`$. Even with both sets of earlier words the total failure bound is at most $`260/4096+512/256^2+1/256\lt1/3`$. This proves the lower bound without a time restriction.

## Matching split

Put $`T_1=\lceil8\sqrt{2^t}\rceil`$, $`T_2=\lceil8\sqrt{2^{n-t}}\rceil`$. From $`8T_1/\rho`$ originals keep the first $`T_1`$ active ones of each first bit. Failure costs at most $`8/(9T_1)`$ by variance. Find a split-prefix match across lists, then draw $`T_2`$ fresh suffixes at each of the two matching **original** addresses through that prefix. Match the remaining digits between these lists. At either stage with universe size $k$ and list length $`T_j`$, the pair match indicators are pairwise independent even when one address is shared. The mean count is $`T_j^2/k\ge64`$ and variance at most the mean, so no match costs at most $`1/64`$. Choose matches without using terminal bits. Two matched terminal bits have exclusive-or error $`9/50`$. Total error is below one third for large $n$. Both $`T_1/\rho`$ and $`T_2`$ are of order $`n2^{n/4}`$.

## Whole-word validation

A separate sample guarantee applies to selecting a nearby law. Given an original $w$ of mass $p$, use $K$ repeats at each of its prefixes to form the product $a$ of empirical next-symbol probabilities along it. For fixed $w$ these counts are independent and $`\mathbb E[a\mid w]=p`$. For a positive transition of probability $u$ the factor in the second moment of $`a/p`$, multiplied by $u$, is

```math
u\left(1+\frac{1-u}{Ku}\right)=u+\frac{1-u}{K}.
```

Summing over the true path by backward induction therefore gives $`\mathbb E(a/p)^2\le(1+(q-1)/K)^N`$ for alphabet size at most $q$, including null children by omitting them. For candidate mass $z$ the bounded score $`S=\min(1,z/a)`$ at positive $a$ and zero otherwise obeys $`|pS-\min(p,z)|\le|p-a|`$ by monotonicity and the Lipschitz bound for truncation. Thus the bias from true overlap is at most

```math
\mathbb E|a/p-1|\le\sqrt{(1+(q-1)/K)^N-1}.
```

Taking $`K=\lceil32Nq/\gamma^2\rceil`$ suffices for bias at most $`\gamma/4`$ when $`0\lt\gamma\lt1`$. The pin's separate telescoping argument also works at its stated larger budget. With $`m=\lceil8((L+1)\ln2+\ln(2/\beta))/\gamma^2\rceil`$ independent records, Hoeffding and a union bound over fewer than $`2^{L+1}`$ candidates give simultaneous overlap accuracy $`\gamma/2`$ with failure at most $`\beta`$. Maximizing empirical score loses at most $`\gamma`$ additional TV.

The unrestricted learner supplies an **existence** bound on rational description length $L$ and dimension, both polynomial in $`N,q,2^r,1/\varepsilon`$ and input lengths, with error $`2\sqrt{2\sum_t\alpha_t}+\varepsilon/2`$ using half tolerance and constant failure probability. The class of all lists within these bounds can be fixed before validation. Check the Kraus completeness equalities exactly and start at the prescribed basis state. Multiplying rational updates uses at most twice the summed log denominators after clearing denominators per site. Intermediate states have trace at most one, bounding numerator lengths. Rational comparisons with the path scores also take polynomial work per candidate. At $`\gamma=\varepsilon/2`$ this yields TV at most $`2\sqrt{2\sum_t\alpha_t}+\varepsilon`$ with polynomial samples at logarithmic fit rank. The chosen generator deploys only its paid memory and time-indexed instruments. Searching all lists takes exponential work. This is no lower bound for general learning or for physical memory.

[Exact Python](i20-check-pathquantum.py) finds transcript TV $`4/25`$ versus collision probability $`1/4`$ in an adaptive depth test, and checks five path moments with rare and impossible transitions and 505 split sizes. [Lean](i20-check-pathquantum.lean) checks the deep hazard, total budget arithmetic and path factor at trust zero with standard axioms. Parent diagnostics passed. Couplings, concentration and rational search remain hand arguments.

```sh
python3.13 -B metrics/information-dec20/i20-check-pathquantum.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-pathquantum.lean)
```
