# A deterministic list for the hidden classes in CHAIN

**Transfer.** Replace the advice in [Fixed masks that isolate the classes](https://github.com/amcnamara/research-complexity/blob/a9042377fa3345a31092e041a0a60c1460a49680/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-bottom/bottom.md#fixed-masks-that-isolate-the-classes) by a list generated from the universe size and class cap. This keeps the form $`2^{O(D)}n^{O(1)}`$ for both positive circuits, with different constants and polynomial degree. It gives a deterministic construction in that time bound. The dependence is on the cap $D$ itself. This is a candidate deduction using a published rectangle theorem. It assumes the recipient's local support and class arguments.

## The required list

For integers $`N\ge 1`$ and $`0\le k\le N`$, output a list of sequences of at most $k$ subsets of $[N]$. For every collection of at most $k$ pairwise disjoint nonempty classes in $[N]$, some sequence has the following property. Its first mask meets the union in exactly one element. Erase that element's whole class. The next mask does the same in the remaining union, and so on until exhaustion. The classes need not cover the universe. The empty collection needs no masks.

**Claim.** One can write the list deterministically in $`2^{O(k)}(N+1)^{O(1)}`$ time with $`O(k+\log(N+1))`$ bits of work space, using the explicitness convention in the [rectangle theorem below](#hitting-the-rectangle). The writer has no access to the collection. The configurations chosen in the coverage argument are never supplied as advice.

## Batch the classes of comparable size

Let $`L=\lfloor\log_2 N\rfloor`$ and $`s_i=2^i`$ for $`0\le i\le L`$. Enumerate profiles of counts $`m_i`$ of classes with size in $`[s_i,2s_i)`$ and $`\sum_i m_i\le k`$. A unary string with separators takes at most $k+L+1$ bits. Include the empty sequence for the all-zero profile.

Fix a collection and its true profile. Process active scales ($`m_i\gt 0`$) from largest to smallest. At an active scale put

```math
H_i=m_i+\left\lceil\sum_{j\lt i}2^{j-i}m_j\right\rceil,
\qquad
B_i=2^{\lceil\log_2(4096H_i)\rceil}.
```

Then $`H_i\le k`$ and $`\sum_{i\ {\rm active}}H_i\le 3k`$. Each class contributes one at its scale and less than one in total at larger scales before rounding. There are at most $k$ roundings. Hence $`\sum_i B_i\le 8192\cdot 3k`$ over active scales. At every stage in scale $i$ there are at most $`2s_iH_i`$ elements in the union still to be served, including **all** smaller classes.

Write $`m=m_i`$, $`s=s_i`$, $`B=B_i`$. In stage $`h=0,1,\ldots`$ there are $`t_h=\lfloor m/2^h\rfloor`$ target classes left at this scale. Stop when this is zero. We seek $`c_h=t_h-t_{h+1}`$ different buckets, each containing a singleton from a different target class and no other element of the remaining union. Use the buckets in increasing index order. They still work sequentially because erasing any one of the chosen classes leaves the other designated singletons intact.

### A common seed alphabet

Use labels of $`\ell=\lceil\log_2(N+1)\rceil`$ bits and $`a=2\ell+16`$ output bits. For each label $e$ form the following hash in the list writer, with addition modulo two.

```math
z_r(e)=b_r+\sum_{u=0}^{\ell-1} T_{r+u}e_u,\qquad 0\le r\lt a .
```

The common alphabet $V$ of seeds consists of $a$ bits for $b$ and $`a+\ell-1`$ for $T$. It has polynomial size in $N+1$. Under a uniform seed the hash values at two distinct labels are independent and uniform. In their difference the highest differing label bit exposes a fresh independent bit of $T$ at each successive row. The shift $b$ then makes the first value uniform independently of the difference.

Put $`\rho=\min(1,32/s)`$. Partition the initial $`\rho`$ fraction of the hash range into $B$ equal consecutive buckets and discard the rest. This is exact since $`B/\rho`$ is a power of two at most $`8192N^2`$. A mask is the preimage of a bucket on **all** labels. The writer never tests for membership in a class.

### Many seeds halve the number still needed

Given any current residual collection at this stage, a sampled element collides with some other remaining element in its bucket with conditional probability at most $`2sH_i\rho/B\le 1/64`$ by pairwise independence and a union bound. For $`\rho=1`$ the first element of each target class suffices except with probability at most $1/64$. For $`\rho\lt 1`$ let $X$ count sampled elements of a particular target class and $Y$ count those among them that collide anywhere in the remaining union. With $`\mu=\mathbb E X\ge32`$ we have $`\mathrm{Var}(X)\le\mu`$ and $`\mathbb E Y\le\mu/64`$. Thus

```math
\Pr[X=Y]\le \Pr[X\lt\mu/2]+\Pr[Y\ge\mu/2]
\le 4/\mu+2/64\le 5/32.
```

The expected number of missed target classes is at most $`5t_h/32`$. Missing more than $`t_h/2`$ has probability at most $5/16$. In particular at least half the seeds permit the required $`c_h`$ removals. No independence across classes is used.

## Hitting the rectangle

**Freeze a path of residual collections.** For the proof only, resolve all choices on a good seed deterministically, for example by the lexicographically first successful bucket sublist of the required size. At most $`\binom{m}{t_{h+1}}`$ different residual subsets of the original target group are possible. Fix a most frequent one. At least a fraction

```math
p_{i,h}=\left(2\binom{m}{t_{h+1}}\right)^{-1}
```

of **all** seeds are good and lead to this fixed subset. Starting there repeat this choice for the next stage. A change of scale starts with all classes of that scale present. Thus we have fixed one set of seeds per coordinate, with relative size at least $`p_{i,h}`$. Their Cartesian product consists entirely of successful seed sequences with suitable sublists. Every prefix of such a sequence reaches the prescribed residual collection for the next coordinate. No hitting theorem for adaptive tests is assumed.

For integers $`0\le d\le b`$ and $`w\ge 0`$, taking one term of the binomial expansion gives

```math
\binom bd\le 2^{wd}(1+2^{-w})^b\le 2^{wd}\exp(b2^{-w}).
```

Use $w=h+1$ for the residual subset cost. At a scale, $`\sum_h (h+1)t_{h+1}\le 2m`$ by the geometric series and $`\sum_h 2^{-h-1}\le 1`$. Hence

```math
\prod_h\binom{m}{t_{h+1}}\le 2^{2m}\exp(m)\le 2^{4m}.
```

There are at most $k$ stages since each removes at least one class. The rectangle density is at least $`\prod_{i,h}p_{i,h}\ge 2^{-5k}`$.

Use [Linial, Luby, Saks and Zuckerman, §1, pp. 4–5 of the author copy](https://www.cs.utexas.edu/~diz/pubs/llsz.pdf#page=4), [Combinatorica 17 (1997), 215–234](https://doi.org/10.1007/BF01200907). They construct a list hitting every rectangle of density at least $`\epsilon`$ in $`[M]^r`$ in time polynomial in $`Mr/\epsilon`$. Take $`M=|V|`$, $r$ the number of stages and $`\epsilon=2^{-5k}`$. Use the empty sequence directly for $r=0$ and all seeds for $r=1$. For the work space bound use the explicit formulation in [Bhaskara, Desai and Srinivasan, Remark 2.3 and Theorem 2.5, p. 444](https://theoryofcomputing.org/articles/v009a013/v009a013.pdf#page=4). Their [Corollary 2.11, p. 446](https://theoryofcomputing.org/articles/v009a013/v009a013.pdf#page=6) also applies directly with the individual $`p_{i,h}`$ above. All these parameters depend only on the profile, $N$ and $k$.

**List the sublists.** For every seed sequence so obtained, enumerate independently in every stage all increasing choices of $`c_h`$ out of $B$ buckets. Concatenate their masks in stage order. This includes the choices witnessing coverage. The same binomial bound with $w=h$ and the identity $`\sum_h h c_h=\sum_{h\ge 1} t_h\le m`$ give

```math
\prod_h\binom{B}{c_h}\le 2^m\exp(2B).
```

Multiplying over scales costs $`2^{O(k)}`$ by the bound on $`\sum_i B_i`$. The profile enumeration, hitting list, sublist product and writing the actual masks together cost $`2^{O(k)}(N+1)^{O(1)}`$. The enumeration does not test which sequences work.

For space, store the unary profile, use the explicit generator with a write-only output, and regenerate its requested coordinates as needed. One index in the product of sublist counts suffices. Decode any one digit by repeated integer division in the corresponding radices. Each radix can even be computed by counting strings of length $B$ with $`c_h`$ ones and the digit decoded by enumerating them again. This uses $O(k)$ bits at a time and stays within the time bound. A seed, label and loop counters need $`O(k+\log(N+1))`$ bits. Regeneration by replay within the same time bound raised to a fixed power is harmless.

## Operation for CHAIN

For $`N=n^2`$, take $`k=\min(N,3D)`$. Retain the vertex-only guard and the two permission wires per edge from the [base domains](https://github.com/amcnamara/research-complexity/blob/a9042377fa3345a31092e041a0a60c1460a49680/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-bottom/bottom.md#how-many-paths-can-remain). For each sequence of length $q$ take the OR over the $`2^q`$ right hand side words for its parity constraints on **one witness**. Each term runs the pinned positive support circuit from those base domains with all vertex and word constraints together. Take the AND over sequences and the guard. Every real witness supplies a word for every sequence. Conversely on the cap promise a covering sequence exists. At any passing fixed point for one of its words, the first mask fixes its one potentially free edge. The pinned degree-two implication fixes its entire class. Induction through the masks leaves only singletons and the vertex guards certify a witness.

This gives a distinct positive binary DAG for perfect matching and for even component orders. Each accepts every yes input and rejects each no input of nullity at most $D$. The support cost per word is $`O((k+1)N^2)`$ by the pinned argument. All masks are wiring choices. Only the $N$ edge bits and constants are inputs. The hashes consume no gates or random bits in this circuit. Fan-out is unrestricted. Size and deterministic writing time are $`2^{O(D)}(n+1)^{O(1)}`$, without a claim to preserve the pinned numerical exponent. Gate numbers and nested loops for words, rounds, constraints, incidences and the two possible values fit in $`O(k+\log(n+1))`$ work bits. Fixed rectangular blocks with unused entries padded by constants, or a replay to recover earlier gate numbers, suffice. Use a running binary reduction for the outer gates. For a logspace-computable cap $`D=O(\log(n+1))`$ the resulting family is logspace uniform.

The hitting theorem supplies a list for fixed product sets. The halving argument, the conversion of hidden choices to a dense product and the sublist accounting are the extra deductions here. Nothing in the list bounds the number of classes by the **width** of a shifted interval.
