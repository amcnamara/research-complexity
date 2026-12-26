# A local weight-doubling map must retain the raw edge bits

**NATIVE · candidate for [native](../../../../../../OBLIGATIONS.md).** Consider positive preprocessing of arbitrary depth and fan-out before a native HALF-CLIQUE test. Suppose each physical edge depends on at most $a$ old bits. If the map doubles weight up to a fixed offset and preserves the clique bit on even **one** old central weight, then in the range below **every old edge has an output equal to that edge on the entire cube**. Moreover a common physical clique certifies all the internal edges in a family of planted tests. This extends [the one-layer exchange](https://github.com/amcnamara/research-complexity/blob/20b54e2aa2145704c4150a028b95b3370959a67f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-comparators/exchange.md#what-a-remaining-link-must-certify) beyond comparator networks.

## Model and range

Use the [shared conventions](../../../../../../../negation-bounds.md). Take $v$ large, $`n=\binom v2`$, $`k=\lceil v/2\rceil`$, and analogously $V,N,K$ for the physical graph. Put $`I_n=[\lceil n/3\rceil,\lfloor2n/3\rfloor]\cap\mathbb Z`$. Write $E$ for the old edge set. Identify a word with its ones. A fixed increasing map $F$ sends old graphs to physical graphs. The negative support $R$ of a signed source, including all links read with both polarities, gets only constants. All nonconstant coordinates of $F$ lie on eligible links outside $R$. Let $h$ count their distinct physical endpoints, called sites. The arity bound $`a\ge1`$ counts **essential input bits per output function**, after all sharing and simplifications. It places no bound on how many times an input can feed gates.

Assume

```math
|F(x)|=c+2|x|\qquad(x\subseteq E). \qquad (1)
```

Constants may include ones. Require the physical $K$-clique bit to equal the old $k$-clique bit at every weight from $b$ through $`b+w-1`$, with $`b\in I_n`$ and $`1\le w\le n-b+1`$. There is **no** correctness requirement outside the block. The map itself is defined everywhere. These are structural necessities for a placement. A circuit consequence also needs a small signed source on the physical band, beyond the sprint's ordinary size assumption.

The proof works more generally with an integer $`g\ge1`$ bounding the number of output links lost on **any** one-edge deletion. Take $`g=2`$ under (1). Define $`A=ga`$ and $`q=\max(0,A-w)`$. Our sufficient range is

```math
A\le v/1024,\qquad
\text{either } q=0\ \text{or }\ a(h+q)\le v^2/256 . \qquad (2)
```

In particular for $`g=2`$ one old weight works whenever $`a(h+a)=o(v^2)`$. For $`w\ge2a`$ no bound on sites is needed. These constants leave room in the filler pool.

## Incidence and certification are different counts

For each $`e\in E`$ form a fixed list of links

```math
D_e=F(E)\setminus F(E\setminus\{e\}).
```

These are exactly the nonconstant outputs whose being high implies $`e\in x`$, by monotonicity. Say that each of them certifies $e$. There are at most $g$ such links. More generally, for any context $`x\subseteq E\setminus\{e\}`$, at most $g$ outputs change when $e$ is added. Under (1) **exactly two** change, possibly different ones in different contexts. Taking the two extremes of (1) also gives exactly $`2n`$ nonconstant output positions.

An output that essentially depends on $e$ changes on at least a $`2^{1-a}`$ fraction of uniform contexts. Fix one context witnessing the dependence and hold just its other essential bits fixed. Summing these fractions bounds the number of essentially dependent outputs by $`g2^{a-1}`$. With (1) this gives $`2^a`$. There is no corresponding bound on redundant uses of a wire.

This exponential bound is exact for weight conservation. Start with one distinguished bit and, for $`a-1`$ rounds, compare each current bit with a separate fresh input, keeping both sorted outputs. There are $`2^{a-1}`$ old bits in total. Each final bit depends on exactly the $a$ bits along its path. For the distinguished bit, set each other path bit to the neutral value of the corresponding AND or OR. For a later bit first make the preceding output neutral, then do the same above it. The total output weight equals the old weight. Use two copies of this vector on distinct links, and duplicate any leftover old inputs raw. This gives $`2^a`$ incidences. Sharing the computed vector costs only $`2(2^{a-1}-1)`$ binary gates.

The obstruction below uses $`|D_e|\le g`$ and the bound on changes at one input. Using the exponential incidence estimate for these steps would lose much of the growing-arity range.

## Paying for a deletion on one promised weight

Here is the finite counting principle. Start with a base graph and a disjoint pool of $P$ optional labels. Suppose every addition of $s$ labels admits an accepting physical clique. A clique pattern records the subset of sites present. Only patterns realizable by some $K$-set with all its constant links high are relevant. Each fixes the required nonconstant links, and any such realizing set works whenever they are high. There are at most $`2^h`$ patterns.

For one pattern suppose no fewer than $t$ additions can work, $`1\le t\le s`$. The number of accepting $s$-subsets for that pattern is at most

```math
a^t\binom{P-t}{s-t}. \qquad (3)
```

Indeed, at any fixed partial set of fewer than $t$ additions, some required output is low. Every accepting extension must contain a new label from its essential support in the pool, of which there are at most $a$. Thus at each step the still possible extensions are covered by at most $a$ families with one more label prescribed. After $t$ steps each family has at most the indicated binomial size. Repetition of an extension in several families can only enlarge the bound.

If $`as\le P/2`$ and $`t=h+1\le s`$, summing over patterns covers at most a fraction

```math
2^h a^t\frac{\binom{P-t}{s-t}}{\binom P s}
\le 2^h(as/P)^t\le1/2 .
```

Consequently **some** physical clique already works with at most $h$ additions. This assertion concerns physical links alone, even if the smaller old weight lies outside the correctness block.

## One clique certifies every internal edge

Fix a $k$-set $S$ and start with all $`M_0=\binom k2`$ internal pairs. Set $`L=b-M_0`$. Allow a set of $`j\le2A`$ excluded outsiders, to be kept isolated in the positive tests. Also allow a set of $`m\le\lfloor v/3\rfloor`$ test vertices whose mutual pairs must never be fillers. Use a pool of $p$ edges from nonexcluded outsiders to $`k-2-A`$ fixed members of $S$, omitting test-test pairs. At most $`m^2/4`$ crossing pairs are omitted. Uniformly under (2), eventually

```math
L\ge v^2/32,\qquad
p-L\ge(v-k-2A)(k-2-A)-m^2/4-L\ge v^2/128. \qquad (4)
```

Indeed the limiting lower and upper coefficients for $`L/v^2`$ are $`1/24`$ and $`5/24`$. For the second bound use $`(1/2-2/1024)(1/2-1/1024)-1/36-5/24\gt1/128`$.

If $`q=0`$, fill to $b$ using this pool and choose a physical clique by correctness. Otherwise set $`s=h+q`$, include $`L-s`$ fixed fillers and take the remaining $`P=p-L+s`$ for (3). By (2) and (4), $`s\le L`$ and $`as\le P/2`$. Every $s$-subset completes a positive graph at the promised weight $b$. Hence a clique works with at most $h$ additions. Enlarge those additions to exactly $h$ by monotonicity. In either case we have a graph $x$ of weight $`b-q`$ and one physical clique $W$ in $`F(x)`$. It is only the initial full completions that had to be in the block.

**Claim.** For every $`e\subseteq S`$ there is a link in $`D_e`$ inside this same $W$.

Delete $e$ from $x$. At most $g$ outputs fall. If the claim fails for $e$, each fallen link required by $W$ is high on $`E\setminus\{e\}`$. Keep just the at most $a$ essential bits present there for that link. Adding their union to $`x\setminus\{e\}`$ restores every required output without adding $e$. Outputs that did not fall remain high. At most $A$ edges were added and the new weight is at most

```math
b-q-1+A\le b+w-1 .
```

If the weight is below $b$, fill up to $b$ with further unused pool edges. This is possible since $`M_0-1+p\ge b`$. Even with the entire pool, each outsider has at most $`k-2-A`$ pool neighbors plus at most $A$ others. No outsider can belong to a $k$-clique. The only remaining candidate $S$ lacks $e$, so the final old graph is negative **inside the promised block**. The surviving $W$ contradicts correctness and proves the claim. The all-ones test used to define $`D_e`$ is never used as a promise input.

### Two consequences

First, fix an old label $e$ and take $S$ through its two ends. Exclude all other endpoints of all labels in the essential supports of the at most $g$ links of $`D_e`$. This excludes at most $`2g(a-1)\le2A`$ vertices and still leaves room for $S$. Set $`m=0`$. The preceding claim gives an active certifying link. Among its essential inputs only $e$ can be high since every other such edge has an excluded endpoint. The link is high on the singleton $`\{e\}`$, hence by monotonicity and certification it **equals the raw bit** everywhere. This argument can choose a different test graph for each $e$. The raw outputs it finds are fixed coordinates of the one map and are necessarily distinct.

Under (1), removing one raw output per label leaves a positive vector with slope one. Thus in the successful range the sharper incidence bound is $`1+2^{a-1}`$. The construction retaining one raw vector and one comparison tree attains this count as a map. The placement of a remaining vector is a separate issue.

Second, take $`m=\lfloor v/3\rfloor`$ test vertices and no exclusions. For every subset $T$ of the test vertices extend it to a $k$-set $S$ using nontest vertices. This fits for both parities. All test-test pairs outside $T$ are absent in $x$. Hence the same witness $`W_T`$ from the claim satisfies, for every test pair $e$,

```math
e\subseteq T\quad\Longleftrightarrow\quad
W_T\text{ contains both ends of some link in }D_e . \qquad (5)
```

This recovers [the prior pattern condition](https://github.com/amcnamara/research-complexity/blob/20b54e2aa2145704c4150a028b95b3370959a67f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-comparators/distribution.md#a-pattern-can-certify-two-labels-at-once). Raw outputs alone would not suffice to justify (5). The link used by the clique can depend on the input.

## Verification and comparisons

[Local.lean](Local.lean) checks eight statements. `two_fall`, `certifies`, `raw`, `repair` and `bounded_repair` give the finite conservation, certification and restoration steps. `count_extensions` proves (3) from the local hitting condition. `small_pattern` gives the existence of a smaller accepting set from that condition, slice coverage and the binomial margin. `load_bound` counts a relation with lower row and upper column bounds. Graph instantiations, the margins, the incidence examples and the asymptotic conclusions are hand arguments.

The shared Mathlib dependency was temporarily unavailable during verification. After the pinned checkout and compiled imports were available again, direct Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` checked the entire file. The printed axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`. From here, with `mathlib_project` pointing to an already built project at that pin, replay in a shell supporting the indicated glob.

```sh
python3 -B local.py
file="$PWD/Local.lean"
(
  cd "$mathlib_project" || exit 1
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b || exit 1
  for name in Data/Fintype/Powerset Data/Finset/Attach Algebra/Order/BigOperators/Group/Finset
  do
    test -s ".lake/packages/mathlib/.lake/build/lib/lean/Mathlib/$name.olean" || exit 1
  done
  export LEAN_PATH="$(printf '%s:' .lake/packages/*/.lake/build/lib/lean).lake/build/lib/lean"
  lean --trust=0 -DwarningAsError=true "$file"
)
```

[local.py](local.py) exhausts 100,947 multisets of six nonconstant monotone functions of three bits. Of these, 92 obey (1) and 11 of those already contain every raw bit. These are tests of maps alone. The script checks 1,104 repairs, 35,460 rows with a common extension weight, 65,814 inputs to the sharpness trees through arity five, 93,181 instances of (3) for small positive clause families and 18,977 cases of (4). These finite tests do not presume a classifier for the physical clique witnesses.

* [Cook, Filmus and Lê v3, Section 2.4](https://arxiv.org/pdf/1208.2721v3#page=5) ([journal](https://doi.org/10.1145/2635822)) define the comparator used for sharpness. The necessity proof uses only positivity, essential arity, a bound on the number of changing outputs and a common clique witness.
* A conjunction of increasing functions on at most $a$ variables each is a positive CNF of width at most $a$. Compare [Gurumukhani et al. v3, Theorem 1.4](https://arxiv.org/pdf/2601.04072v3#page=4) counting assignments at the minimum weight for width three. In (3) we need a possibly larger weight than the threshold, with variable width and a sparse pool of additions. The elementary covering argument is sufficient. [Bodnár v2, p. 1](https://arxiv.org/pdf/2401.12094v2#page=1) discusses one-sided restrictions for conjunctions of monotone constant-depth clique computations. Here the count is over physical site patterns with no depth restriction on the map. These are comparisons only.
