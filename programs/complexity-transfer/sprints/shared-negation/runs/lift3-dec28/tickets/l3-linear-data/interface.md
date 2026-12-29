# What a nearly minimal set of data wires must carry

**PRODUCT · circuit · candidate physical control.** In the same full data graph, the very same $`n=\Theta(P)`$ permission bits can be used for individual queries and also for arbitrary weight shifts of a hard problem. A narrow preliminary calculation on these bits must pass nearly all of them as actual raw bits on a large subcube. If a subsequent counter isolates their weight for use on the hard problem, a comparison count still applies **after** the preliminary calculation. The latter bound allows a mixed computation at the stated cost per distinct restriction. It does not automatically charge each mixed gate just once.

Use (1) of [the data comparison](chain.md) at `7b5ee8da229f6e61fd9fabb764ea60d45e19fbe7`. A single endpoint weight of that interval suffices below. The original physical costs, fixed graph, singleton charge, full closures, residual condition and positive substitution are unchanged. Let $`s\le P^b`$ for fixed $`b\ge1`$. Only the weight argument needs the three Lift2 lower premises named in [the broad filter](comparisons.md#an-optional-broad-filter) at `2c23d94f3a833c4a7a95e687c65ae2d1b9a9d047`.

## One set, two uses

Take that logarithmic auxiliary instance in the full data graph by the sparse substitution, with its two data classes of weights $u$ and $`u+g`$, $`1\le g=O_b(\ell)`$, too hard to separate in $`P^b`$ monotone gates. Use a single-layer test to select the class if desired. Its installation touches $`o(P)`$ sockets. Take an independent set of $`n=\Theta(P)`$ untouched sockets by bounded degree. Mark one fixed nonzero tuple at each. The $n$ corresponding physical ports will be called $Y$. With all other permissions on those sockets zero except the zero tuple enabled, these bits are neutral for the auxiliary instance. This is the **weight setting**. Even on failure, the equations at the used sockets cannot be repaired from outside.

In **query setting** $i$ choose the edge labels at marked socket $i$ as in its nonzero tuple. Set all other labels to zero. At every unmarked socket enable only its chosen tuple. At each marked socket keep its zero tuple enabled, its marked bit free and all others disabled. The independence of the sockets ensures that the marginals at every marked socket are fixed by its neighbors. A coherent choice exists when $Y_i$ is high. Otherwise the forced nonzero label at socket $i$ contradicts its zero tuple. These settings are available because the data permissions vary independently. In both settings keep the paths intact. Exterior padding can compensate **every** tested weight by the margins of (1).

## Injection and a large subcube

Suppose the entire dependence on $Y$ enters the rest of the circuit through $`q=n+h`$ distinct wires $`G(Y)`$ computed positively from just $Y$ and constants. Include all raw bypasses. A circuit with unrestricted mixing from the start can use those raw inputs as the interface. For different masks $X,X'$ on $Y$, take $`|X|\ge|X'|`$ and query a bit in $`X\setminus X'`$. Set the exterior so $X$ is legal. At $X'$ the same circuit must reject even with that exterior, since adding enough padding gives a legal negative. Hence $`G(X)\nleq G(X')`$. In particular $G$ is an injective increasing map, $`h\ge0`$, and its excess $`|G(X)|-|X|`$ is nondecreasing in $X$ and lies in $`[0,h]`$. A strict increase at each Boolean edge proves these last facts. The argument uses no choice of proof.

Here is a quantitative fact about **every** such injection. There is a subcube on $`N\ge n/3`$ coordinates on which all but $`O(h)`$ of its output wires are constants or individual input bits. When $h=0$ the entire cube is carried by a permutation, since bottom is empty and the singleton images and rank determine every value. We give the proof for general $h$.

Use independent bits of bias $p$ and natural-log binary entropy $H$. Write $`\mu_j(p)=\mathbb E G_j`$, $`e(p)=\sum_j\mu_j(p)-np`$ and $`v=p(1-p)`$. Write $`V_j=\mu_j(1-\mu_j)`$. Uniformly for $`1/10\le p\le9/10`$,

```math
 0\le e(p)\le h,\quad e'(p)\ge0,\qquad
 \sum_j(\mu_j-p)^2=O(h),\qquad
 \sum_j V_j=nv+O(h).
```

Indeed the first two statements follow by increasing coupling. Injection preserves the input entropy, so $`nH(p)\le\sum_jH(\mu_j)`$ by subadditivity. The tangent bound $`H(t)\le H(p)+H'(p)(t-p)-2(t-p)^2`$ follows from the second derivative. Sum it, using $`\sum_j(\mu_j-p)=e(p)-hp`$. Expand $`V_j=\mu_j(1-\mu_j)`$ to obtain the variance estimate.

Write $`I_{ij}`$ for the probability over the other coordinates that flipping input $i$ changes output $j$. Differentiation in the separate biases and then setting them equal gives $`\sum_{ij}I_{ij}=n+e'(p)`$ by monotonicity. Every row sum is at least one by injection. For clarity, expand each Boolean output in the orthonormal products of $`(X_i-p)/\sqrt{v}`$. The singleton coefficient at $i$ is $`\sqrt v I_{ij}`$. The sum of squares of all coefficients involving $i$ is $`v I_{ij}`$ by conditional variance. The nonempty coefficients have total square $`V_j`$. Counting the nonsingletons at least twice in the sum over $i$ gives

```math
 \sum_i I_{ij} \ \ge\ 2V_j/v-\sum_i I_{ij}^2,\qquad
 \sum_i(1-\max_j I_{ij})\le \sum_{ij}I_{ij}(1-I_{ij})=O(h+e'(p)).
```

Choose $`p_-\in[1/10,1/5]`$ and $`p_+\in[4/5,9/10]`$ with $`e'(p_\pm)\le10h`$ by integration. At each bias match each input to a maximizing output and discard matches with error $`1-I_{ij}\ge 1/300`$. This discards $`O(h)`$ per bias. A retained output differs from the matched raw bit with probability at most its error, since on pivotal settings the two functions agree for both values of the bit. Couple all biases by the same independent uniform thresholds per input. An output matched to $i$ at the lower bias cannot be matched to a different $l$ at the upper bias. Otherwise $i$ is high at the lower and $l$ low at the upper with probability at least $1/100$, contradicting monotonicity outside the two error events. The same argument at a single bias makes each retained matching injective. Among the $`n+h`$ wires, all but $`O(h)`$ therefore have a common match at both biases.

Let $A,B$ be the coupled masks at these biases. For a common match $`i,j`$, except with probability at most the sum of its two errors we have

```math
 G_j(A\cup\{i\})=1,\qquad G_j(B\setminus\{i\})=0.
```

By monotonicity $`G_j(X)=X_i`$ **for every** $`A\subseteq X\subseteq B`$, even if that input is fixed there. The expected number of exceptions is $`O(h)`$. The dimension has mean at least $`3n/5`$ and variance at most $n$. With positive probability it is at least $`n/3`$ and the number of exceptions is $`O(h)`$ by Chebyshev and Markov. This proves the subcube assertion. Only a proof of existence uses randomness.

## Price after the interface

Fix the subcube in the weight setting and let $e=O(h)$ be the number of exceptional wires. Vary the $N$ remaining bits, with the other marked positions pinned as prescribed. Use all auxiliary positive rows at each of $`g\le j\le N`$ exterior settings, chosen so $j$ enabled free bits on a row give exactly the fixed legal weight. Then at $`j-g`$ enabled bits a negative auxiliary column has that same weight.

Take any downward closed initial part of the post-interface gates, regarding the interface and the other raw inputs as sources. Count each distinct nonconstant Boolean function of the $N$ free inputs computed there after the row and exterior substitutions, across **all** these substitutions, just once. Omit the functions already supplied as sources. Write $R$ for the count. Let $Q$ count distinct nonconstant functions passed across this cut to the rest, including direct bypasses from the interface. If the output is in the initial part include it in the crossing list. Then

```math
 R+\log_2(\min(N,Q)!)+2e\log_2(N+2)+N\log_2(e+1)
 \ \ge\ \log_2(N!)-N\log_2 g . \qquad (8)
```

For instance if $`h\le n^{1-\delta}`$ for a fixed $`0\lt\delta\le1`$ and $`Q=o(n)`$, this forces $`R=\Omega_\delta(n\log n)`$. Where the initial part computes on the interface alone, its number of **physical gates** is at least $R$. More generally divide the bound on $R$ by the average number of distinct nonconstant restrictions per physical gate in that part, counting at least one per gate for this division. With the whole circuit in the initial part, $Q$ can be large because the answer itself varies across settings. Equivalently for that choice omit the crossing list and take $Q=0$ in (8), since the output is already computed and there is no tail to simulate.

**Encode a permutation.** Turn on the free bits in some order. Every increasing Boolean signal switches once, with constants treated as switching before or after the order. Label its switch by the corresponding raw index or the relevant constant. AND takes the later and OR the earlier label.

1. Record the exceptional labels and their positions for $`(N+2)^{2e}`$ possibilities at most. Assign all other indices to the gaps between distinct nonconstant exceptional labels, with at most $`(e+1)^N`$ possibilities. Every reordering inside those gaps preserves the exceptional labels. Indeed the two prefix sets just before and after each recorded switch are unchanged.
2. For each of the $R$ functions take its earliest representative in gate order with one of its settings, using a fixed tie rule. Its predecessors are known functions from earlier gates or sources. Record one comparison of their switch labels. This determines the label for that function in every occurrence. Equal truth tables on the free bits have identical switch labels in every order.
3. If there is a tail, record the sorted order of the distinct nonconstant labels in its crossing list. Their identities are already known and there are at most $`\min(N,Q)`$ of them. All row outputs at all settings can now be evaluated by comparisons of known labels without any further record.

Each record imposes only order relations on the free indices. In detail, keep the prescribed gap ordering with exceptional labels in place, the strict comparisons of different variable labels, and the final sorted order. Ties compare the same index or constant. Every linear extension of this partial order gives the recorded output labels, by the first step and induction through the others.

**Few orders per record.** At setting $j$ every positive row has switched on by time $j$ in every extension. For **each** set of $`j-g`$ enabled inputs some row still fails. Otherwise fixing that set and this exterior gives a monotone separator of the hard auxiliary classes of size at most $`P^b`$ by the top-level substitution, contradicting their choice. Let $`D_j`$ be the downward closure in the partial order of all the variable output labels at setting $j$. Constant-on outputs require nothing and constant-off is impossible. Then $`D_j`$ lies within the first $j$ in every extension and $`|D_j|\gt j-g`$. Indeed, if it were smaller or equal, order that down-set first, which is possible in a finite partial order. Every row would then pass by time $`j-g`$.

Reconstruct the order backwards. For position $`i\gt g`$, the known suffix and $`D_{i-1}`$ leave at most $g$ choices, since at least $`i-g`$ of the $i$ remaining indices must be earlier. For $`i\le g`$ this bound is automatic. At most $`g^N`$ permutations fit the record. Comparing with $`N!`$ proves (8).

**Limits.** This prices a common count even when it is hidden behind an almost minimal preliminary interface of arbitrary size. One may always use all raw wires. A gate mixing marked bits with the other data may then have many restrictions. Even for counters the standard sorting price fits well below $P^8$. The bound supplies no exponent increase at that cap. For the indexed tests alone the identity interface is optimal, and for the weight settings alone an explicit threshold table followed by the [small-data control](states.md#costs-and-adverse-tests) handles growing widths. Compare [the simultaneous residual communication bound](../l3-boundary-queries/residual.md) at `b062613a2c70b35445f8939d0557c95f852b58ed`. It already forces linear traffic across balanced cuts even with two-way communication. Here the extra conclusions concern near-minimal one-way monotone data encodings and the subsequent rank comparisons. All proofs in this note are by hand.
