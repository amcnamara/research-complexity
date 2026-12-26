# Can a common reduction move a negation to majority?

**COMPOSITION · statement for independent review · candidate.** There are small positive guards for which no polynomial list of total increasing outputs with negated majority suffices in the following model of access to the two branches. This is a limitation on a reduction, with **no** assertion that the unrestricted positive size of any of these outputs is large.

## The source

Identify words with supports. For a positive integer $d$ use

```math
m=2^{14}d^6,\qquad n=2dm,\qquad \ell=16d^2,\qquad Q=2^{d/32}.
```

Split the input into $d$ ordered pairs of blocks, each block of length $m$. Replace each block by its majority bit (ties accepted). Let $G$ accept if there exists a selection of one active block in each pair with an odd number of second blocks selected. The input to the NOT is $G$.

A target has two positive branches $`A\le B`$ with total increasing answer

```math
F=A\lor(B\land\neg G).
```

It suffices to require the following targets, indexed by $h$.

```math
A_h=G\land h,\qquad B_h=G\lor h,\qquad
h(w)=[X\subseteq w]\quad\text{or}\quad h(w)=[w\not\subseteq Y].
```

Here $X$ has $\ell$ ones per block and $Y$ has $\ell$ zeros per block. Any such target is allowed separately. These are ordinary single-output circuits with binary AND and OR, one unary NOT and unrestricted fan-out. The same $G$ can feed all three uses. All their sizes, charging the guard, are at most $`2n^2+4n+4d+5`$. The answer equals $h$ and has a linear positive implementation given its description.

## Common access

A single deterministic acyclic construction has to serve all these targets at the given $d$. It knows $G$. Its only access to the varying target is a **site** mapping a chosen word $w$ to $`(A_h(w),B_h(w))`$. There is no direct access to the description or to internal wires. The outer computation starts with the raw word and constants. It allows arbitrary increasing maps, sites and the following calls in any order, using earlier results. Both replies at each site are available. A word sent to a site must be obtained by the same allowed operations as any other signal.

* One call reads a vector $u$ of $r$ ports. It returns one bit $`L_h(u)`$ which must be increasing in **all** $r$ independent arguments for each target, even on unattained vectors. It can be any extension with this property computable as follows.
* Inside the call, supply $u$, constants and the one extra bit $`\neg[|u|\ge r/2]`$. Use arbitrary increasing maps and sites, allowing later queries to depend on earlier replies and the extra bit. No other calls inside. All data entering from outside must go through the ports. Earlier outputs can thus feed later calls.
* The stronger version permits the extra bit to be $`\neg[\sum_j a_j u_j\ge b]`$ with any fixed real coefficients and threshold for the call. Only that extra bit is freely supplied, besides the ordinary inputs. In particular the comparison can ignore some ports.

Charge one per site, inside and out, and $`1+r`$ per call. Wires, fan-out, arbitrary positive processing and the threshold itself are free **for this lower bound**. The ordinary circuit problem charges the binary implementation of every threshold. The cost here is more permissive.

## Claim

For every sufficiently large $d$, cost at most $Q$ cannot give the exact answer on all targets and words. In fact, independently sample $X$ and the complement of $Y$ by uniform $\ell$-subsets in each block, conditioning on $`X\subseteq Y`$. Run on input $X$ with the first target and on input $Y$ with the second. Uniformly over these constructions, the probability of returning one in the first run and zero in the second tends to zero.

The same impossibility holds for a distribution of constructions chosen independently of target and input with cost at most $Q$ per draw, valid total calls on each draw, and pointwise success $`1/2+\epsilon`$ for any fixed $`\epsilon\gt0`$. In either version this rules out a common reduction by polynomially many sites, ports and calls. Target-dependent choice of wiring remains outside the claim.
