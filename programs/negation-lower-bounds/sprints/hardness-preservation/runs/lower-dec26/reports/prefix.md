# How much of a negation prefix can be recomputed on a restriction?

**Supervisor candidate for [residual and copies](../../../../../OBLIGATIONS.md).** Consider an extraction that has to work for every small prefix of $q$ negations. Work with exact binary AND and OR, unary NOT, free constants and wires, unrestricted depth and sharing. The extraction chooses a positive input map after seeing the prefix and replaces **all its complemented signals together** using at most $r$ NOTs. For bounded $r$ and bounded input dependence per substituted coordinate, even arbitrary overlap leaves only logarithmically many essential variables near the proposed budget. The replacement can be of unbounded size. The prefix need not have a small completion for K3. This last quantifier is the principal limitation.

## Chain bound

Fix $N$ physical bits, $`0\le r\le q\le\lceil\log_2(N+1)\rceil`$, and put

```math
d=\lfloor N/2^q\rfloor,\qquad
c(x)=\lfloor |x|/(d+1)\rfloor,\qquad
H=2^r(d+1)-1.
```

Use the [earlier weight construction](https://github.com/amcnamara/research-complexity/blob/c69c06a9db4e8258a1def6a9ee43707f16d80193/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual/faces.md#several-gates-including-adaptive-choices-of-faces). The integer $c$ is below $`2^q`$. Its bits from most to least significant enter the successive NOTs. All weight thresholds cost $`O(N^2)`$ binary gates together by the prefix counting recurrence. At each level combine the midpoint tests with their active node flags by AND and OR. Negate the single resulting bit and use both polarities with the parent flags to mark the active child. The complete binary tree adds $`O(2^q)`$ gates.

Let $`\pi`$ be any coordinatewise increasing map from a full Boolean cube into the physical cube. Suppose one redesigned circuit with $r$ or fewer NOTs outputs the bitwise complement of the $q$-bit code $`c(\pi(z))`$ for every input $z$. Then **every increasing chain has at most $H$ strict image changes** under $`\pi`$.

Indeed, along a chain the ordered list of bits entering the replacement NOTs is lexicographically nondecreasing. At the first difference the earlier complements agree, so the deciding bit can only increase. Within each of at most $`2^r`$ runs of an identical list, every output is nondecreasing. A strict increase of $c$ would drop a complemented output at the leading different bit. Hence each run stays within one bin of at most $`d+1`$ weights. Distinct comparable images have distinct weights. Counting the boundaries between runs gives the claim. This is the necessity argument of [Markov's inversion theorem for systems](https://web.vu.lt/mif/s.jukna/boolean/bool-V7.pdf#page=291) used on an internal interface.

For ordinary faces the worst-case guarantee is sharp when $`2^q`$ divides $`N+1`$. In any prefix, take a maximal chain and retain the longest run on which the first $`q-r`$ NOT inputs agree. It has at least $`\lceil(N+1)/2^{q-r}\rceil`$ points. Lexicographic monotonicity fixes those bits throughout the face between its endpoints. The last $r$ NOTs can simply be kept. Under divisibility the resulting guaranteed dimension is $H$.

## Arbitrary selection and missing signals

In fact grant an arbitrary selector of one of $`2^r`$ positive vector circuits on each input. No bound on computing the selector is needed. For each circuit, allow any fixed set of at most $t$ of the $q$ complemented bits to go unreported. Each selected circuit must be correct on all the others at the input selecting it. This relaxes joint recomputation since fixing the $r$ NOT outputs of a replacement at each possible setting gives such a menu with $t=0$.

On a chain, consider all points selecting the same circuit, even if they are interleaved with other choices. Distinct codes at these points must differ on the omitted positions. Otherwise the leading difference would require a reported output to fall. Thus at most $`2^t`$ distinct codes occur for this choice. Summing over choices bounds the number of distinct images by $`2^{r+t}(d+1)`$. The variable and DNF bounds below still apply with $`H=2^{r+t}(d+1)-1`$ for bounded $t$.

The quantifier on omissions matters. With one omitted bit chosen separately at each point, the constant all-ones answer can serve zero and all $q$ powers of two as codes. All occur in this order on a single chain if $`N+1=2^q(d+1)`$, where the powers are $`2^i`$ for $`0\le i\lt q`$. This defeats the two-code argument for one fixed omission. It makes no claim about correctness away from the indicated points.

## Local dependence without disjointness

Suppose each coordinate of $`\pi`$ depends on at most $`k\ge1`$ variables. Write $b$ for the number of variables essential to at least one coordinate. Then

```math
b\le k\binom{k-1}{\lfloor(k-1)/2\rfloor} H.
```

For every such variable choose one coordinate it affects and a setting of that coordinate's other relevant variables witnessing a change. In a uniformly ordered maximal chain, among those $`s\le k`$ relevant positions let exactly the specified $a$ ones precede this variable. The chance of that relative order is

```math
\frac{a!(s-1-a)!}{s!}
=\frac{1}{s\binom{s-1}{a}}
\ge\frac{1}{k\binom{k-1}{\lfloor(k-1)/2\rfloor}}.
```

This is the usual [pivotal permutation count](https://www.lamsade.dauphine.fr/~airiau/Teaching/CoopGames/2012/coopgames-8.pdf#page=28). Every witnessed change occurs at a distinct step for distinct variables. Sum expectations and apply the chain bound. No restriction on the number of coordinates reading each variable is needed.

For fixed $`k,r,C`$ and $`q\ge\log_2 N-\log_2\log_2 N-C`$, we get $`b=O(\log N)`$. For any increasing physical target $T$, the residual $`T\circ\pi`$ therefore has an exact positive DNF of size at most $`(b+1)2^b`$ in the binary basis with free constants. Even a polynomial positive DAG of such residuals is cheap if the replacement hypothesis holds on the full independent input cube of each call with common bounds. This extends the earlier full freeze to bounded joint recomputation. It cannot exclude correcting only the final answer, using a promise, or exploiting a global size condition on the completion.

## A boundary on native HC

For $`2\le q\le\lfloor\log_2 N\rfloor`$, set $`u=[|z|\ge2]`$ and $`\pi_i(z)=z_i\lor u`$ on the $N$ edge bits of HC with at least five vertices. Below threshold the code is zero since $`d\ge1`$. Above it the code is the fixed all-edges code. One shared NOT on $u$ and constants suffice for all the complemented bits. Yet the residual is exactly $u$ and every variable matters. The number of strict image changes along a maximal chain is only two. This refutes the variable count for general positive preprocessing, while giving an easy residual.

[Replay](prefix.py) checks 19,881 ordered weight chains, 10,672 monotone code rows, 157,039 ordered pairs agreeing on omitted entries through seven code bits, 641 essential variable cases on truth tables through four bits and 67,584 HC inputs across budgets for five and six vertices. Run `python3 -B prefix.py` here. The proof is by hand. No formal check or independent verdict on this extension. Priority is open.
