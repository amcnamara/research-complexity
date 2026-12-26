# Removing inputs described by local floors

The [restriction](lift.md) is robust to deleting inputs on either of the two target layers before asking for a positive separator. This is stronger than observing that the minimum degree does not determine the locations of the vertices of degree three.

## The profiles and the order of choices

Use the [fixed floors of the earlier test](https://github.com/amcnamara/research-complexity/blob/6bd0adae4a0e566d5e123e3033f4e860345c0b7e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-links/profiles.md). A profile partitions the $M$ flags of the cubic host into groups of width at most $q$. For each group it prescribes an integer floor. In one profile count either present flags or missing flags, with this choice common to all groups. A word fits if every count reaches its floor and the sum of the excesses is at most $L$. Allow different partitions and floors in every profile, with separate lists by sign and layer.

Fix $q$ independent of the size. There exists $`\eta_q`$ positive such that, for all sufficiently large $m$, after the host is fixed one can prescribe **any** lists of at most $`\exp(\eta_q m)`$ profiles in total, with $`L\le\eta_q m`$. Remove every fitting word from the separator promise. **The same band conclusion (6) still holds at unchanged cost** on the original inputs, for every start and every $`D\le m`$. In particular the claim includes polynomially many lists with arbitrary fixed logarithmic allowance. The host has $`M\le189m`$.

Here the restriction, including the order of the optional positions, may be chosen after the lists are specified. The order will work simultaneously for **all** source inputs and all the required weights. The lists may themselves depend on a proposed circuit if it is correct outside their union. This says nothing about a separate advice string chosen for each tested input.

## A common order

There are $`15m`$ optional positions, $m$ source wires and otherwise constants independent of the optional choices. For a group let $o$ count its optional positions and $f$ its source positions. At least $`14m/q`$ groups have $`o\gt f`$, since $`\sum(o-f)=14m`$ and each positive term is at most $q$.

In each such group let $b$ count its fixed contributions in the chosen polarity, and let $u$ be the floor. One of two local events makes the group pay regardless of **all** the source wires.

* If $`u\gt b+f`$, set all optional contributions to zero. The floor fails even if all source positions contribute.
* If $`u\le b+f`$, set all optional contributions to one. The count is at least $`b+o\gt u`$ even if no source position contributes.

Thus an event in more than $L$ groups precludes a fit for **every** source word. Some event may already have destroyed a required floor. This argument handles groups mixing optional flags, data flags and both types of pin.

Fix an integer $`3m\le j\le9m`$. First choose the optional ones independently at rate $`j/(15m)`$. Each of the local events has probability at least $`5^{-q}`$, independently across groups, in either polarity. Write $Z$ for the number occurring and put $`\lambda=14m/(q5^q)`$. Then
```math
\mathbb E[2^{-Z}]\le\exp(-\lambda/2), \qquad \Pr[Z\le L]\le 2^L\exp(-\lambda/2).
```
The first inequality multiplies the factors $`1-p_i/2`$ with $`p_i`$ the event probabilities. Conditioning on exactly $j$ ones costs a factor at most $`15m+1`$, since $j$ is a mode of this binomial law by the ratio of consecutive probabilities. This gives a uniform $j$-subset, the distribution of the first $j$ positions of a random ordering.

Take $`\eta_q=1/(q5^q)`$. By a union bound the probability that **any** listed profile at **any** such prefix can fit even one source word is at most
```math
(6m+1)(15m+1)\exp(\eta_q m)\,2^{\eta_q m}\exp(-7\eta_q m)=o(1). \qquad (8)
```
Fix a successful order. Every index in (6) lies between $`3m`$ and $`9m`$. Consequently the two forcing words survive all the deletions, and the original test sees the same fixed projection for every input. No gate tests for being covered. The proof also holds when $q$ grows provided the right side of (8) tends to zero.

## Two distinctions about hardness

1. There is also a distributional version with the lists chosen after the laws. Use one uniformly random subset of the required size for the optional positions, independently of the source, with the same law on both signs. For any fixed profile, even conditional on the source word, the fit probability is bounded by $`(15m+1)2^L\exp(-\lambda/2)`$. At every absolute price the directed gap of the two lifted laws equals the original gap by fixing this randomness and, in the reverse direction, reading the retained wires. This version requires no shared random choice across different links.
2. If all optional choices are public and fixed first, profiles on the images restrict to profiles on the original inputs. Intersect groups with the old positions, subtract the constant contribution from the floor and truncate below at zero. Drop empty groups if their floors are met. The conditions on old positions can only weaken, and the total excess cannot increase. Conversely every old profile extends by assigning constants to singleton groups with their actual contributions as floors. Thus a low-cost cover of the projected support would already yield one on the source under a fixed substitution.

In particular (8) is a statement about the strength of **separation after deletion**, independent of any hardness conjecture. Optional edges can be irrelevant on the images. A circuit is free to ignore them and exploit the rest of the instance. The theorem transfers precisely that remaining cost back to arbitrary matching bands. This does not give a lower bound against arbitrary positive circuits at logarithmic width.
