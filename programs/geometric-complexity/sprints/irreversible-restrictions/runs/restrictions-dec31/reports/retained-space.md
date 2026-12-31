# How much of a proposed computation can an exact child keep?

**Supervisor · [signed](../../../../../OBLIGATIONS.md) · adverse result, unrestricted rate Open.** A cheap repair can require changing far more old readings than the number of maxima proposed for deletion. The count is of *signals*, so even one change in wiring could suffice. I give a test on the entire space of admissible extensions, including those whose intermediate inputs are unrelated to the original ones.

Use the [all-price model](../../../SPRINT.md) on binary singles and distinct pairs with $`D_j=j(j+1)/2`$ coordinates. Homogenize any uniformly bounded absolute error by scaling inputs to infinity and dividing every signal by the scale. Count each physical maximum once, with free arbitrary signed linear maps, fan-out, depth and raw bypasses. Let $G(j)$ be the exact minimum for the support $h_j$. Everything below concerns one complete child of length $n$. The argument has no transfer to the separate unrestricted two-lift minimum.

## The part that can already be built

Use the notation of [internal progress, (6)–(8)](../tickets/ir-internal/progress.md) at `89754e41e1547341321780aa8361183a4a5e91d9`. Let $L$ be the span of raw child coordinates. Work in functions on the whole price space. A **generated** space starts at $L$ and adjoins $`H(a)=\max(0,a)`$ for any $a$ in the current space, finitely many times. Write $`|U|=\dim(U/L)`$ for a space containing $L$. A generated space can be supplied for exactly $`|U|`$ comparisons. Skip each dependent output in generation order and substitute its available linear expression throughout. Conversely one maximum adds at most one dimension. This uses shared signals at all consumers.

Fix a finite-dimensional proposed space $W$ containing $L$ and $h_n$. Put $`t=|W|`$. Let $Z$ be the **largest generated subspace of $W$** starting at $L$. It exists. Choose one of maximum dimension and append the construction of any other one. The sum remains generated inside $W$, so cannot be larger. Put $`c=t-|Z|`$. The integer $B$ is the proposed allowance for additional dimensions, with total budget $t+B$. Below, any other preprocessing is part of the paid graph.

For any generated space $U$ put $`i=|U\cap W|`$ and $`e=\dim((U+W)/W)`$, so $`|U|=i+e`$. Consider states satisfying $`te\le Bi`$. A maximum-dimensional one exists since $L$ qualifies and $`|U|\le t+B`$. For **every** strict generated enlargement the increments satisfy
```math
                     t\,\Delta e \gt B\,\Delta i .                    \qquad (1)
```
Indeed, the larger state violates the budget ratio, and subtraction gives (1). Every state satisfying (1) for all strict extensions already contains $Z$. Appending $Z$ would otherwise give $`\Delta i\gt 0`$ at $`\Delta e=0`$. Even one available hinge in $`U+W`$ must already be in $U$.

## What an exact redesign must give up

Choose $d$ child labels and one outside selector. Fix the selector single price to one and all remaining prices except the $D_d$ group prices to zero. On this slice the target is $`1+h_d(v)`$. For a signal $f$ let $\pi f$ be its right directional derivative at $v=0$ along this slice, regarded as a function of the direction **modulo linear functions**. All generated signals are continuous piecewise linear. This operation is linear in $f$ and kills $L$. Write $`w=\dim\pi Z`$.

Let $X$ be the generated space of **any** exact child, in any representation. Then
```math
           G(d)\le \dim\pi X
               \le w+|X|-|X\cap Z| .                                \qquad (2)
```
For the first inequality, differentiate the graph on the slice. Each strict maximum gives its winning derivative. A tie gives at most one maximum, simultaneously in all directions. In gate order keep a basis of these derivative readings modulo raw linear forms and build only that basis. Whenever a reading is dependent, its derivative is available using the raw directions and earlier basis readings. The resulting single graph of cost at most $`\dim\pi X`$ computes $h_d$ exactly by positive homogeneity. For the second inequality take a basis of $`X\cap Z`$ and complete it inside $X$. Its old part supplies at most $w$ image dimensions.

