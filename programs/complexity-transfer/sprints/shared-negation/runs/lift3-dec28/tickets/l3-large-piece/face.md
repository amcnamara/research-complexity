# Entire hard permission faces inside the remaining promise

Keep the hypotheses and notation of [the large block](large.md) at `2a57189b3bc9e38cb0d47acfc32dd726abadf04b`, including its **one** fixed all-owner installation $`\pi`$. This refinement gives a literal subcube inside $`Q\cap Z`$ on $`\Theta(P)`$ free physical ports. Every free permission can vary independently and every setting has a required answer. No opposite sign of a variable is supplied. In particular this deals with partial settings that destroy every locally enabled active tuple at some socket.

The geometric and wire statements below work with **any** active alphabet of order $`2\le q_0\lt q`$. For the exponential hardness *on such full subcubes* I give an additional parameter deduction from the external lifting proof. The [surjective-column argument](crossed.md) for the original promise needs no change to this parameter.

## A spare label

Use McGuire's release at `1c9f5388130f439e65dc1f7cbf900ff4863ad0df` for every link in this section. Put

```math
 m_0=30720,\qquad q_0=2m_0 2^{m_0}\lt 2^{32784}=q .
```

The published [all-degree specialization](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/AllDegrees.lean#L12-L28) fixes 32768. The following is my hand deduction of the same degree $`256\lceil\log_2(2s)\rceil`$ for a full Index DAG on $`q_0`$ letters. It uses the release's general sampler implication and the numerical dependence in its construction. It does not assume that a lower bound automatically survives removal of letters.

* The [sampler interface](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/PCDistribution.lean#L8-L23) and [conditional simulation](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/PCConditional.lean#L80-L97) allow any positive $m$ with its sampler, using alphabet $`2m2^m`$. The [contraction](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/PCFinal.lean#L13-L35) works on arbitrary finite coordinate sets. Only the sampler specialization needs changing.
* In one row retain the same first reveal rate $`1/4096`$ and thinning probability $`1/3`$. Let $`z=(1-1/12288)^{m_0}`$. For $`x=1/12288`$, Bernoulli gives $`(1+x)^{7680}\ge 1+7680x=13/8`$. Multiplying by $`(1-x)^{7680}`$ gives at most one. Hence $`z\le (8/13)^4\lt1/6`$. Set $`a=1/(2(1-z))`$, so $`0\lt a\le3/5`$. On a nonempty thinned set activate with probability $a$ and read a uniform surviving cell if activated. With no read, pad the address uniformly. The empty-set probability is $z$, so ownership has probability $`a(1-z)=1/2`$ exactly. The activated address is uniform by exchangeability.
* In [PCThinning](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/PCThinning.lean#L193-L270), replace the specified row size in the activation, miss bound and `fair_owner`. The [conditional thinning bound](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/PCThinning.lean#L139-L187) uses the same bounds on $a$. Its insertion and support estimates thus remain valid. In [PCSampler](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/PCSampler.lean#L83-L101) the four size hypotheses are at lines 83, 211, 270 and 416. The first proves the uniform padded marginal by `fair_owner`. The others pass this hypothesis through the product normalization, side and sampler. In particular [the charge calculation](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/PCSampler.lean#L340-L437) still charges at most eight per extra cell. No other size estimate changes. Applying the general implication and the release's cube-to-polynomial conversion proves the deduction.

[Active.lean](Active.lean) at `ab95cd3fa8a72ca13796479195e4004e59a4dd6d` checks the new miss inequality. The modified external sampler and its assembly have not been built here. The alphabet in the *physical* graph remains $q$.

## Reserve a path within each original piece

In one packed set of $T$ owners the socket graph before any further pinning has $`N=LT`$ vertices, degree at most three and expansion at least $`g=3\lambda/L`$ by the cycle calculation. Write $`d=2\lceil H\ell\rceil+6`$. Take $`T\ge C_1\ell`$ with a sufficiently large constant $`C_1`$ so that $`3d\le gN/12`$ eventually.

Take a simple path of $d$ vertices. To see existence, run depth-first search until $`\lfloor N/3\rfloor`$ vertices are finished. They have no edge to any unseen vertex. At least $`g\lfloor N/3\rfloor/3`$ stack vertices are needed for the boundary, and the stack is a path. This uses [Lift2's path argument](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-remote/layout.md#choose-the-path-first) at `c060812c806717c8acbca153a2de1d39121b3dfc` inside the logical graph.

After removing those $d$ vertices, one component $W$ has more than $`2N/3`$ vertices. Otherwise take a component in the middle third or accumulate smaller components to the first size at least $`N/3`$. Its old boundary would be at most $`3d\lt gN/3`$. Every middle-third cut in $W$ has internal boundary at least

```math
 g|W|/3-3d\gt gN/9.
```

Indeed either shore has at least $`|W|/3`$ vertices and edges leaving $W$ touch the removed path. Join the path to $W$ by a shortest connection and retain the longer arm of the old path up to that joining point. This yields a simple route ending at $`p\in W`$, with at least $`\lceil d/2\rceil`$ vertices outside $W$. It has more than $`H\ell`$ interior sockets. Ignore chords. Use only this route and the internal edges of $W$ as live edges in the piece. Every other coordinate, including any link between packed sets, is fixed to label zero on both ends. This is a choice of permitted tuples within the original installation. No graph edges or cell trees are modified.

## The face

Regard $`1,\ldots,q_0`$ as active labels, with zero a distinct inactive label. Require the far endpoint of the route to have outgoing label one. At its interiors allow just equal pairs of labels in $`\{0,1\}`$. All other incidences there have label zero. At unused sockets allow just the all-zero tuple. For each $`u\in W`$ give the following permissions.

* Always permit the all-zero tuple, called inactive.
* For every tuple $z$ of active labels on the internal edges at $u$, introduce a separate free bit $`X_{u,z}`$. It permits this tuple padded by zeros, with one exception. At $p$ the route coordinate of every such active tuple is one.
* All remaining permissions are zero.

There is no collision between an active tuple and the inactive tuple since the connected $W$ has at least two vertices. Each free bit occupies just one physical port. Any number of disjoint pieces may be used, one route per piece. Keep the original marked socket, wherever it lies.

### Exact decision on every assignment

Define the inner task on $W$ by the original total permission equations over the active alphabet, requiring odd total at $p$. The actual direct decision on the face is exactly the conjunction of the inner tasks.

Every feasible assignment of the large block has odd coefficient total at every socket by the one original unit equation. Therefore the endpoint forces incoming label-one marginal one along the route by equality. At $p$ this is precisely the sum of coefficients of the active tuples. On each internal edge, equality of every active marginal is untouched by the inactive tuples. Summing over active labels gives equal active totals at adjacent vertices and hence active total one everywhere in $W$. In particular no solution using a mixture of modes can conceal a negative. The [active marginal and propagation proofs](Active.lean) check that step with variable tuple types. Conversely any inner solutions extend simultaneously by giving the inactive tuples in $W$ coefficient zero, transmitting one along each route and using the unique zero tuple elsewhere with coefficient one. Every omitted link has the matching unit marginal at label zero. This satisfies the original marked equation even outside all active pieces.

### Why the whole face lies in the residual set

For any region $B$ pick, on each route, an interior socket whose tuple vertices are unobserved by $B$. Permit one extra tuple there with incoming one and outgoing zero. There is now a coherent logical row with ones up to each change and label zero everywhere beyond it, **including all of each** $W$. This uses no free permissions. It gives a successful physical word agreeing on all of $B$, proving $`F_+=1`$. These changes certify the tests and are never inputs to the actual circuit. The [single large anchor argument](large.md#direct-words-and-the-two-local-tests) gives $`F_-=0`$ without any further conditions. Thus even the bottom of this face lies in $Z$, and so does every free completion.

## Size and rank

One macroscopic piece gives $`\sum_{u\in W}q_0^{\deg_W(u)}=\Theta(P)`$ independently variable ports. With $s$ monotone gates on the face the smaller-alphabet deduction and the rational middle-cut bound imply

```math
 \log_2(2s+1)\gt gN/(9\cdot768)-2.
```

This is exponential hardness **on an entire subcube** of (1) of [the large-block proof](large.md). With many pieces the same proof of (2) works, replacing its minimum size threshold by $`C_1\ell`$. When the threshold fails the linear-input argument still applies on the large problem. At the eighth power take $`T=\lceil C_2\ell\rceil`$ with $`C_2\ge C_1`$ and $`gLC_2/(9\cdot768)\gt9`$. This gives $`\Omega(P/\ell)`$ independent total tasks, each monotonically hard beyond the cap, **all completions inside** $Z$. No numerical assumption comparing $q$ with $`1/g`$ is used.

On each specified face $`|\pi|=D_{\rm face}+\sum_{u,z} X_{u,z}`$ for a fixed offset counting the fixed ones. So any proposed continuous range of physical weights cuts the ordinary free Hamming weights by translation, without an added selector. This conclusion does not require a block decoder. A monotone implementation on a weight interval of the full residual problem must already solve each such translated interval on these total tasks, at no greater gate count. The exponential lower bound above is for the entire free cube. It leaves the complexity on short growing intervals open.
