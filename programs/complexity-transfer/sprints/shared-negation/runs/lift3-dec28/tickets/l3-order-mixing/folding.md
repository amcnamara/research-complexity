# Surviving gates on a single donor cube

The [physical count](physical.md) holds on its installation for **every** coherent donor choice. Here is a second version, giving more information on **one** choice with many good orders. Fix this installation in advance as well. In particular the experiment below does not change the map after seeing the implementation.

For each bin $J=[l,r]$ take the positive comparison $`[p\ge l]`$ of [the order argument](orders.md#a-direct-tradeoff-with-the-actual-hard-intervals). It uses one simultaneous clamp of the earlier NOT outputs and at most $k$ additional binary gates for the fold. On the entire cube from the chosen donors to top, propagate constants, contract the resulting identities and delete wires that no longer feed the comparison. For each surviving binary gate count its original physical identity just once. Ignore the additional gates of the fold in this count.

For $`k\le\lceil\ell\rceil`$ the following occur **together**, under the same three premises.

* At least a $`1-2mP^{-4}`$ fraction of the orders are good.
* In a **single** bin comparison $`\Omega_a(P)`$ original binary gates with paths from at least two tasks remain. Both inputs of each counted gate are nonconstant on the donor cube. Every one of these inputs changes on **every** restoration order under this clamp.

This second statement concerns the positive computation with that setting of the NOT outputs. The setting need not occur as an actual prefix on a particular restoration order. No charge is asserted for a smallest equivalent circuit on this cube or for gates left after general Boolean simplifications.

## A secondary direct system

Use the [same programs, private systems and third terminals](placement.md#fit-the-installation-before-choosing-a-circuit) with the following changes.

1. Leave out the special cycle rule and all branches for $`z_j`$. Keep the two lists at $s$ sockets of each private task. At each selected socket choose the four distinct tuples to have a common entry $1$ on one incident edge. In particular none is the zero-address tuple. The meeting tree now transmits an optional bit $`u_j`$ which can be one exactly when the two lists have a common enabled position.
2. In **each program**, install one more direct system of order $`C_3\ell`$ (rounded up), using the same logical graph and indexing of tuples across programs. Its coefficients obey the edge equations. Let $w$ be its common socket total, which is now a variable. On a failing column $w=0$ is forced, while a coherent row or a top permits $w=1$. The all-zero coefficient vector is always possible. This uses $`O_a(\ell)`$ more live terminals per program, one per secondary coefficient, and $`O_a(\ell)`$ more incidences before copying $w$. For each of these terminals the anchor in its own otherwise unused data region can transmit a one exactly when its tuple permission is enabled. Use just zero and the optional unit on the routed edge, pinning all other incidences there. Reserve this space by decreasing the fixed program load constant. The number of live terminals per retained program is of order $`\ell^3`$.
3. Fix the indicator $`c_j`$ of one coherent row of the auxiliary direct system, for example the zero-address row. Use the following **actual** auxiliary coefficients, with the original edge sums and demand total, over the binary field.
```math
                              a_j=u_j+c_j w .
                              \qquad (15)
```
The extra free variables, equations and copying have total incidence linear in the old number of positions. The program can impose them. When $w=1$ take all $`u_j=0`$. When $w=0$ the [robust comparison](placement.md#a-robust-hard-comparison) applies unchanged provided the private constraints are met.

Assign the secondary permissions of each program to one designated private task in that program. That task uses the product of its primary coherent rows and secondary coherent rows as donors, the joint top, and its primary failing columns with **any** secondary setting as failures. All other tasks just use their primary data. These are disjoint logical permissions, with the same allowance for a copy of a selected primary wire at the meeting tree. All combinations of donors and tops work by (15), independently of their list entries. Every primary failure obstructs the corresponding private demand. Fixing a secondary donor in any test still leaves the primary price. The [full signs and residual argument](placement.md#full-signs-and-residual) goes through on every logical setting. In particular all new constraints also admit zero at zero demand.

## Pick the primary donors

Use $`c_1\le1`$ in the choice $`s=\lfloor c_1\ell\rfloor`$. We can choose a law as in [the donor argument](orders.md#one-cube-before-the-orders) with the additional property that each primary donor has all the listed permissions absent. Indeed independently swap $0$ and $1$ on any subset of the at most $s$ designated edges per task. For each coherent assignment a choice of swaps puts the designated edge entries outside $1$, including when the same edge was designated twice. Every relabeling permutes failing columns, by permuting their address tables. A separator for these restricted donors against all failures of size at most $`P^{a+6}`$ would therefore give one for **all** donors by taking an OR over at most $`2^s\le P`$ relabelings. This contradicts the primary price greater than $`P^{a+8}`$. The removal argument now gives the law on the restricted donors.

Draw primary donors independently from these laws. Conditional on **any** fixed coherent secondary choices, a uniform order has a bad step with probability at most $`mP^{-4}`$ by the same top substitution as before. At a designated task the step restores both parts to top. The failure test fixes the secondary donor and still rejects all primary columns.

## Vary just the secondary mask

For now fix any such primary donors. Write $z$ for a common secondary mask, used identically in every program. This diagonal is only used to select donors and test the comparison. The physical product still permits independent settings. Consider the full box with these primary donors and $z$ as minimum, and **all** logical tops as maximum. This fixes the enabled permissions at one, leaving every other permission variable. Each copy of a logical wire is set consistently.

Form the positive comparisons above. For each $J$, propagate constants on this box and delete dead wires, retaining only the comparison output. In the remaining DAG color paths only from the two primary lists of each pair, by task. For counting paths a contracted identity transmits just its nonconstant input. Let $`b_J(z)`$ count the remaining original binary gates with at least two colors and a pure input in this coloring. All are in the cut cones of the original NOTs. The comparison receives information from at most $k$ original producer outputs, including those that feed it directly through contractions. No original gate is duplicated.

Suppose $z$ is a **failing** column. In the box fix the secondary masks to $z$, leave the primary donors enabled and vary only their two lists per pair. This keeps all private systems feasible. The extra systems have $w=0$, and every list position can vary freely. Thus the opposing prefixes and suffixes of [the meeting test](physical.md#simultaneous-opposing-orders) apply with $d=4s$. In each simplified comparison a pure supply from a list is a positive function of that list alone under these last fixings. Besides the inputs into the $`b_J(z)`$ gates, at most $k$ pure outputs need be supplied to the fold. Equality of these supplies preserves the comparison by induction. This is enough to keep all deletions in the same bin, since the upper bound on the label follows from monotonicity. With $`h=\lceil\eta_0 M\rceil`$, the same covering proof as in (11)–(13) gives
```math
         1\le \sum_J\left(\frac{e(2b_J(z)+k)}{2dh}\right)^h .
         \qquad (16)
```
Only the gates surviving **in that bin** are charged. For $`k\le\lceil\ell\rceil`$ some $`b_J(z)`$ is therefore at least $`H=\lfloor dh/4\rfloor`$ for large $P$, since $`(D+1)^{1/h}=1+o(1)`$ and $k=o(dh)$.

## Make absence positively testable

The qualifier “with a pure input” may disappear or appear as wires are deleted. Drop it now. Write $`b'_J(z)`$ for **all** remaining mixed original binary gates in the same coloring, so $`b'_J(z)\ge b_J(z)`$. Consider the test
```math
          \text{for every }J,\qquad b'_J(z)\lt H.
          \qquad (17)
```
It rejects **every** failing column by (16). It is computed by a positive circuit of size at most $`P^{2a+6}`$ for large $P$.

* A wire is constant high if it is high at the minimum. This bit is a positive computation in $z$. It is constant low if it is low at the fixed maximum, a hardwired flag. The OR gives its constant flag. This is exact by positivity and remains exact with equality among copies.
* Pass paths through nonconstant wires only. For each color, absence at a gate is the OR of its constant flag and the conjunction of both child absences. At leaves use the assigned color, ignoring constant leaves. Similarly compute absence of a path to the output in reverse order, starting at the output with its constant flag and using the conjunction of absences at all consumers. Counting incidences allows arbitrary fan-out. These recurrences are exact because a constant input to a nonconstant binary gate is neutral.
* An original gate fails to be counted if it lacks a path to the output, has a constant input, or sees at most one color. The last condition is an OR over the possible single colors of absence of all the other colors. This includes the uncolored case. These are positive tests. The condition $`b'_J(z)\lt H`$ is an ordinary threshold on the number of missing gates in a fixed universe. A unary prefix table suffices.
* There are at most $2P$ comparisons. Each has $`O(P^a+P)`$ wires and input incidences, $`m\le P`$ colors, and costs $`O((P^a+P)m^2+(P^a+P)^2)`$ for these tests. Take their AND. All circuitry for this argument is auxiliary to a positive lower bound on the secondary task. It is never added to the decision under analysis.

Choose $`C_3`$ large enough for the [direct price](placement.md#a-direct-system-and-its-price) to exceed $`P^{2a+14}`$ on the secondary system. The same removal argument supplies **one law** on its coherent rows under which every test of this size $`P^{2a+6}`$ rejecting all columns accepts less than $`P^{-4}`$ mass. Draw a common secondary row from this law independently of all primary choices. For each fixed primary choice, (17) holds with probability less than $`P^{-4}`$. By the bound for bad orders and Markov's inequality, with probability at least one half the choices have bad fraction at most $`2mP^{-4}`$. Hence some choice has the required orders and fails (17).

For that choice there are at least $`H=\Omega_a(P)`$ counted gates in a single comparison. Identifying every still free permission with the restoration bit of its own task preserves **both endpoints** of the box. Every nonconstant wire of the positive comparison has different endpoint bits, so all counted gates and paths survive this identification and propagation of constants. Both input bits at each counted operation change somewhere along each order. They can change at the same step. The conclusion concerns the original gate identities and their paths, without assuming independent choices at repeated uses.