Consequently every exact $X$ with $`|X|\le t+B`$ obeys
```math
        \boxed{\ \dim\big(Z/(X\cap Z)\big)\ \ge\ G(d)-w-c-B\ }.       \qquad (3)
```
This concerns even the ability to *read* old functions by linear recombination after replacing the graph. It does not require the new computation to keep any gate name or any given generation order.

If $`w+c+B\lt G(d)`$, every maximum-dimensional ratio state misses the scalar. It also has **no** exact extension at cost at most $t+B$, even allowing the final extension to ignore the ratio. Indeed it contains $Z$, contradicting (3) if such an extension exists. This tests the local rule that asks for a favorable block or an affordable extension at every incomplete state. A path avoiding that state, a larger allowance from unused budget, another $W$, and abandoning old functions all remain possible.

### A price independent of how the auxiliary is wired

For a generated space $V$ of fixed readings, grant access to $V$ for free and ask for the least further cost $R$ of the scalar. Then
```math
 R=\min_{X\ \mathrm{generated},\ h_n\in X}
               \dim\big(X/(X\cap V)\big).                           \qquad (4)
```
To see the upper bound, replay the generators of $X$ from $V$, retaining a basis modulo $V$ as above. For the lower bound append any auxiliary to the fixed graph, and take $X$ to consist of their joint readings. Its dimension over $V$ is at most the number of new gates. In particular for every exact $X$,
```math
           |X|\ge |V|+R-\dim\big(V/(X\cap V)\big).
```
So an internal correction may be cheaper than final recovery only after crediting lost readings. The amount credited is a dimension of the **combined** change. One altered wire can change an unbounded number of later functions.

## A scalable test with little excess

Set $`k=\lceil2\log_2(m+1)\rceil`$, $n=m-k$, $`p=\lfloor n/2\rfloor`$, $`T=m^2/\log_2 m`$. Fix any $p+1$ affinely spanning weights in $`\{0,\ldots,m\}^p`$ and take one generic center per weight as in the [checked list argument](../tickets/ir-check-lists/review.md) at `c1a800900120086390a9e19579d1fa20d8e64c04`. Each face completes the register to the weighted sum and projects onto every retained word. Use the same zero embedding of child directions throughout. The list and centers can be chosen after the graph. Let
```math
       N=p+1,\quad H_N=\sum_{j=1}^N 1/j,\qquad
       a=\left\lceil\frac{p(n-p)}{4 H_N}\right\rceil=\Theta(T).
```

