# One legal prior witnesses both row costs

Apply the [sprint loss diagnostic](../../../../observation-loss.md) to the [precision comparison](precision.md). There is no need to change the distribution of supports and questions when comparing early and blind measurement.

Take the uniform distribution on pairs of a support and a labelled balanced partition $`\Pi`$ with exactly $`3k/5`$ single cells, $`k/5`$ double cells and all other cells empty. Let $Z$ contain the full stopped acquisition record and coins, and put $`A=(Z,\Pi)`$. Draw two independent posterior samples given $A$. Let $`D_A(t)`$ be the probability their true answer lists differ by more than $t$ on some union.

With $`u=\max(1,\varepsilon k)`$ and $`0\le\varepsilon\le1/20`$, each of the following budgets forces simultaneous success at tolerance $`2\varepsilon`$ to tend to zero even for the best decoder under this prior.

* Early disclosure with $`\mathbb E N=o(k(1+\ln(k/u)))`$.
* Blind acquisition with $`\mathbb E N=o(k\ln k)`$.

In particular, taking the second posterior list as the decoder gives $`D_A(2\varepsilon)\to1`$. The expectations above need only hold under the prior. The uniform guarantees of the upper bounds in the precision comparison still apply. Their constants can be increased to give arbitrarily small fixed failure at half tolerance, including exact recovery when tolerance is zero. A union bound with the same answer list then gives small $`D_A(\varepsilon)`$ at the respective row orders.

## Two descriptions of the distribution

**Single and double cells.** Choose a uniform balanced partition. Use the original allocation of the [early lower bound](precision.md#early-lower-bound) and condition on distinct sites. All placements with the specified histogram types are equally likely. Each has the same number of labellings of its positives. This gives exactly the prior above.

**Address columns.** Make $`l=3k/5`$ disjoint blocks of $k$ sites. Put one positive in each at an independent uniform $b$-bit address on $`2^b=k/5`$ reserved sites. In the remaining space put $`k/5`$ disjoint fixed cells each with two designated positives. All other cells outside the blocks are fixed and empty. Each cell has $`k/2`$ sites. Choose a column $J$ uniformly and independently among the $b$ possibilities. In each block form two cells according to this bit of the reserved addresses and pad each half to size with unused sites by a deterministic rule. This uses $`2l+k/5=7k/5`$ cells before the empty remainder.

Independently permute all site names and all cell labels uniformly. Call these permutations $`\Omega`$. For each fixed column and each fixed address word this random relabelling has precisely the distribution above. Indeed the two permutation groups act transitively on the pairs with these counts. One can match cells of equal occupancy and then match marked and unmarked sites inside each. Conditioning on $`\Omega,J`$ instead leaves independent addresses and a known partition. The fixed double cells use only constant coordinates in the row information bound.

## A direct success bound

Give the decoder $`\Omega,J`$ in addition to the record. The requested column $W$ is a uniform string of length $l$ given these permutations and column index. Its Hamming distance from another string divided by $k$ equals the maximum union discrepancy of the two lists. Two strings consistent with any one successful answer list at tolerance $`2\varepsilon`$ thus differ on at most $`4\varepsilon k\le l/3`$ bits.

As in [cr-feedback, equation (6)](../cr-feedback/loss.md#a-subcritical-budget-forces-large-disagreement) at `c09ca034765a64d29b3920822905749562e9acfb`, replace just $W$ in the success event by independent uniform bits. Each nonempty acceptable set is contained in a ball of radius $`l/3`$ about a member. Its relative size is at most $`e^{-cl}`$, $`c=\ln2-H_2(1/3)\gt0`$ with binary entropy in nats. Projecting the information to the success event yields

```math
 \Pr(\text{success at }2\varepsilon)
 \le\frac{I(W;Z\mid\Omega,J)+\ln2}{cl}
 \le\frac{C_\theta\,\mathbb E N/a+\ln2}{cl},
 \qquad a=1\ \text{early},\quad a=b\ \text{blind}.
```

For early measurement use the [amortized information bound](../cr-feedback/proof.md#amortized-information-bound) conditional on $`\Omega,J`$. In the blind case, conditional on $`\Omega`$ the acquisition record has the same channel from the addresses for every $J$. Average over the independent columns, whose individual information sums to at most their joint information. This proves the blind assertion and the linear part of the early assertion. The extra permutations are only supplied for the converse.

### The additional precision cost

Use the first description of the prior and let $`r=\max(1,\lceil24\varepsilon k\rceil)`$ to handle twice tolerance. For $`r\le k/1600`$ the [hidden subset argument](precision.md#a-subset-the-reference-experiment-hides) applies at this tolerance. Cap the record at any positive integer $m$. Under its original unconditioned law, the event of many promoted singles has conditional probability at least $`2/5`$ given the original configuration and record. Validity has probability at least $`3/5`$. Thus the event used for the divergence bound has probability at least $`(6/25)`$ times the capped success probability on the legal prior. Apply the bound for each partition and average. Undoing the cap by Markov gives

```math
 \Pr(\text{success at }2\varepsilon)
 \le \frac{\mathbb E N}{m}
 +\frac{25}{6}\frac{12(K_\theta r m/k+\ln2)}{r\ln(k/r)} .
```

Here $`K_\theta`$ is the coefficient in [the comparison](comparison.md#statement). Take $`m=\lceil\sqrt{(1+\mathbb E N)k\ln(k/r)}\rceil`$. Both terms vanish under the stated early budget since $`u\le r\le25u`$ and $`r\ln(k/r)\ge\ln k`$. For $`r\gt k/1600`$ the early budget is sublinear, already covered by the address calculation.

## Measurement, representation and computation

Squared error alone gives a different picture. For the true mass vector $Y$, $`\|Y\|_2^2=7/(5k)`$. Its conditional mean given the partition alone is uniform by symmetry. With no observations the Bayes squared risk is just $`7/(5k)-1/(2k)=9/(10k)`$. It vanishes even while disagreement approaches one.

Suppose a decoder receives the partition, independent coins and a fixed-length report as its only data from the experiment. These row and report orders are attainable together, including at zero tolerance.

| Disclosure | Worst expected rows | Report bits |
|---|---|---|
| Before measurement | $`\Theta_\theta(k(1+\ln(k/u)))`$ | $`\Theta_\theta(k)`$ |
| After measurement, before encoding | $`\Theta_\theta(k\ln k)`$ | $`\Theta(k)`$ |
| After encoding | $`\Theta_\theta(k\ln k)`$ | $`\Theta(k\ln k)`$ |

The address argument gives the report lower bounds by replacing the record by the report and coins. A report of $L$ bits has conditional information at most $`L\ln2`$ including its independent tape. Divide this bound by $b$ only when the report itself is blind to the column. For early disclosure the rounded cell totals in the two-round construction sum to at most $`k/\theta+k`$. There are at most $`\binom{\lceil k/\theta\rceil+3k}{2k}`$ such vectors by stars and bars. For both blind measurement rows use the same support estimate. A known partition at encoding permits sending its histogram of sum $k$. Otherwise send the estimated support in $`\lceil\log_2\binom{k^2}{k}\rceil`$ bits. Temporary storage and computation are unrestricted.

As a direct calibrated control, observing the actual site masses gives zero acquisition disagreement. A constant report then gives the no-observation risk above and disagreement tending to one, by the address argument with zero information. Sending the support preserves zero disagreement. This control isolates compression, with a different observation from the thinned counts. No computational lower bound follows from either comparison.
