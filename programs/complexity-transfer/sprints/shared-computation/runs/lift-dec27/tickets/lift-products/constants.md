# Degree and size audit for the bundle comparison

This note records a second way to track the assumptions in [the product results](positive.md). It gives a hand proof of the degree input using the established signed-cut argument and one explicit set of sufficient parameters for [bundle.md](bundle.md). The new bundle lifting argument remains a candidate. The [previous full Index route](../lift-synth/degree.md) keeps its separate external status and much smaller sufficient constant.

## Exact precedent for half the balanced cut

For the mod-two Tseitin polynomial system the signed monomial equivalence and preservation under multiplication are in [Buss, Grigoriev, Impagliazzo and Pitassi, §6, Theorem 10 and Lemmas 12–14, pp. 15–17](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/lineargaps/journalfinal.pdf#page=15). Their stated expansion normalization uses vertex neighborhoods. I found an exact match for the balanced edge-cut constant in [CSLib Frontier, `minBalancedCut_le_two_mul_of_pc_refutableInDegree`](https://github.com/cslib-community/cslib-frontier/blob/f8c5ccffca36d777e61e598ebd6148ac8781d79d/CslibFrontier/Logics/Propositional/Algebraic/PolynomialCalculus/Tseitin.lean#L289-L304) and [its generated specification](https://www.cslib.io/cslib-frontier/CslibFrontier/Logics/Propositional/Algebraic/PolynomialCalculus/Tseitin.html). Over a field where two is nonzero, for a connected multigraph on at least two vertices, the degree is at least half the minimum middle cut. The sources use clause polynomials and Boolean axioms. I read the declaration at the displayed revision without a local rebuild. No priority claim attaches to this estimate.

For the loopless graph and vertex-answer convention here, every initial cube with one common defective vertex must fix that vertex's entire star. Flipping any still-free incident bit would change its parity. Its indicator is therefore a wrong-pattern axiom multiplied by the extra fixed literals, derivable one factor at a time without exceeding the width of the cube. A factor $1-x$ uses subtraction from the line before multiplication by $x$. Allowing Boolean axioms in the comparison theorem only strengthens the available proof system. Thus the form of the initial cubes is compatible with this lower bound.

## Direct check of the implication

Take a connected loopless graph on $`t\ge4`$ vertices. Write $b$ for the minimum cut size among shores with both sides of size at least $t/3$. Let the characteristic be zero, as for the rationals in this ticket. Suppose $`2d\lt b`$. Write $c(S)$ for the sum of charges in $S$ modulo two and $`\delta(S)`$ for its cut. On Boolean inputs use characters $`\chi_A=\prod_{i\in A}(1-2z_i)`$ for edge sets $A$. A polynomial of degree at most $d$ is represented on the cube by a unique linear combination of characters with $`|A|\le d`$. This does not assume any Boolean reduction in the derivation.

Relate two such sets $A,B$ if $`A\mathbin{\triangle}B`$ is a cut. When related, there is a unique shore $S$ of size below $t/3$ giving this cut, by connectivity and the cut size bound $2d$. Give the relation sign $`(-1)^{c(S)}`$. These signs compose. If $S,T$ witness two successive pairs, $`S\mathbin{\triangle}T`$ gives the end-pair cut, has fewer than $2t/3$ vertices and has boundary at most $2d$. It must have fewer than $t/3$ vertices. The charge signs multiply as required.

Map the characters linearly to one basis vector per class, with signs determined relative to an arbitrary representative. Every initial cube indicator of degree at most $d$ maps to zero. For a violated vertex $v$, multiplying that indicator by $`\chi_{\delta(\{v\})}`$ as a Boolean function scales it by $`(-1)^{1+c(\{v\})}`$. But every support in the expansion lies inside the fixed coordinates, so toggling the star stays inside the cap. In the class map this multiplies by the opposite sign $`(-1)^{c(\{v\})}`$. The two descriptions force zero.

Vanishing is linear. If nonzero $p$ can be multiplied by $`z_i`$ under the degree cap in the ordinary polynomial ring, its degree is at most $d-1$. Translating its character supports by symmetric difference with $`\{i\}`$ keeps them under the cap and preserves every within-class difference and sign. Therefore the translated sum still vanishes under the class map. Subtracting and dividing by two gives the same for $`z_i p`$. The zero polynomial needs no argument. The constant one has nonzero image, so no such refutation exists. This proves the degree bound used here even without importing a formal development.

## One simultaneous choice of constants

For $`0\lt\alpha\lt1`$ in [bundle.md](bundle.md) the following large constants suffice, without any optimality claim.

```math
p=2^{-65536},\qquad
k=2^{\lceil28/\alpha\rceil},\qquad
m=2^{65541+\lceil 2^{23}k/\alpha\rceil},\qquad M=km.
```

* For the rare binary channel in the entropy calculation use $v=1/16$ and $`\tau=1/1024`$. Both reference probabilities $w=p$ and $w=1/m$ are at most $`2^{-65536}`$. At $`z\le\tau`$ the ratio is at most $`2\tau/[v(1-w)]\le1/16`$. Otherwise the numerator is at most $`4\log 2`$ since both reference output probabilities are at least $1/16$, and the denominator is at least $`63\log 2`$. Thus the required $1/8$ bound holds.
* The enlarged squared-moment constant is $`C'=(1-p)^{-3}(4/p+1/(1-p)-3)\lt32/p=2^{65541}`$. For $q=kn$, $`s\le2^n`$ the two exceptional-selector probabilities together are bounded by $`2s(2e/p)^q\Delta^{1/4}`$. Its base-two logarithm is at most
```math
1+n+(65539+1/4)q-\frac{\alpha n}{64}\log_2(m/C')
\ \le\ 1+n+(65539+1/4-131072)q\lt0.
```
* The final cover estimate has base $`32e^6 k^{-5\alpha/8}\le32e^6 2^{-17.5}\lt1/2`$. Both choices work independently of $n$ and the candidate DAG.

## Two readings for WIDTH

For [WIDTH](../lift-width/width.md) at `b17b22d8af279e640c0116c137e3d3ed8b77ec4f` write $`n=12q_0^2`$ for the number of original edges. Its cut calculation uses the two shears with multiplier two, their unit translates and the four inverses, as in [Hoory, Linial and Wigderson, Construction 8.1 and Theorem 8.2, p. 503](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/LinialHooryWigderson_expander_survey.pdf#page=65). The spectral bound yields $`b\ge n/135`$ by WIDTH's eight-cycle estimate. Take $`\alpha=1/300`$.

1. **Changed host.** In [the parallel construction](ternary.md) use this cubic graph as the logical graph. The simple host has $N=(M+2/3)n$ vertices, maximum degree $3M$ and fixed positive edge expansion. For every prescribed odd charge, the first argument above and the candidate lifting lemma give
```math
s\gt2^n=2^{N/(M+2/3)}.
```
Only a defective vertex is required. The [GAME product comparison](receivers.md) therefore also gives at least $(s-1)/2$ internal monotone gates using the corresponding product ports when $s$ denotes the minimum vertex search size. The degree is fixed, so the port count is linear in $N$ with a large constant.
2. **Routed source.** A ternary bundle row with one wildcard per logical bit has $`Q=M2^{M-1}`$ possibilities **per bundle**. Use its code as Alice's Index address. Bob tabulates the parity of the common bits at each compatible address and chooses arbitrary values elsewhere. A full Index DAG on this alphabet therefore gives a DAG with full covers on the restricted row domain, correct on every compatible pair, with the same physical nodes. If the full ternary row domain is desired, one can instead use $`3^M`$ addresses and the same rule. For $Q$ the proof of [bundle.md](bundle.md) works by taking the initial row domain to consist only of one-wildcard words. Its first projection uses only padded rows with one exposed wildcard per logical bit. The covering argument for children needs all Bob words at such a fixed row. No other row is used in the inference or the count.

The second reading also works after deleting one arbitrary logical edge. The graph stays connected by [the two-edge check](receivers.md) and $b$ drops by at most one, so $`2\lfloor(n-1)/300\rfloor\lt n/135-1`$ for all sufficiently large $n$. The full Index bound for the source in [positive.md](positive.md) can thus alternatively use $Q$ and this logical family. Its consecutive orders have ratio tending to one, allowing the required choice of a small constant times $`N/\log N`$. This gives the same asymptotic residual theorem, with a different constant and the new lifting proof as a premise. The earlier explicit $`2^{32784}`$ address witness still comes from the external December 23 all-degrees proof. Neither reading supplies an all-charge lower bound on the original unsplit WIDTH cubic host.