Take a true minimum parent of size $M=G(m)$ and first wrap it by the [short construction](adaptive-markers.md#the-slice-and-the-short-construction) at `793807a20157c764d115624ba8cbbe33c2c5e946`. Take $`d=\lfloor m/\log_2^{3/4}m\rfloor`$ in the retained group outside the weighted labels. This adds $`K=2D_d+4=o(T)`$ maxima. The old copy still sees the actual price everywhere. Use generic probes for this supplied graph.

* If any probe is strict on at least $a/2$ old comparisons, its derivative on the **original** graph gives an exact whole child removing at least $a/2$ maxima at once.
* Otherwise, for large $m$ every single probe is strict on fewer than $a$ comparisons even counting the prefix. The checked harmonic argument gives a sublist with at least $`p(n-p)/(2H_N)`$ labels hit exactly once. Indeed the normal variations span every mixed price, two columns per touched gate suffice, and successive least-loss deletions give the harmonic factor. Reverse that chain from the empty list. Adding one probe changes the number of single hits by less than $a$. The first crossing of $a$ has $`a\le Q\lt 2a`$ and uses at least two probes.

Take **any** ordinary sublist in the second case with $`a\le Q\lt 2a`$. Use unit probe weights and the compensating base weight. Apply the combined operations gate by gate to the current inputs. A label strict exactly once becomes linear. Let $V$ be the generated space of these actual mixed readings, including the raw bypasses. At cost at most $`M+K-Q`$ it is generated by keeping one hinge at every nonzero hinge coefficient, with free linear output adjustments.

On the selector slice every mixed reading is affine near zero. In detail the prefix uses $`L_*=H(w_{\rm selector})`$, $`s=\min(L_*,H(-w_z))`$ for the low register bit $z$, and $`E=H(s-L_*)`$. The register single price is strictly negative at every probe since changing just that bit of the empty word loses. The minimum is strict on its first slot at every probe and tied at the base. In the mixed execution on the slice $`s`$ equals the number of selected probes and $`E\ge1`$. Both hinges supplying a group coordinate by $`H(v_i-E)-H(-v_i-E)`$ were tied at all centers and at zero. Both now vanish on the open unit box, so the old copy sees no group variation. Thus $`\pi V=0`$. At ordinary parent inputs $E=0$ and the same wiring is the identity.

This strengthens the fixed-reading obstruction in two ways.

1. For **every** space $W$ containing $V$ and the scalar with $`j=\dim(W/V)`$, its largest generated subspace $Z$ contains $V$. Therefore $`w\le\dim(Z/V)`$ and $`w+c\le j`$. Any allowance with $`j+B\lt G(d)`$ fails the local extension test above. This permits arbitrary extra desired functions, even ones not yet buildable. In particular $`j=O(Q)`$ and $`B=O(Q)`$ still fail, because the [reviewed bound](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` gives $`G(d)=\Omega(m^2/\sqrt{\log m})=\omega(Q)`$.
2. Every exact child $X$ requires at least $G(d)$ independent dimensions outside $V$ by (2) with $V$ in place of $Z$. If its cost is at most $`|V|+b`$, it must lose at least $`G(d)-b`$ dimensions of $V$. In the uncompressed physical budget $`M+K-Q+b`$ add the deficit $`M+K-Q-|V|`$ to the loss side. Equivalently, if one initially has $`M+K-Q`$ surviving slots and only $b$ extra ones, at least $`G(d)-b`$ of the initial slots must be dropped or supply readings outside $V$. This counts no independent gates for individual paths.

For the proposed $`W=V+\mathbb R h_n`$ and $`B=\lfloor Q/2\rfloor`$, at putative strict records tending to zero for $`f(m)=m^3/\log_2^2(2m)`$ the required loss is $`\Delta\le3kM/m=o(Q)`$. Hence $`t+B\le M+K-Q+1+B\le M-\Delta`$. The first case would already contradict the record. In the second case there is a state blocking the proposed universal extension guarantee **even with this reserve**. This is a statement about that allowance and supplied representation, independent of whether such records actually exist.

## Limits and checks

The control can be bypassed by feeding the raw group prices to the old graph for free. Old gate functions can all change. Choosing another target space that leaves a large part yet to be generated can also defeat the premise of (3). Thus neither the extra cost on a minimum nor a qualifying improvement for $G$ or $V$ follows. The next test is a paid block for readings still unavailable, or a proof that one can abandon enough old work while generating the new readings at a net saving.

The argument combines the author's [generation rule](../tickets/ir-internal/internal.md), [slice](../tickets/ir-scalar-repair/slice.md) at `ea1ced1f92e5018cdc6cdf42065513df7b2a72cf` and [offset basis argument](../tickets/ir-offset/events.md) at `5b5efff42702bd86d2c6c1fd866f7b9b2ea0397e` with the supervisor prefix. The count uses the prior harmonic unique-coverage result identified in the linked review. The contribution here is the simultaneous loss test for the largest generated subspace and its application to a whole neighborhood of choices of $W$ measured by added dimension. Priority is open. No independent verdict transfers.

[RetainedSpace.lean](RetainedSpace.lean) proves closure by appending, existence of the largest generated subspace, its containment under the one-hinge test, the image dimension estimate and the loss algebra. The analytic derivative and graph arguments, count and application are hand proofs. [Finite checks](retained_checks.py) test 144 slice evaluations over all orders of the four two-label scores. The paired readings in opposite directions give three independent columns modulo linear forms. The script also checks all 4,096 three-probe families on four labels, with 1,308 threshold crossings. These examples do not certify asymptotics.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/reports
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/RetainedSpace.lean")
python3 -B "$d/retained_checks.py"
node graph/github_math.cjs "$d/retained-space.md"
```
