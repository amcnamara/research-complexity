# What if the shared coins are omitted?

The [separate preview lower bound](information.md#consequences-for-cost) uses information about the data **conditional on** the shared coins, or equivalently charges the record containing them. Counting only the two messages, even jointly, can give the [optimal joint cost](information.md#joint-preparation). Here is a direct example on the same grid.

Write $`U=x^0`$ for the $`m`$ coefficients of orientation zero computed from $`X`$ in [the layout](layout.md). All operations on bits below are modulo two. Let $`r,s`$ be independent uniform $`m`$-vectors and $`t`$ an independent fair bit, all independent of inputs. Share $`r,s,t`$ between the two preview makers. Allow a private independent noise bit $`N`$ at the target maker. Emit

```math
\begin{aligned}
\text{source}\quad & a=U+r,\qquad l=U\cdot s+t,\\[0pt]
\text{target}\quad & b'=Y+s,\qquad d=r\cdot Y+r\cdot s+t+N .
\end{aligned}
```

Then $`a\cdot b'+l+d=U\cdot Y+N=C'`$. Given $`X,Y,N`$, the triple $`a,b',l`$ is uniform since the shared coins map bijectively to it. The fourth entry is determined by the triple and $`C'`$. Thus the two messages together are equivalent to $`C'`$ and independent uniform padding. Each single message is independent of the data. The pair has mutual information $`H(C')-H(N)`$ with the data. Including the shared coins lets one recover $`U,Y`$, and the record depends on the data only through these two independent uniform vectors, so the full cost is exactly $`2m`$.

For physical use, put $`a,b'`$ on parallel tracks of the first $`m`$ cells with $`l,d`$ in marked positions. The machine holds the input and sweeps those cells accumulating the parity in finite control. It then enters the adjacent [diagonal arrays](layout.md#one-joint-bit-changes-the-layout) with $`C'`$ in control. This adds $`O(m)`$ steps. There is no random access to either message. All size marks and the interleaving are data independent.

The shared-coin message phenomenon is classical. See Applebaum, Holenstein, Mishra and Shayevitz, [ECCC TR18-033, Lemma 3](https://eccc.weizmann.ac.il/report/2018/033/download/#page=12), for a private simultaneous message protocol for inner product with communication $`2m+2`$ using a different randomization. The example above spells out the distinct mutual information charges and includes the cost of using the transcript on the assigned tape. No novelty is claimed for the message construction.

## Two further controls

* **Rare disclosure.** Revealing the targets with probability $`\alpha`$ and otherwise erasing gives a conditional density equal to $`2^m`$ on the true target on the informative branch and one on the erased branch. The upper tail has probability $`\alpha`$ at every log threshold strictly between zero and $`m`$. The information is $`\alpha m`$. Bounding every posterior by $`2^{\alpha m}`$ would lose the entire informative branch. The averaged tail in [the proof](information.md#truncating-the-two-likelihood-ratios) charges it.
* **Mixed directions.** Take two pairs $`x_1 y_1,x_2 y_2`$ separated as $`(x_1,y_2)`$ against $`(y_1,x_2)`$. Condition independently on equality of the two source bits and equality of the two target bits. The product of the two posterior densities is four times a permutation matrix on the mixed sides. It cannot be absorbed into one weight on each side. The parity is constant on this support. This tests the factorization step, without contradicting a norm bound with a large truncation factor. Keeping a common direction and fixing the other bits restores the needed factorization.

Run `python3 -B controls.py`. [The checks](controls.py) exhaust 279,616 data, shared-coin and noise tuples for coefficient lengths one through four, check the mixed-direction failure and run 570 numerical tail and binary event comparisons. They include disclosure probabilities as small as $`2^{-500}`$ and exact success.
