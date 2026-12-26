# A loss with less room than a whole seed

Use the fixed window, gates, branch tree, graph and original rank $R$ of [the face proof](face.md). Write $`s\le n^B`$ for one fixed $`B\ge1`$. This argument preserves **all** the graph variables. It replaces a box of freely varying bits by a bound on the number of ones ever added. The final graph restriction is still one fixed face.

## One-sided test used here

Use the Harnik–Raz predicate of [Kardeş v1, p. 6](https://arxiv.org/pdf/2612.00464v1#page=6). A valid image is the set of values at $`1,\ldots,k`$ of a polynomial of degree below $C$ in the prime field of order $m$, with at least $`k/2`$ distinct values. The predicate accepts exactly the supersets of valid images. Use the same constants as in [the odd-cut review](https://github.com/amcnamara/research-complexity/blob/f40a1e7a5f4d812c6b2b873cccb7b54e480750c9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-rise/review.md#the-one-sided-circuit-test), in particular $`k/2-C\log m\ge\gamma k`$ for some fixed $`\gamma\gt0`$. Set

```math
p_0=\max(4,\lceil BL\rceil),\quad p=2^{15}p_0 k/m,\quad
C_0=4pm=2^{17} p_0 k,\quad A_0=\lfloor m/C_0\rfloor.
```

Eventually $`2p_0\le C`$, $`p=o(1)`$, $`k\le C_0=o(m)`$. The part used from [HOST](https://github.com/amcnamara/research-complexity/blob/f40a1e7a5f4d812c6b2b873cccb7b54e480750c9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-scalar/rise.md#a-one-sided-estimate-at-small-density) is this. If a positive circuit of size at most $`2^{p_0}`$ accepts every valid image, then on a union $Z$ of two fresh independent product masks of density $p$ it rejects with probability at most $`\epsilon=2^{-6p_0}+2^{-4p_0}`$. Only acceptance on those images is required. The spread estimate there uses [Sheshadri v2, Theorem 7](https://arxiv.org/pdf/2608.07611v2#page=11). The odd-cut review also gives a direct proof for these parameters.

## A path inside the window

Keep $`t=2^{j-1}`$ bottom seed occurrences of the left branch and pin every internal seed high. This makes the left branch the OR of those $t$ occurrences by the recurrence in [Kardeş v1, (1)](https://arxiv.org/pdf/2612.00464v1#page=5). Fix the right branch high. The face starts with **all $t$ supports empty**. Keep the notation $`I=[a,b']`$, $w$, $e$ of (2), assuming both labels and $`w\le d`$. Set the total outside the graph at the face to $`P-a`$. This is realizable by the same ignored filling argument. At any no graph the available upward reserve is at least $`H=d-w+b'-e`$. It suffices to use $`d-w`$ when ignoring the upper tail.

At this one filling, for all sufficiently large $n$,

```math
M_I \ \le\ M-g,\qquad
g=\min\{t A_0,\lfloor H/C_0\rfloor\}. \qquad (5)
```

**Proof.** Fix any no graph. The output on the available variations is the OR above. Schedule $g$ visits to individual seeds, in advance, at most $`A_0`$ visits per seed. At each visit add to that support an independent draw of $Z$. The support tuple after $i$ visits is $`X_i`$. Draw all masks, even if some intermediate word falls outside the promise.

Suppose each earlier mask had size at most $`C_0`$. At visit $i$ numbered from one, the weight added so far is at most $`(i-1)C_0`$. For this fixed history take the original positive comparison at threshold $`2R(X_{i-1})+1`$. Substitute the current ones as constants and let only the visited seed receive fresh inputs, taking the union with its old support. This costs at most $s$. Adding **any valid image** costs at most $`k\le C_0`$ further ones and stays in the promise since $`i C_0\le H`$. It makes the OR true. The old and new words are comparable, so the new rank is at least the old rank. Hence this comparison accepts every valid image. Its chance of rejecting the fresh mask given the history is at most $`\epsilon`$, even though its behavior on large inputs can be arbitrary.

Three bounds suffice.

* A draw has independent coordinates of density $`2p-p^2`$ and expected size at most $`C_0/2`$. Its exponential moment $`\mathbb E 2^{|Z|}\le\exp(C_0/2)`$ bounds the chance of exceeding $`C_0`$ by $`\exp(-C_0/6)`$.
* By the conditional test, the probability of a rejection with all earlier masks small is at most $`g\epsilon`$ over the schedule.
* In the **unconditioned** final tuple each seed has independent coordinates of density at most $`2p A_0\le1/2`$. A union bound over all polynomials and all seeds bounds a true OR by $`t m^C2^{-k/2}\le t2^{-\gamma k}`$.

The sum $`g(\exp(-C_0/6)+\epsilon)+t2^{-\gamma k}`$ tends to zero since $`g,t\le n`$, $`p_0\ge L`$ and $`k/L\to\infty`$. Choose a path avoiding all failures. Every step is promised, every answer is zero by monotonicity and every comparison accepts. Therefore $`2R(X_i)\ge 2R(X_{i-1})+1`$, an integer rank increase of at least one. Thus $`R(X_0)+g\le M-1`$. This can use different paths for different no graphs. The starting face, interval and ignored assignment are identical for all. Apply the retained-drop argument of (1) with lower clip zero and upper clip $`M-1-g`$. This proves (5).

We have $`tm=\Theta(n)`$ and $`A_0=\Theta(m/C_0)`$. Keeping $`w=\min(\lfloor d/2\rfloor,\lfloor Q/4\rfloor)`$ mixed weights therefore gives

```math
M-M_I=\Omega_B\!\left(\frac{d}{L^2\ell^{3/2}}\right)
\quad\text{for } d\ge 2C_0. \qquad (6)
```

For instance, $`d=2C_0`$ leaves one forced loss with half the window free, whereas (3) permits no whole seed. One may also view the visits as independent choices of truncated supports, with a budget per seed equal to its scheduled visit count times $`C_0`$. No joint choice of all $`tm`$ bits is claimed.

## Where the logarithmic scale is lost

The denominator in (6) exceeds $L$ by order $k$. That calculation alone is **no upper bound** on the forced loss. Two narrower limitations can be proved.

1. Even on a new empty seed, a test merely required to accept every valid image could be the count threshold $`\lceil k/2\rceil`$, costing at most $`m(m-1)`$ gates by successively inserting bits into a sorted list. It rejects every smaller addition. So this one-sided property cannot force an increment at cost $`O(L)`$ uniformly from empty supports. The [density test](https://github.com/amcnamara/research-complexity/blob/f40a1e7a5f4d812c6b2b873cccb7b54e480750c9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-scalar/density.md#even-a-reweighted-leaf-needs-many-fresh-coordinates) treats more general backgrounds. Neither test rules out using consistency between cuts.
2. At price $`n^B`$ a coordinate subcube with $x$ free bits and arbitrary pins has zero width if $`x2^x\le n^B`$. Use the positive DNF of minimal true words with the constant cases separate. Thus all $`x\le BL-2\log L`$ eventually fail to force even one unit. In particular a **fixed** dimension cap $`cL`$ for all polynomial prices fails at any $`B\gt c`$. Conversely if every chosen dimension is $`\omega(L)`$ uniformly, a bounded charge per face gives only $`o(H/L)`$ with $H$ free bits. A degree-dependent construction at dimension $`\Theta_B(L)`$, or a higher charge such as $`\Omega_B(m/L)`$ per whole seed, would escape this accounting.

The extension of the reviewed path here is the sparse promise and its effect on the attained **graph** keys. The path estimate, including adaptive choices of current comparisons, has the prior above. The argument uses no ordinary size hypothesis and no input error allowance.

## Verification

[Sparse.lean](Sparse.lean) checks the prefix reserve and conditional rank increase. Trust-zero Lean 4.19.0 reports only subsets of `propext`, `Classical.choice` and `Quot.sound`. [sparse.py](sparse.py) tests 43,750 schedules and 93,312 paths on a two-seed counting example. It checks 11,664 current tests, 7,290 successful paths and 10,206 paths extending beyond the promise. This checks the logic of the charge. The small example has no hardness claim. The probability argument and the application of the previous estimates are hand proofs.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-faces
python3 -B "$dir/sparse.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Sparse.lean")
node graph/github_math.cjs "$dir/sparse.md"
```
