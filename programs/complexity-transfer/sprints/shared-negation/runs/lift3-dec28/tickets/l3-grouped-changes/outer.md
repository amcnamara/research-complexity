# Rejoin the groups without trusting a damaged center

At the start of a large block there are $p$ centers, each with $p$ fine versions (lanes). Use the [parameters of the local construction](section.md#setting), the [budgets (3)](paths.md#a-deterministic-graph-lemma) and the [conditional edge (5)](bridge.md). The goal is to recover a specified constant number of groups of $`S=s^2`$ consecutive coordinates of $Z$ at every reliable receiver, on every required pair of its tables, with the two flag guarantees.

For each such group view it as an $s$ by $s$ message. Encode by the [linear code](paths.md#transport-inside-a-group) on both axes into a $p$ by $p$ array. Use the order such that encoding on the axis varying over centers is followed by encoding at each resulting center over its fine lanes. The designated observation at a source $`(x,i)`$ is coordinate $`(x,i)`$ of this array as a function of its pair. All following work includes asking for each center's **own** symbols as well as those of every other center.

## Outer exceptions

At a structurally good center $x$ assume the endpoint conditions for (5), with at most $b$ structurally defective lanes. Assume also the local exchanges in the scan have at most $b$ bad changes between good lanes in union on the local graph. By (4) with no other input defects, one fixed set $`I_x`$ of at most $a$ fine lanes, including structural defects, can be excepted through all local exchanges. At a large boundary the hypothesis on a trusted center is correctness of the scan outside $`I_x`$. This includes its base-band fine positions, and its designated global observations. We prove the renewal remains valid **on that same set of reliable lanes**, not a shrinking one.

Use a new instance of the list and butterfly graph (3) on the $p$ centers. The edge operation is (5) in place of (2), with fresh interior randomness per directed occurrence. Assume at most $b$ structurally bad centers and at most $b$ failed outer edges between structurally good endpoints. Apply (4) to centers with no extra damaged inputs. Obtain a fixed set $`X_*`$ of at most $a$ untrusted centers and a fixed set of unavailable switches. For every destination outside $`X_*`$ at most $`s/2`$ sources are in $`X_*`$ or have a marked route to that destination. A switch may be available even when its own scan is untrusted. At an available switch strictly fewer than $`K/8`$ list sources lie in $`X_*`$ and there is no failed incoming list edge between structurally good endpoints.

All these exception sets are fixed by simultaneous mathematical events over all prefixes before applying the induction. The additional lost lanes of (5) can be chosen for each use. Its guarantee is uniform over the allowed sets of damaged input tables. The circuit needs no failure indicators.

## Restore the fields that control the switches

On each outer list edge deliver just the common data, including the fine positions on the long band. A good edge from a trusted center to an available switch has at most $`a+b`$ input exclusions including the destination defects and loses at most $a$ more lanes. Its common data are therefore valid outside at most $`3a`$ lanes. It requires no original destination table. For each lane at a switch take a strict majority across incoming edges per flag, including indices. Require both index flags present and suppress missing common rows. As always, a missing input at an incorrect slot supplies silence.

In the good list incidences together there are at most $`3aK`$ bad lane occurrences. At most $`12a`$ lane indices can be lost on at least $`K/4`$ of those incidences. At every other index the faulty list sources and the faulty lane deliveries together occupy strictly less than half the vote. Each common field is valid and is exact at true indices of good maps. This uses uniqueness of the numerical indices of an active good slot across all contributing centers. Rank and count are compared by their one-hot flags. The argument permits different sources for different required flags. Include the structural defects of the switch among the at most $`12a`$ exceptions by charging them as excluded on every good incoming incidence.

Every following butterfly step starting at this switch uses **these rebuilt common fields**. The interpretation of an attached observation at a good label is independent of which good edge supplied the common data. Rebuilding never uses the separate observations it will control. Thus a center in $`X_*`$ can still carry other centers' answers. The protected vote over fine indices inside (5) is valid since the rebuilt data have at most $`12a`$ damaged lanes and are exact at the true slot on the rest.

## Move the distinct observations

At level zero attach the original designated observations for each source center at its own matching indices and labels. At each later level attach incoming observations from the designated previous edges. Require equal active count and rank, and gate by completeness of the rebuilt common fields. On each outgoing edge send the attached separate observations by the grouped change, retaining lane indices. Each lane has at most a constant times $`p=O(s)`$ traveling fields, one for each contributing source center per requested group. Arrival at a node supplies the designated fields but never determines the common switch data.

Consider an unmarked route from a trusted center $x$ to a trusted center $y$. A leg starts with at most $`12a+b`$ unreliable common lanes including both endpoints' defects. That is below $`s/8`$. It fails to preserve a previously reliable field in at most $`14a`$ lanes including those input losses. Along the entire route, at most
```math
                         (1+14H)a\lt s/4                               \qquad (7)
```
lanes may be lost from that source, counting $`I_x`$ at the start. This bound does **not** apply one union bound over all the source centers at once. Each delivered bit has its own path. Unknown errors from other paths cannot invalidate a common row or another traveling field. This is exactly the separate-observation provision of the short change.

At $y$ attach arrivals to the original common rows of its own scan, at matching indices and labels. Use one final local exchange over the fine versions of $y$ to gather the $p$ by $p$ array for each requested group. Every fine destination outside $`I_y`$ loses at most $`s/2`$ incoming fine sources by (4), including $`I_y`$ itself. These local paths concern only a single center's equations and use the original reliable local frames. A separate observation absent or corrupt from an earlier leg cannot affect an unrelated one.

For the receiving row at **any** of those protected fine destinations and any good receiving map, first decode along the fine axis for each source center. An unmarked source outside $`X_*`$ has fewer than $s$ unreliable fine symbols by (7) plus the local loss. Its line is recovered with the required guarantees. Then decode the center axis, on which at most $`s/2`$ source centers were lost. This is stronger than using a bound on the total number of errors in the array. For example, an entire lost center can cost $p$ symbols. The stated order of decoding handles those losses. All the observations used by the two decoders on a protected row refer to the same underlying pair. A different row may use different successful votes. The argument establishes the upper bound at incorrect slots and equality at true indices. It preserves the scan at every required fine destination on every repetition.

## Tail and price

Suppose a fixed mask has good common sequence, with each center independently structurally faulty with probability at most $`2^{-\Omega(s/u^2)}`$. Conditional on the center choices, each good-endpoint outer edge fails with probability at most (6), independently across occurrences. This conditions only on the underlying random data of the centers, with their mathematical failures. It does not condition on correct replies. The number of centers and edge occurrences is at most $`n^2`$ eventually. The probability either count exceeds $b$ is therefore at most
```math
                   2(n^2\,2^{-\Omega(s/u^2)})^b
                     \le 2^{-\Omega(S/u^4)} .                          \qquad (8)
```
The last step uses $`b=\Theta(s/u^2)`$. This is the tail needed for fixing at the larger scale.

For each of $`p(K+2H)`$ occurrences pay (5). Voting on the $`O(s)`$ common fields and routing the $`O(s)`$ incoming separate fields per lane fits this price, including equality of the indices. There is no path search. The final local exchange costs $`\Pi O(ns^4)`$ per center and decoding the arrays at every receiver costs $`O(p^2\log_2(2s))`$ per name and label per lane. Hence at one block boundary in one trial the total is at most
```math
                     \Pi O(p n S^2)=\Pi O(n s^5).                      \qquad (9)
```
Per fine version this is $`\Pi O(n S s)`$. The scan must still supply the endpoint data to this calculation and use the returned literals within that price.
