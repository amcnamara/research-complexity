# A lower bound for monotone simulation by signed calls

**Decision on the middle layers.** A fixed monotone template using the supplied circuit only by substituting wires for literals needs superpolynomially many calls on every diverging central width, including $D=\lfloor\log_2\log_2\log_2 N\rfloor$. The bound allows unrestricted sharing, arbitrary depth, access to both output signs and inputs to calls chosen using earlier answers. It leaves open a monotone simulation chosen by inspecting the target's internal gates.

## The interface

Identify words on $N$ bits with their supports. An ordinary circuit has binary AND and OR, unary NOTs and one output. Push negations to the leaves by keeping both signs of each gate, with linear overhead even in a DAG. A **call** plugs $2N$ wires into the positive and negative literals of this signed circuit. It can return both output signs at once. On exact pairs $`(p_i,r_i)=(z_i,1-z_i)`$ it returns $`(f(z),1-f(z))`$. Elsewhere the signed AND and OR gates still run. All occurrences of one signed literal get the same wire in that call.

A template is fixed independently of the target and its description. Between calls it may use any target-independent monotone maps for free. A wire may feed any number of consumers. Restrictions use constants in the corresponding pairs. Masks, thresholds, recursive calls on restricted inputs and merging common subcomputations are allowed. Count each distinct call site once, even if reused arbitrarily. We do not add the internal gate counts of copies. If the output signals of all calls are materialized, a polynomial-size DAG has only polynomially many distinct pairs of output wires. Sites giving identical pairs for **every** target and input can reuse the earlier site. Redesign eliminating the interfaces needs a separate analysis.

## The bound

Take layers $a$ through $b$ with $`0\le a\lt b\le N`$. Set $`d=b-a=D-1`$. For any $`a\lt m\le b`$ define

```math
\rho_m=\frac{\binom{m-1}{a}}{\binom b a}+\frac{\binom{N-m}{b-m}}{\binom{N-a}{d}}.
```

Suppose a template with at most $q$ calls works for all total monotone targets of ordinary size $O(N^2)$ (the explicit examples below suffice). It must agree on the band, with no requirement elsewhere. Even a target-independent distribution of templates with pointwise error at most $`\epsilon\lt1/2`$ satisfies

```math
q\rho_m\ \ge\ 1-2\epsilon. \qquad (1)
```

Choose $`a=N/2`$ for even $N$, $`1\le d\le N/4`$, and $`m=a+\lceil d/2\rceil`$. The first ratio is a product of $`b-m+1`$ factors at most $d/b$, the second of $m-a$ factors at most $d/(N-a)$. Consequently

```math
q\ \ge\ \frac{1-2\epsilon}{2}\left(\frac{N}{2d}\right)^{\lceil d/2\rceil}. \qquad (2)
```

For fixed error below one half the bound exceeds every fixed power of $N$ when $`d\to\infty`$. Split at $`\sqrt N`$ to see this. Thus one ordinary exponent such as $A=3$ suffices to defeat the universal template proposal. At $d=0$ one exact layer needs just one call with negative rails supplied by the threshold on the other bits.

## Why a reversal forces a shared word

Supply a legal circuit for each target whose positive signed output is

```math
Q_f(p,r)=\left(\bigvee_i p_i r_i\right)\lor
\left(\left(\bigwedge_i(p_i\lor r_i)\right)\land f(p)\right).
```

Here the examples have small monotone circuits for $f(p)$. Use ordinary literals and their negations to implement the guard before pushing signs. The other output is the dual $`1-Q_f(1-r,1-p)`$. Both signs are independent of the target off exact pairs. On a missing pair $00$ without a clash both outputs are zero. On a clash $11$ without a missing pair both are one. If both kinds of error occur the pair of outputs is $`(1,0)`$. These guards preserve the target on ordinary inputs and use $O(N)$ additional gates. Descriptions can be padded to common size.

If ordered rails in two runs give a strict drop on either output, the rails must be **identical and exact**. Indeed if either tuple is inexact, evaluate both using the other run's target and invoke monotonicity. Two ordered exact tuples agree coordinate by coordinate.

For each $a$-set $X$ and $b$-set $Y$ use the threshold $`H(Z)=[|Z|\ge m]`$ and the targets

```math
F_X(Z)=H(Z)\lor[X\subseteq Z],\qquad
G_Y(Z)=H(Z)\land[Z\not\subseteq Y].
```

They have binary monotone size $O(N^2)$ by threshold dynamic programming and an AND or OR of selected bits. On every incident pair $`X\subseteq Y`$, compare input $X$ with target $`F_X`$ to input $Y$ with target $`G_Y`$. Desired outputs are one and zero. Each endpoint experiment is fixed independently of its neighbor.

Fix the random seed. If the outputs drop, take the first call whose outputs drop on either wire. Until then all wires have been ordered by monotonicity, so this call uses the same exact word $Z$ in both experiments. Since $`F_X\ge H\ge G_Y`$ everywhere, only the positive sign can drop. Then either

* $`|Z|\lt m`$ and $`X\subseteq Z`$, or
* $`|Z|\ge m`$ and $`Z\subseteq Y`$.

The word need not lie between both endpoints. Requiring that stronger condition would miss possible distinctions.

## Counting with overlap

Choose an incident pair uniformly. Conditional on $Y$ there are $`\binom b a`$ equally likely lower endpoints. For a fixed site the upper experiment supplies just one word, if exact. In the first case it covers at most $`\binom{m-1}a`$ possible $X$. Conditional on $X$ there are $`\binom{N-a}d`$ possible upper endpoints. In the second case the lower experiment supplies a word covered by at most $`\binom{N-m}{b-m}`$ of them. These estimates allow every overlap between sites, including repeated mistakes on the same inputs. A union bound gives at most $`q\rho_m`$ for a drop. Averaging over the common seed and applying the two pointwise error guarantees gives (1).

The count also applies if each site returns several signals and a drop requires a common distinguishing word in two lists of length at most $L$ determined separately by the endpoint runs. Replace $q$ by $qL$ by counting all candidates on the charged endpoint. In particular batching polynomially many restrictions behind one name does not fix the exponent.

## Relation to the question

[Kardeş, v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) uses a shorter band with a coordinate fixed to zero for each missing literal. The same child serves all occurrences. Grouping all orders of deletions into one state per subset gives up to $`\sum_{j=0}^d\binom Nj`$ states. Equation (1) holds even after redesigning the monotone wiring and choice of masks within the interface. [Artsemyeu, SparseWindow](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SparseWindow.lean) shares masked children and sets of colors for sparse windows. Its sufficient tail condition need not hold in the center. Dualizing an entire fixed construction exchanges AND and OR and swaps signs and rails, which the interface permits.

[Fathi, v1, Lemma 29, Theorem 84 and p. 240](https://zenodo.org/records/25582128) distinguishes a prescribed comparison with evaluation access from a compiler given a description. Here the task is the target value itself, and the restriction is monotone wiring to signed calls. The targets already have cheap monotone implementations when their descriptions are known. Thus neither the logarithmic band question nor even a smaller diverging width for unrestricted target-specific circuits is resolved. The [padding implication](../../../../../../../../metrics/2026-12-25-circuits/central-bands.md) would give an unbounded additive NOT saving from a fixed-exponent simulation. This route to its premise fails.

Hand proof. No sparse hard-host premise, inversion lower bound or complexity separation is used. Priority and independent review are open.
