# What was lost before the question arrived?

This is a diagnostic for MIX. The modeling inspiration is the separate conditional variance term in the Yang project's local quotient-refresh analysis (equation 1). The identities below use elementary conditioning and the triangle inequality. They assume no lattice estimate and make no priority claim.

## Hold the experiment fixed

Fix a prior on inputs and partitions, with the partition independent of protocol randomness given the input. Let $Y$ be the true vector of cell masses. Let $X$ contain the full acquisition record, including designs and shared coins. Let $R$ contain the report and all side information available at decoding, including those shared coins. Compare $A=(X,\Pi)$ with $B=(R,\Pi)$. Require that $B$ can be simulated given $A$ without further access to $Y$. This allows fresh independent encoder coins.

For squared error, write $m_Z=\mathbb E[Y\mid Z]$. The minimum mean squared error from $B$ equals

```math
\mathbb E\|Y-m_A\|_2^2+\mathbb E\|m_A-m_B\|_2^2.
```

Expand the square. The cross term vanishes by conditioning on both observations since the simulation assumption gives $\mathbb E[Y\mid A,B]=m_A$. The first term prices residual uncertainty after measurement. The second prices information lost in encoding. They depend on the prior and the protocol.

## Test the actual simultaneous guarantee

For any observation $Z$, draw two conditionally independent inputs from the posterior given $Z$ and form their true answer lists $U,U'$ over **all** cell unions. Both observations above include the partition. Put

```math
D_Z(t)=\Pr(\|U-U'\|_\infty>t).
```

If $e_Z(\varepsilon)$ is the infimal failure probability for unrestricted joint decoding under this prior, then

```math
\tfrac12 D_Z(2\varepsilon)\le e_Z(\varepsilon)\le D_Z(\varepsilon).
```

For the lower bound use the same decoded list and decoder coins for both inputs. If they disagree by more than twice tolerance on even one union, at least one answer fails. For the upper bound output an independent posterior list. For probability vectors the largest union disagreement is half the sum of the absolute mass differences, obtained on the positive coordinates. No enumeration of unions is needed for this comparison.

Thus $D_B(2\varepsilon)/2-D_A(\varepsilon)$ lower bounds the added Bayes failure from encoding. For example, take equal prior weights on two admissible mass vectors supported uniformly on disjoint balanced cells, each containing at least $\sqrt n$ sites. With exact masses and a constant report, the two diagnostics at tolerance below one half are zero and one half respectively. Actual failure rises from zero to one half. Passing the data intact gives zero added failure. These are noiseless controls only.

A lower bound for every protocol on one legal prior obstructs worst-case performance. Successful posterior sampling for one prior provides neither uniform success nor an efficient algorithm. Do not assume the disagreement probabilities themselves are monotone.

## Compare resources without double counting

1. **Acquisition.** Optimize the risk from the complete transcript at fixed duration, with the partition known before measurement versus only after. With unbounded storage, middle and late disclosure can both retain the transcript under a hard duration cap. In the expected-duration model check transcript coding and any truncation error separately.
2. **Storage.** Freeze the blind measurement policy. Compare encoders that know the partition with encoders that do not, at equal report lengths and access to coins. A gap for one frozen policy does not exclude other policies.
3. **Computation.** At identical observations, compare unrestricted decoding with an explicit time or space budget. State whether outputs are a succinct mass vector or an enumerated list. The issued theorem charges no computation. A slow posterior sampler alone proves no computational lower bound.
4. **Timing.** Compare optimized success at matched duration, bits and computation for the three disclosure times. For nested policy classes the successive differences of optimal failure telescope. Adding these again to the fixed-policy losses double counts effects. Test for interactions by varying one budget at a time.

Report separately any allocation achieving the bounds simultaneously. Preserve the [original observation model](../../../../metrics/information-dec20b/j20-coins-pool-duration-cap.md) for theorem claims.
