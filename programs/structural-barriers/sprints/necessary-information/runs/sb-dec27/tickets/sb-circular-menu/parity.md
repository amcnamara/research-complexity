# What one parity constraint leaves uncertain

We use the [circular model](prediction.md). Consider a uniform word $X$, independent of tapes and measurement noise. The argument separates the limitation on the reader from additional information given to hypothetical estimators.

## One vector of errors

Let $W$ collect the public coins and any other algorithmic coins, including coupled tapes for all possible reader questions. Write $C$ for the one report and $Y$ for the vector of answers it gives with those tapes. Set $`E=X\oplus Y`$. With entropy in nats and report budget $Q$ bits,

```math
H(E)\ge H(E\mid W,C)=H(X\mid W,C)\ge(m-Q)\ln2,\qquad
\mathbb E|E|\le m/3.
```

The cross entropy with independent Bernoulli errors of parameter $`1/3`$ is at most $`mH_2(1/3)\ln2`$. Hence the divergence to this product law is at most $`m\eta\ln2`$. The top row errors on a uniformly sampled ladder have divergence at most $`2B\eta\ln2=O(1)`$ to their analogous product by entropy subadditivity and convexity in mixing ladders.

For any $s$ with $`s/\ln B\to\infty`$, the probability that **some** ordinary interval of length at least $s$ has at least half its top answers wrong on the sampled ladder is

```math
O(1/s). \qquad (8)
```

Under the reference law Hoeffding and a union bound give $`B^2e^{-s/18}`$. Projection to an event of reference probability $q$ and actual probability $p$ costs divergence at least $`p\ln(1/q)-\ln2`$. This proves (8), including when we choose the interval after seeing observations.

## Removing the row constraint temporarily

Reveal all true rungs and all upper left bits. On each ladder the $B$ top horizontal parities are uniform subject to even XOR. They and the revelations specify the whole word bijectively. Every bottom horizontal read is a noisy copy of the corresponding top crossing after adjustment by its two rungs. The bottom row condition is then automatic. Conditional on these revelations, the tapes and all first replies, call the history $Z$. Its second list is fixed.

For a single ladder the posterior at $Z$ can be obtained by updating **independent** fair crossing signs with their own adjusted first replies, then conditioning the product on even XOR. Indeed, at the fixed record, likelihoods factor over crossings and the true parity condition deletes exactly the odd words. The other ladders remain independent at this history. Write $`P_*`$ for the auxiliary product law before the final conditioning, including the fixed second batches with fresh noise. The lesser posterior probability for a sign with absolute first score $V$ is $`1/(1+3^V)`$. Given $Z$, independence here refers to the auxiliary experiment.

Fix three nonempty disjoint sets of crossings $A,D,C_0$ partitioning the ladder, chosen at $Z$. All crossings in $A$ lie strictly before a voting interval of top sites and all in $D$ are at or after its last site. Number crossing $i$ after site $i$ with the seam at $B$. Reveal all signs in $`C_0`$ **after selection**. The target is the XOR of the signs in $A$. Every correct top answer in the interval gives it by adjusting by the left bit and known crossings of $`C_0`$. A majority therefore has the failure bound (8) on the joint event of use and failure, averaged over the histories.

## A lower bound at the selection time

Under $`P_*`$ let $r$ be the smaller first probability of the two parities of $`C_0`$. Let $`U,V`$ be the smaller posterior probabilities for the parities of $A,D$ after their second replies, still under $`P_*`$. The true conditional Bayes risk of the target at $Z$ with the additional revelations, averaged over all remaining data, satisfies

```math
\mathcal R(Z)\ \ge\ r\,\mathbb E_* \min(U,V). \qquad (9)
```

To see this, fix the second replies in $A,D$ under the product experiment and write $`p,q`$ for the resulting probabilities of odd parity there. The lesser **joint masses** of the two alternatives for the target for even and odd combined parity, respectively, are

```math
b_0=\min((1-p)(1-q),pq),\qquad b_1=\min((1-p)q,p(1-q)).
```

They sum to $`\min(p,1-p,q,1-q)`$. For example, complement either bit to put both probabilities below half and interchange them to put $`p\le q`$. The sum then equals $`pq+p(1-q)=p`$.

Average over revealed $`C_0`$ truths. The even and odd weights for the two joint masses are their respective probabilities for $`C_0`$ at the **first** record. Its later measurements integrate out because the truths themselves are supplied. The weights are each at least $r$. To pass to the true conditional experiment, divide this integrated mass by $`P_*(\text{even total})\le1`$, positive at every possible first record. This gives (9). Other ladders and known-truth observations carry no additional information at fixed $Z$. This use of a first-record weight depends on fixing **all** second reads before their replies.

For independent signs with respective lesser probabilities $`u_i`$, the lesser probability of their XOR is

```math
\frac{1-\prod_i(1-2u_i)}2
\ge \frac{1-e^{-2}}2\min\left(1,\sum_i u_i\right). \qquad (10)
```

Use absolute biases and $`1-t\le e^{-t}`$. The left side is also at least any individual $`u_i`$. Thus a single moderately uncertain sign in $`C_0`$ suffices for $r$, even if the list will essentially settle that sign. Both groups on the two sides must still have substantial uncertainty **after** the second list. The [counting argument](converse.md) finds all three on one record.
