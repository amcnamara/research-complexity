# A unique actual pair on each singleton side

**Strengthening of [the characterization](counts.md).** Fix the old predicate once and for all. Accept **every** pair of nonzero genuine endpoints bearing the same label, with the product of their incoming-minus-outgoing signs. There is no other old word, auxiliary bit or multiplicity. Even on the subfamily below, normalizing this one list under the specified policy with polynomially many accepted tags per pair is equivalent to (1). Every singleton in the subfamily has **exactly one pair**. Both singleton labels, disjoint inputs and doubly mixed inputs occur. All accepted tags still exhibit a pair, including off promise.

## Construction

Given an arbitrary witness circuit $U$ on $n$ bits, write $`z_0=0^n`$, $`r=\#\{z:U(z)=1\}`$ and $`u=[r\gt0]`$. The vertices on each side are $(z,t,j)$ with two port bits $t,j$. Activate a block $(z,t)$ by the indicated Boolean gate on each side.

```math
G_1(z,t)=[z=z_0],\qquad
G_2(z,t)=([z=z_0]\land\neg t)\lor(t\land U(z)).
```

On an active block set $S(z,t,j)=(z,t,1)$ and $P(z,t,j)=(z,t,0)$. On an inactive block set **both** proposals to $(z,t,1-j)$. The latter gives a two-cycle with no answers. Both graphs activate the root block, so zero is a valid source and its neighbour is a sink. Among active blocks exactly the nonzero words are answers, with sign $2j-1$. These claims follow directly by testing the two compositions. Equality to zero, port selection and all additional output bits cost $O(n+1)$ binary gates and references beyond $U$ up to a constant number of copies. Charge all names and wires as in [the size convention](counts.md).

Let $`a=(z_0,0,1)`$, $`d=(z_0,1,0)`$ and $`e=(z_0,1,1)`$. Choose either baseline colour $b$. Use answer labels

```math
L_1(z,t,j)=b\oplus j,\qquad L_2(z,t,j)=b\oplus t.
```

The excluded root can always be labelled zero separately. These are explicit label circuits, with arbitrary circuit descriptions as in the assigned intersection model.

* The left answers are $a,d,e$. Only the detached source $d$ bears $b$.
* The right answers are $a$ of colour $b$ and $(z,1,0),(z,1,1)$ of colour $1-b$ for every accepting $z$.
* The complete old list contains $(d,a)$ of sign $-1$ over $b$. Its remaining words are exactly $(v,(z,1,j))$ for $`v\in\{a,e\}`$, $U(z)=1$ and $`j\in\{0,1\}`$. They bear $1-b$ with sign $2j-1$.

[Pairs.lean](Pairs.lean) proves the source and answer tests, this pair classification, the unique and mixed cases, and the port and distinguished pair signs, for arbitrary Boolean $U$. Complementing both labels covers the other singleton. As a disjoint control include the same graphs with all left answers labelled zero and all right answers labelled one.

| Input | Common labels | Old words | Old net | Required new net above $(d,a)$ |
|---|---|---|---|---|
| $r=0$, either $b$ | $`\{b\}`$ | $1$ | $-1$ | $+1$ |
| $`r\gt0`$, either $b$ | $`\{0,1\}`$ | $1+4r$ | $-1$ | $-1$ |
| Disjoint control | $`\varnothing`$ | $0$ | $0$ | No copies |

The full old net in the first two rows is identical. For constant true $U$ there are $`2^{n+1}`$ cancelling pairs of opposite colour. The verifier can check a single presented pair directly from the proposals and labels even in this case.

## What forces the count

The single printed pair $(d,a)$ is always accepted in the first two rows. If $u=0$, no other old word passes and projection forbids any contribution elsewhere. If $u=1$, preservation fixes the sum above that pair regardless of the other words. Thus its net is $1-2u$. Adding one positive code to **all** signed copies over that pair gives $`\gamma=2(1-u)`$. Equivalently, omit the distinguished negative if identifiable. The strict, weak and mixed pair construction in [the single-word proof](counts.md) expresses $`\gamma/2`$ by polynomially many accepted terms. Subtract it from one to obtain the indicator $u$ and hence (1). The converse construction keeps each word, sign on its distinguished copy, and label, so the actual endpoint pair remains available to the checker on every accepted tag.

Only the free mixed policy for the baseline colour is needed for this reduction. That colour has a single pair, so even preserving the sum for that colour suffices. Knowing only the **global** mixed total would not by itself identify this one contribution in the calculation. If the mixed requirement is dropped on this subfamily, simply add two positive copies over $(d,a)$ whenever present. The disjoint control stays empty. Dropping projection on singleton inputs would also invalidate the extraction. This is a gain over using two syntactically selected words, since an exponentially large list outside the promise is allowed and the old predicate has no special branch.

## Two controls on the sign

Change the first label to $`b\oplus t`$. Only $a$ bears the baseline colour among left answers, and $(a,a)$ is positive. Retaining the old list unchanged works on this subfamily. Instead use $`b\oplus(1-j)`$ on the left. Exactly $(a,a),(e,a)$ bear the baseline colour, both positive. Summing above them gives $1+u$, so subtracting one proves (1) directly. This latter test also works for the all-positive version of the complete pair list.

These are statements about **unique common endpoint pairs** on the singleton sides. The first graph still has three answers, and when $u=1$ the second graph can have many. No conclusion about a promise of one endpoint in each factor or a graph realizing the tags is needed.

## If only singleton inputs have a size limit

Here is a separate exact comparison for uniqueness. Keep the complete list with its product signs. On every singleton require exactly one actual pair as a domain restriction. Retain **all** earlier projection, sign, normalization and free-weight rules. Now bound the accepted tag count only on singleton inputs. This version is equivalent to ordinary $`\mathsf{NP}\subseteq\mathsf{SPP}`$. Three accepted slots suffice there and can be necessary. The same result holds on just the displayed subfamily.

**Necessity.** Use the negative pair above. Its sum is still $1-2u$. The same pair identity gives a difference of two polynomial time witness counts for $u$. The count of passing codes on mixed inputs can now be exponential, which is permitted for SPP. The pair word length and checking time remain polynomial.

**Sufficiency.** For any old pair of label $b$, let $Q$ mean there is an actual pair of the other label. Under the stated containment there is a signed list of net $[Q]$ that is **literally empty** if $Q$ is false. To see this, require an actual opposite pair $v$ and use above it one positive slot and a negated signed representation of the indicator of an earlier opposite pair. Existence of such an earlier pair is in NP. Its signed representation has polynomial code length by SPP containment. When opposite pairs exist, exactly the least one has net one and all others have net zero. When there are none, every code fails the actual pair test.

Leave positive old words unchanged. Above each negative one retain it, give it two additional positive slots, and add two distinct negated copies of this list for $Q$. On a singleton the sole word has net one with at most three accepted tags. A sole negative needs both extra positives. On a mixed input $Q$ is true at every word, so the correction $2-2[Q]$ vanishes above that very word. On disjoint inputs there are no old pairs. This last fact is essential for this construction. An arbitrary unrelated word could otherwise have $Q$ false on a free input. No step requires deciding uniqueness.

Consequently the [shared oracle](oracle.md) also localizes a cost. Apply this construction with its bound of three on the singleton sides. Every correct predicate satisfying that singleton bound on the explicit family must incur the oracle's exponential count above the fixed negative pair **on mixed inputs** infinitely often. This inference uses both the oracle lower bound and the new bound on singletons. It does not place the cost for transformations unconstrained on both sides.
