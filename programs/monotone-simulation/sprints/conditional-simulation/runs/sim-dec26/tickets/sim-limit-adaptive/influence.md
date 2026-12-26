# A second upper bound for many adaptive tests

For the [reached counts](reached.md#reached-transitions-only) let $`h\ge1`$ be the common depth bound on the **frozen** tests. For any fixed polynomial mean description bound there is a constant $C$ such that

```math
R\le J\le \min\{2^q-1,\ Cq(1+\log N)^{h-1}\}. \qquad (13)
```

This improves the prefix estimate when $q$ is much larger than $`\log\log N`$. It applies even if the circuit after freezing the NOTs has unrestricted depth. That continuation never enters this estimate.

## Switching along the path

We give the encoding since treating each possible node separately at the final step can lose a factor. This is the canonical switching argument with extra information specifying the reached path. The usual single-test and circuit background is in [Rossman, Lemmas 4.1 and 4.2](https://www.math.toronto.edu/rossman/criticality-circuits.pdf#page=3) and [Boppana's average sensitivity bound](https://www.sciencedirect.com/science/article/pii/S0020019097001312). The path estimate below is proved here.

Fix $`p\in[1/8,1/4]`$. A product restriction leaves each variable free independently with probability $`\theta`$. Otherwise it assigns an independent bit of bias $p$. This is an auxiliary estimate on the pool for (2). The embedding in [the reached proof](reached.md) still leaves the edges induced by a common vertex set.

Consider a binary adaptive tree of at most $q$ tests per path, every test a DNF or CNF of width at most $`w\ge1`$. Complement each CNF to evaluate a DNF and reverse its answer. Fix all term orders and literal orders in advance. Drop contradictory terms and repetitions. Evaluate each DNF by stopping if already resolved by a satisfied term or all terms falsified, and otherwise querying **all** remaining variables of the first term not yet falsified, then repeating. Each such block is queried completely even if its answer becomes clear sooner. Keep all learned bits for later tests. This gives one raw-variable decision tree computing the whole transcript.

Let $D$ denote the maximum number of free-variable queries along any path after the random restriction. For $`0\lt\theta\le1/2`$ and integers $`t\ge1`$,

```math
\Pr(D\ge t)\le 4^q\sum_{r=t}^{t+w-1}(128\theta w)^r . \qquad (14)
```

To see this, choose one witnessing path by fixed tie-breaking and stop at the end of the first block reaching at least $t$ questions. There are $r$ distinct questions, with $`t\le r\lt t+w`$. Map the restriction to one in which each queried variable is fixed to satisfy its literal in the block in which it was first queried. Include the following record.

1. At most $q$ answer bits, padded to exactly $q$, to specify the test list up to the stopping point. One may use a full extension of the witnessing path.
2. Block counts for the $q$ tests, with zeros for unused tests. In unary with a stop bit per test this uses at most $q+r$ bits. Pad to that length.
3. In each block, ordered positions of the queried literals in its term, a last-position flag and the chosen path value per position. These have at most $`(4w)^r`$ possibilities.

Thus there are at most $`4^q(8w)^r`$ records for fixed $r$. Decode on the image, taking the test list from the record, skipping tests with no blocks. At each block find the first fully satisfied term in its DNF. Earlier terms are still falsified by an originally fixed bit or a previously restored path value. Every unset literal of the intended term was queried in this block and fixed to satisfy it. The recorded positions therefore recover the variables. Restore their path values before continuing. At the end unset all recorded variables to obtain the original restriction. This proves injectivity with the record, including when a new test revisits previously queried positions.

Each changed position increases the probability mass by a factor at least $`(1-\theta)/(8\theta)\ge 1/(16\theta)`$. For a given record the mass of the images is at most one. Multiplying by the record count proves (14). In particular at $`\theta=1/(4096w)`$ the mean of $D$ is $O(q)$ for $`q\ge1`$ by summing the trivial bound up to $q$ and the geometric tail thereafter.

## Depth reduction and sensitivity

For fixed $p$ write $`I_p(F)`$ for the sum over pool variables of the probabilities that toggling one changes the value of $F$ on a product input, with a vector change counted once. If $`\rho`$ is the product restriction above and residual free inputs use the same bias, then

```math
\mathbb E_\rho I_p(F|_\rho)=\theta I_p(F).
```

At each position survival is independent of the other completed bits. A decision tree of depth $D$ bounds this sum by $D$, since every position pivotal at a word was queried on its path.

Take $`q\ge1`$. Enlarge a fixed $`A\ge1`$ so that the total mean frozen size is at most $`V^A`$, including the roots. Truncate at $`V^{A+6}`$, costing at most $`V^{-6}`$ probability. On other draws use the following simultaneous simplification up to height $h-1$.

* If $h=1$, start at the final step with width one.
* If $`h\ge2`$, set $`w=\lceil(A+20)\log_2 V\rceil`$. At height one the gates are width-one DNFs or CNFs. Restrict with retention $1/4096$. Formula (14) for one test makes each decision depth at most $w$ except with probability at most $`8\cdot32^{-w}`$ per gate.
* At each further height up to $h-1$, write each child tree both as a DNF of its accepting paths and a CNF excluding its rejecting paths. The parent is now width $w$ in its appropriate form. Apply retention $`1/(4096w)`$ and the same depth estimate conditionally, using a common restriction for the entire level. Short paths and literals may be passed up unchanged. There is no term-count factor in (14).

By a union bound the failure probability including truncation is at most $`2V^{-6}`$ eventually. At height $h$ all tests have the required width, either one or $w$. Apply the final restriction at $1/4096$ times the reciprocal width. Now (14) bounds the **whole** transcript tree by $O(q)$ in expected depth. On failure use the trivial sensitivity bound $`L\le V^2`$. Sample every stage even on failure, so the unconditional composition remains a product restriction with total retention

```math
\theta_*=\Theta_{h,A}\big((1+\log V)^{-(h-1)}\big).
```

It follows that $`\theta_* \mathbb E I_p(\tau)\le O(q)+2LV^{-6}`$. The expectation here averages the original draws. Integrate over $`[1/8,1/4]`$ as in (2), now counting any change rather than only possible drops. This proves (13), with the case $q=0$ immediate.

Thus a sufficient denominator for the band implication is the smaller of the two bounds in (13), or the actual $R$ if known. An upper bound linear in $q$ with no dependence on $N$ would lose the second factor, which [the raw weight control](reached.md#a-sharp-check-on-counting-changes) already shows is unsafe at depth two.

## Verification

Run `python3 switching.py`. The [decoding check](switching.py) takes 64 two-test trees over four variables, including complemented tests, repeated visits, constants, all partial assignments and every completed path. It checks 62,192 nonempty records for recovery and consistency, with 42,880, 15,712, 3,376 and 224 at the four stopping thresholds. It keeps the prefix answers and the lists of blocks directly, equivalent to the stated padding since the final block locates the stop. The general injection, mass comparison, depth iteration and influence bound are hand proofs.
