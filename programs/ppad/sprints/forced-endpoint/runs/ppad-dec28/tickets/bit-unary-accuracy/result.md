# How accurately must one represent the unary endpoint bit to pay exponential mass?

**Candidate for [mass](../../../../../../OBLIGATIONS.md).** The threshold is pointwise absolute error exponentially small in the number of vertex bits. At $`\eta=2^{-b}`$ it takes $`b=\Omega(N/\log N)`$ bits of output accuracy for log mass to reach order $N$. The entire transition has matching upper and lower bounds up to absolute factors.

## Price and statement

Use the [forced endpoint bit](../../../../../../CONTROL.md) at locality one on $m$-bit vertices, with [fixed-width binary records](https://github.com/amcnamara/research-complexity/blob/2a44339bfb25ac29635ad6ccbeab19d0ff4f74c2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-affine-terms/upper.md). All bits, including every name, are visible. Let $`C_{1,m}(\eta)`$ be the minimum $`\sum_j |c_j|`$ for a single real function

```math
 g(x)=c_0+\sum_j c_j [A_j x=b_j]
```

where the sum runs over paid terms, $`c_0`$ is free and each system is over $`\mathbb F_2`$ on the printed bits, with arbitrary rank. For each dimension and accuracy the coefficients and systems can be chosen afresh. The same function must be within $`\eta`$ of the correct bit at **every** promised red and blue description. There are no helpers or shared computations, no randomness, no restriction on coefficient precision or list length, and no condition on mixed inputs.

Write

```math
 N=2m(3+\lceil\log_2(m+1)\rceil),\qquad
 L=\min\{m,\ln(1/\eta)\},\qquad L=m\ \text{at }\eta=0.
```

Uniformly for $`0\le\eta\le1/3`$ as $m$ grows,

```math
 \boxed{\displaystyle
 \log_2 C_{1,m}(\eta)
 =\Theta\!\left(\sqrt{mL}\log(m+1)\right)
 =\Theta\!\left(\sqrt{NL\log N}\right).}
```

The same order holds when charging the constant, requiring literal products alone, or doing both. The lower bound allows arbitrary affine systems and a free offset. The upper bound pays even for the constant and uses literal products alone.

In particular $`\log_2 C_{1,m}(\eta)/N=\Theta(\sqrt{L/m})`$. Along any error schedule the price is $`2^{\Omega(N)}`$ **if and only if** $`\ln(1/\eta)=\Omega(m)`$, equivalently $`\eta\le\exp(-\Omega(N/\log N))`$. For example inverse polynomial error in $N$ with a fixed positive exponent costs $`2^{\Theta(\sqrt N\log N)}`$. At $`\eta=2^{-b}`$ for $`b\ge2`$, replace $L$ by $`\min(m,b)`$ up to constants. This measures uniform output error. It gives no required bit length for any individual coefficient.

## Where the error goes

The [earlier unary comparison](https://github.com/amcnamara/research-complexity/blob/2a44339bfb25ac29635ad6ccbeab19d0ff4f74c2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-affine-terms/unary.md) treated exact representation and fixed positive error. I had worked on that argument and the [earlier merged-term test](https://github.com/amcnamara/research-complexity/blob/77d71c52ed51a82868366351b5d57d7dd562aa7a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-merged-terms/result.md). Before checking the comparison with fully promised projections I predicted the displayed uniform order. The two main risks were the absolute weight of a signed test under perturbation and the unusually large expectation of a repeated frequency under ordinary sampling. Both affect the proof.

1. [Uniform upper bound](upper.md). The [three-step identity](https://github.com/amcnamara/research-complexity/blob/6579feed7ae7e5db0e347673b9cee6129c5e1043/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition/wires.md) needs two tests for zero disagreements. Use exact roots at low positive counts and normalized Chebyshev factors at geometrically increasing thresholds. The degree is $`O(\sqrt{mL})`$. Each count has polynomial paid mass by enumerating the bounded number of records read per coordinate, and the recurrence also controls the absolute coefficients. This gives a single approximation to a Boolean completion, with range in $[0,1]$ even off promise.
2. [Error amplification](order.md). The exact signed test alone does not bound the error until one controls its total absolute weight. Randomize the order of the main positions. Fixing the two intermediate lists leaves a uniform cycle. The different next choices occupy disjoint live names before the signed correction, saving a factorial in squared norm. Fixing the order instead preserves cancellation for every character on every printed bit. On $`5r+1`$ vertex bits the same test has variation at most $`10^r`$ and forces mass at least $`(1-10^r\eta)(r^{1/4}/(4e^2))^r`$ for powers of four $`r\ge4`$. Padding gives the full lower bound for $`L=\Omega(m)`$.
3. [Sampling without replacement](sampling.md). The expectation of a character when each row breaks independently with probability $p$ has degree at most the number of active names. Discarding large active counts and testing the remaining polynomial against $`(1-p)^n`$ gives log mass at least $`\Omega(\sqrt{mL}\log(2m/L))`$. This suffices for $`L\le m^{49/50}`$. An explicit repeated character shows the limitation of that particular moment estimate.
4. [Projection on a random cycle](cycles.md) and [two joined segments](transition.md). In the latter note let $n$ denote its chosen final segment size, a constant fraction of $m$. For $`n^{49/50}\le L\le n/16`$, choose $`s=\lfloor\sqrt{nL}/100\rfloor`$. Many infrequent letters already give $`n^{-\Omega(s)}`$ cancellation. For the remaining high active counts, interpolation in the number of exceptions and a symmetric tensor estimate give a correction of weight at most $`e^{-s/2}`$ on the final segment. Multiply this by the **blue part only** of the order test on a short initial segment. Its first dead name guarantees the promised answer for every later choice. The joined test has weight at most $`1+e^{-s/3}`$ while all discarded characters now cost at most $`n^{-\Omega(s)}`$ each. The same polynomial comparison supplies the missing logarithmic factor. Below this range use step 3, above it step 2.

## Gain over symmetric signed weights

Here is a control on the very same one-name-per-slot cycle in [the order test](order.md). At exactly $j$ uniformly chosen first arrows replace the live choice by independent uniform dead names. Let $`D_j`$ be that probability law and try arbitrary real layer weights $`\mu=\sum_{j=0}^n d_jD_j`$. The bit integral is $`d_0`$ because every nonempty break gives blue. To test a free offset we need $`\sum_j d_j=0`$.

Take the product of the signs of a single address bit across all first arrows, ignoring the final pair-product bit. Without breaks this character is a fixed sign, since each live name occurs once. With any breaks its expectation is zero, since a fresh uniform dead name has balanced address bit. Thus a single affine parity indicator has integral of magnitude $`|d_0|/2`$. Even with zero error the usual ratio of bit integral to largest absolute term integral is at most two for this class of weights. Pointwise error only subtracts $`\eta\|\mu\|_1`$ from the available signal. The same obstruction holds for signed choices of the break set independent of the names. This comparison concerns this specific symmetric experiment.

The [order correction](order.md) instead lets the signed change at a dead row depend on later frequencies. It suppresses that parity and all other printed characters together, while averaging the order controls variation. This is a gain in the signed lower-bound test. The ordinary endpoint divergence identity still gives the bit. With free mixed answers a test must have zero net weight at each mixed description, since otherwise changing just that value shifts the integral arbitrarily. Here the first dead row keeps the correction entirely blue before cancellation.

Physical reuse changes the price. If one pays once to compute the consistent bits $`I,J,c(u),c(v),c(u\oplus v)`$ from [the unary identity](upper.md), the remaining answer has paid literal mass at most three,

```math
 (1-I)c(u)+I(1-J)c(v)+IJc(u\oplus v).
```

These bits have polynomial Boolean cost by the bounded record traces and conjunctions. Counting their gates once and allowing reuse does not pay for expanding their products into original print literals. No lower bound on such shared computations follows.

## Comparison with a fully promised image

In the [PARITY comparison](https://github.com/amcnamara/research-complexity/blob/70a970954605cd709d623240c8d68e8a15cdf309/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-total-unary/result.md), every raw setting of one independent Boolean cube prints a promised unary instance by literals and constants. The [short constant face](https://github.com/amcnamara/research-complexity/blob/1e0b9841b4de6db68597632f3439e74ff58ac086/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unary-gap/projection.md) applies repeatedly under restrictions. For a minimum exact list of $s$ literal products modulo two with $`m\le(s+1)^{O(1)}`$, the resulting exact real literal mass on that image is at most $`2^{O(\log^3(s+1))}`$. The upper bound passes to affine indicators. Pulling a printed affine system back through a literal printer gives an affine system or a constant. Conversely one can use a representative printed occurrence of each visible raw variable.

On the [product of block parities](https://github.com/amcnamara/research-complexity/blob/70a970954605cd709d623240c8d68e8a15cdf309/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-total-unary/blocks.md), nonconstant for positive block size and count, the free-offset affine price at the requested errors is exactly $`1-2\eta`$. The odd parity conditions together form one affine system. Give its indicator coefficient $`1-2\eta`$ and offset $`\eta`$. Conversely two opposite inputs force a gap at least that large, and each indicator changes by at most one. This differs from the [positive-error literal lower bound](https://github.com/amcnamara/research-complexity/blob/70a970954605cd709d623240c8d68e8a15cdf309/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-total-unary/error.md) there.

Here one common representation must work simultaneously on all the synthetic descriptions used in each test. They allow coupled permutations, repeated names and arbitrary choices past a first dead name. Each tested description is promised. There is no requirement that their independently varied print bits would give a promised cube. Separate inexpensive lists on individual images need not agree or extend with the same cost to the union.

## Probability, time and the remaining question

A deterministic Boolean output at error below one half must be exact on the promise. A random Boolean output wrong with probability at most $`\eta`$ **at every promised input** has mean within $`\eta`$ there. If the sampled functions also have representations in this dictionary, averaging with an input-independent distribution of finite expected mass and integrable offsets yields a real approximant of at most that expected mass. At fixed dimension there are only finitely many different indicators, so the coefficients can be collected before averaging. A probability guarantee by itself supplies no such budget. An error rate averaged over inputs need not even give the pointwise guarantee on the mean.

The unary identity already computes the bit in polynomial time. The lower bound excludes a general polynomial-mass conversion of these computations into the indicated sums even at constant error. It gives no time lower bound. To use such prices on harder promises one still needs a property forcing **every** efficient separator there to have a cheap representation, surviving gate sharing and arbitrary completions while excluding this unary example.

A separate decision suggested by the comparison is whether a **single** entirely promised unary literal image, without a bound on parity list size, can force $`2^{\Omega(N)}`$ exact affine mass. Test the cost of making both relay bijections vary under independent literals without admitting a mixed setting. The present tests range over correlated descriptions and the block example is cheap in this dictionary.

## Prior results and coverage

* [Buhrman, Cleve, de Wolf and Zalka, v1](https://arxiv.org/pdf/cs/9904019#page=1) and [de Wolf, v1 Theorem 1](https://arxiv.org/pdf/0802.1816v1#page=2) give the small-error approximation context for OR and symmetric functions. Degree alone gives no absolute mass bound after substitution of name-dependent records. The direct calculation in [upper.md](upper.md) includes both charges.
* [Eberhard, Manners and Mrazović, v1 Theorem 4.1 and its proof](https://arxiv.org/pdf/1510.05987v1#page=10) treat Fourier coefficients of bijections using multiplicities and a Gaussian moment argument. [Carlen, Lieb and Loss, Theorem 1.1](https://intlpress.com/site/pub/files/_fulltext/journals/maa/2006/0013/0001/MAA-2006-0013-0001-a001.pdf#page=1) give a sharp permanent bound in terms of column norms. Our projection needs total absolute weight after retaining a random subset of a single cycle, with complex factors on selected frequencies. The order argument also has two arbitrary arrays of relay phases. The estimates needed here are derived in the notes.

Searches covered the shared program records, historical and paper semantic indexes and the offline academic graph for affine mass, small-error approximation, permutation Fourier coefficients and permanent estimates. The history index warned of staleness. Reference and citation searches included arXiv 0802.1816, cs/9904019, 1510.05987, math/0508096 and DOIs 10.26421/qic8.10-4, 10.1109/sffcs.1999.814607, 10.4171/jems/841 and 10.4310/maa.2006.v13.n1.a1. The [local graph coverage](../../../../../../../../graph/knowledge/README.md#academic-graph) includes S2AG computer science from 10 November 2026 with citing years from 2020, July 2026 Crossref to arXiv matches and local arXiv metadata through 25 December 2026. Several reference lists were empty and the permanent and bijections papers had gaps in S2AG coverage. Other editions and priority remain unresolved. The comparison uses the linked primary versions.

## Verification and replay

[filters.py](filters.py) checks 2,238 rational count evaluations and every pair of counts and colours at the sampled widths through 17. [order_check.py](order_check.py) counts 3,456 joint order and relay cells and checks two signed corrections under all 24 relay relabellings at four positions. [cycle_check.py](cycle_check.py) checks joined support, cycle completion counts, the moment identity, 6,006 interpolation cases and balanced repeated frequencies. These are finite controls.

[Order.lean](Order.lean) checks the disjoint energy step given the row operator estimate, the factorial recurrence, variation and pointwise loss. [Join.lean](Join.lean) checks the finite loss bound and character factorization for the joined test given the support inequalities, norm bounds and projection identity. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` for the eight lemmas. The graph instantiations, conditioning, Fourier and projection estimates, approximation, and asymptotic conclusions are hand proofs. There is no linked independent review here.

For the symmetric comparison the following control enumerates all 15,000 choices at four positions after marginalizing the relay records. The sign sums by break count are $`(24,0,0,0,0)`$. The last check compares both expressions for the bit on all flag and colour assignments.

```python
from itertools import combinations, permutations, product
from math import prod
rows = range(4)
for j in range(5):
    signs = []
    for live in permutations(rows):
        for cut in combinations(rows, j):
            for dead in product(rows, repeat=j):
                names = list(live)
                for i, h in zip(cut, dead):
                    names[i] = h
                signs.append(prod((-1)**(h % 2) for h in names))
    assert sum(signs) == (len(signs) if j == 0 else 0)
    print(j, len(signs), sum(signs))
for i, j, a, b in product((0, 1), repeat=4):
    assert (1-i)*a+i*(1-j)*b+i*j*(a^b) == a+i*(b-a)+i*j*((a^b)-b)
```

Replay the remaining checks from the repository root with the pinned sibling math checkout.

```sh
set -eo pipefail
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unary-accuracy
for f in filters order_check cycle_check
do
  python3 -B "$d/$f.py"
done
node graph/github_math.cjs "$d"/{upper,order,sampling,cycles,transition,result}.md
node --test graph/test_markdown_math.cjs
work="$PWD/$d"
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
for f in Order Join
do
  lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/$f.lean"
done
```
