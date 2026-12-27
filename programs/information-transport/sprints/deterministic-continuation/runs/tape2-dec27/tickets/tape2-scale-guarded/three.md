# Three conjunctions suffice

Use [the guarded notation](spares.md) and the [first grouping proof](groups.md). The following sharpens its bound for **all** permitted cores and choices. Each table in $`\mathcal W_t(G)`$ depends on the selected inputs through at most three conjunctions on a partition. In particular for $`t\ge3`$

```math
\begin{aligned}
 M_3&\le |Y|\le 3^t M_3,\\[0pt]
 \max\{2^t,|\mathcal R_1|,|\mathcal R_0|\}
 &\le |Y|\le 3^t |\mathcal R_1|\,|\mathcal R_0|^7,\qquad
 3^t\le S^{(\log_2 3)/8} .
 \qquad (9)
\end{aligned}
```

The first line again comes from an exact union over labelled partitions. Split parts as needed, keep one representative free in each part with every other bit high, and conversely lift three inputs by conjunctions. The marker ensures a saving of one gate per restricted bit in the forward direction. The second line uses [the section identities](sections.md) for the eight patterns of the three representatives. No independence of those eight answers is assumed.

## Where the selected paths end

Fix a minimum circuit, trimmed to the output. Use the counts $`r+\nu+p\le2`$ and [the two observations about pure paths](groups.md#two-elementary-observations). In the cases with $`\nu\ge1`$ the earlier proof already gives at most two groups. Assume henceforth there are no pure NOTs. At the critical assignment $`\tau`$, set $z=1$, all selected inputs high and the core at the marker. Every selected bit is individually critical there. At the marker with **any** missing selected bit, changing $z$ must change the answer.

A selected path stops at the first pure fork or else at the entry control pin. All operations before that pin or through that fork are ANDs, by criticality and absence of a previous fork. Thus the selected inputs reaching any one stop can be factored together. A control receiving such a path is zero when the corresponding selected bit is low. We will occasionally merge several stops or continue a path further.

### No excess ordinary gate

For $p=0$ all $l$ controls are neutral throughout $z=0$, hence zero there by monotonicity. Each is reached from $z$ and $`l\le 1+r`$. One control gives one group. If there are two, their pair is $00$ at $z=0$ and $11$ at $`\tau`$, with the same marker answer. It is therefore either $01$ or $10$ at $z=1$ with a missing bit. The pair at all selected inputs low is below every such pair, so they must all agree. This again gives one group.

Three controls spend both extra uses branching from $z$. The pure paths from $z$ form a tree, since a reconvergence would cost at least one of the three available leaves. More explicitly, counting just reachable wires, each extra use adds one outgoing frontier edge and each gate with two reachable inputs removes one. Each leaf is a control pin. No fork outside this tree is possible. The first fork cannot include any selected input. If it did, only that one monotone signal would transmit both that selected input and $z$, inconsistent with the mixed polarities $`\neg z\lor x_i`$ at the marker with the others high. At most one further fork remains. At least one of the three controls is high for $z=1$ and all selected inputs low, or the control vector would equal its $z=0$ value. Such a control receives no selected stop. There are at most two pin stops and one fork stop.

### One excess ordinary gate

For $p=1$ at most one pure fork is possible. With no fork, $z$ is alone in its control by the mixed polarities. All other controls are disjoint conjunctions. They form at most two groups by the [single forced pin argument](groups.md#one-ordinary-gate-in-excess).

If the fork is reached from $z$, it carries just $z$ by the same mixed-polarity test as before. At most two controls are reached from it. At least one such control must distinguish the two values of $z$ when all selected inputs are low. Hence at most one receives a selected stop. The other controls outside the fork's reach again form at most two groups by the single forced pin argument.

Otherwise the fork is reached only from selected inputs. Charge one group there. The unique path from $z$ ends at a control which cannot receive a selected stop, since setting that bit low would hide $z$ at the marker. Consider the remaining controls receiving stops. With the fork value fixed high these are disjoint nonempty conjunctions of their stopped variables. Indeed their only possible additional input is the fork signal, and their paths from stopped variables are ANDs. The fork's leaves are disjoint from these variables, so we can realize that high value and make all these controls absorbing simultaneously at $z=0$.

Thus they again reach a single ordinary pin through entries, all on its one backward chain with no other outlet downstream of the first such entry. Every entry after that first one on the way to the pin must be an AND. An OR would stay high at the marker when the first stopped bit is flipped, since no later pure control depends on it. Keep the first group separately and combine all later stopped variables into one conjunction, retaining any other factors in place. This gives at most three groups.

## Two excess ordinary gates

Now $`p=2`$ forces $`r=\nu=0`$. As before, $z$ is alone, and each other control is an independent conjunction of a nonempty set of selected inputs. We change the slice in [the marking argument](tight.md#a-second-proof-of-the-extra-gate-and-the-equality-conditions).

Take $`\sigma`$ to be the restriction $z=0$, each selected control set **absorbing** at its entry, all core inputs free. This is possible simultaneously. Mark every wire constant on $`\sigma`$ and one at $`\tau`$. All pure wires are marked. Each entry with a selected control is also marked. Its output is constant on $`\sigma`$. At $`\tau`$ an OR is one, and an AND has to be one because its selected input can change the answer only through this entry.

Let $h$ gates receive marked pins, of which $j$ receive two. Let $D$ count marked gate outputs with **at most** one marked pin, including zero. Let $E$ count extra uses summed over marked wires. All marked wires are used, since the output is nonconstant on $`\sigma`$. There are $t+1$ marked inputs, and a gate with two marked pins always has marked output. Counting marked pins and then removing the $h$ gates at $`\sigma`$ gives

```math
 h+j=t+1+j+D+E,\qquad h\le t+3,\qquad D+E\le2 .
```

Count by $B'$ the edges from **marked nonpure** wires to unmarked gates. Then $`B'\le D+E`$. Indeed, among $m'$ marked nonpure nodes at least $`m'-D`$ have a marked nonpure parent, since two pure parents would make the node pure. The total number of outgoing edges is at most $`m'+E`$. Subtract the internal edges.

### Continuing past the pure controls

From each selected input follow the unique forward path through marked AND outputs, including through an AND with only one marked input. Stop

1. at a marked wire with multiple uses, including the producing AND if any,
2. on the input to an OR with marked output, or
3. at an edge to an unmarked gate.

No marked NOT can be reached from a marked input. In case 2 the other operand has to be zero at $`\tau`$ or the selected flip would be hidden. This operand cannot depend on the stopped bit, which has encountered no fork. Charge this stop to $D$. In case 3 the last marked wire is nonpure, since the selected entry is marked. Charge this edge to $B'$. In case 1 charge a unit of $E$.

The inputs reaching one stop enter the computation through their conjunction. Up to the stop they pass solely through ANDs and have no other uses. Unrelated factors encountered at these ANDs can remain unchanged. Thus there are at most $`E+D+B'\le4`$ groups.

### Why four stops are impossible

Four distinct stops would require $`D+E=B'=2`$. Every marked fork would be a selected stop. Every node counted by $D$ would be an OR reached at its sole marked pin by a selected path. Every edge counted by $B'$ would be a selected stop. Each stopped wire can be set to zero regardless of $z$ by lowering a selected bit reaching it, since its path comprises ANDs.

The input $z$ cannot fork because it is not a selected stop. Its sole reader is an entry. Suppose it were marked. Follow the path of $z$ through marked nonpure wires to its first fork or an edge to an unmarked node. Such a destination exists since the output is unmarked. The last marked wire there is a selected stop. Lowering the corresponding selected bit would hide $z$ entirely, contrary to the marker. Thus $z$ has only an unmarked reader.

Return to $z=0$ with **all selected bits high**. Every marked wire except $z$ is now one for all core inputs. This follows by induction since marked gates either have two marked inputs or are the ORs just described, and $z$ feeds none of them.

On the original absorbing slice $`\sigma`$, each of the two edges counted by $B'$ carries zero. Its selected path has crossed an entry AND whose selected control was absorbing there, and continued only through ANDs. Each receiving gate is ordinary, since a pure second input would be marked and give a marked output. It cannot be an AND. Its value would be zero on $`\sigma`$ and one at $`\tau`$ by criticality of the stopped bit, making the output marked. The receivers are therefore ORs or NOTs, distinct since a gate with two marked inputs is marked.

On the all-high slice with $z=0$, **both** ordinary receivers now become constant. The later one in topological order has a path to the output. Constancy continues through entries until a further ordinary gate is lost or the output becomes constant. Both contradict $p=2$ and the nonconstant minimum of $G$. This excludes four stops and proves (9).
