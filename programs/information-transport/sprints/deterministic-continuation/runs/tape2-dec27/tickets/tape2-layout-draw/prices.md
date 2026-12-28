# How far can a known law be singled out?

Here are lower controls for [the menu bound](menus.md). First fix a seed and planting $P$. Use only words on the **recoverable** profiles of at most $`k=\lceil33Z/Q\rceil`$ active suffix rows. This includes the entire [paired list](pairs.md). A bare Hamming distance bound with changes spread over more than $k$ chunks need not have this property. Allow position-dependent tags on a single literal copy as in the assignment. The machine below is fixed. Only the rule choosing actual points of its runs will use the law and seed.

## Charge the earlier work

Use the [published comparison schedule](https://github.com/amcnamara/research-complexity/blob/89772603867c01d1f7b72777ef8f41945cdb37b4/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool/limits.md#the-boundary-for-arbitrary-late-conventions) after [canonical recovery](https://github.com/amcnamara/research-complexity/blob/cb1f05a645d0f8c70f54a65a6ac82886f7181211/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-witness/recovery.md#make-a-literal-cut-at-the-previous-recovery-cost). The machine charges the full read, length verification, recovery, exact preprocessing and comparisons. On any such profile with a negative, the suffix is nonzero on every arrangement. Full-word separation and recovery give the same planting for every arrangement with the prescribed nonzero rows. The ordinary fallbacks for other lengths and words remain available. No seed or signal is given to the machine.

From the permanent marker onward the schedule reaches the comparison with **each** genuine negative of that profile on every comparison word. Process mismatches first. On a negative, put the equal comparison last. A positive can visit every comparison without a match. Each comparison begins with a common state and head position and one ordered literal copy with a fixed target track. At a match a single scan to the delimiter rejects in $O(kQ)=O(Z)$ moves. The schedule information can lie entirely outside this scan. For a fixed comparison target the initial exterior used on that equal run, layout and tags are fixed throughout the profile. Exactness and finiteness of this expensive control are all that is used. It supplies no fast read. For any fixed $c_i\gt0$ these equal continuations eventually have fewer than $c_iZQ$ remaining moves.

Fix up to $p$ literal coordinates **per profile**. Group draw outcomes by canonical nonzero names, weights and the prescribed values. For each group $A$ designate up to $h$ most probable distinct negative words in $A$. On **all** comparison inputs having these same data let the rule return the schedule points for those targets. Membership in the draw support is never required of a comparison input. Use a harmless common convention for groups with no chosen target. The rule is fixed before the extra bits. Even for $h=1$ the point may depend on the comparison input. For each selected target, its coordinate values pin the required comparison throughout the slice. In particular this rule catches at least

```math
\sum_A\ \sum_{j=1}^{h} q_{A,j},
```

where the $`q_{A,j}`$ are the atom probabilities given the seed, ordered within $A$ and padded with zeros. They have **not** been renormalized within groups. Each outcome is counted once. The labels do not become free machine observations.

## Sharpness for the paired list

Take the first $p$ of the $H$ label coordinates of [the paired construction](pairs.md#keep-every-label-well-supplied). The comparison control catches a fraction at least

```math
\min(1,h\,2^{p-H}) . \qquad (3)
```

Every one of the $2^p$ label cells has exactly $`2^{H-p}`$ equally likely representatives. Thus the dependence in [bound (1)](menus.md#guarantee) is sharp up to a constant for a fixed machine and copy cap. With pins the tags in this control are stable after the label is fixed. For zero pins every individual target comparison uses codes fixed on the entire profile.

If the rule can choose a separate point on one comparison word **for each ordering** of its row names, these orderings can encode a large menu. In the paired list at least $`(M-F)/Q=\Omega(Q)`$ rows are active because every free pair contributes a minority position. Their permutations have $`\Omega(Q\log Q)=\omega(H)`$ bits of capacity. Index the $2^H$ target comparisons by distinct permutations. This defeats a guarantee permitting a fresh permutation-indexed cut per target on the same comparison word. It does not apply to one designated configuration per word. That case allows renaming the same representation without changing the chosen point.

## Necessity for other laws

Take any law on recoverable profiles given this seed using at most $d$ additional independent fair bits. Pad shorter draws to length $d$. At $p=0$ the same machine and a suitable rule catch at least $`\min(1,h\,2^{-d})`$ by the heaviest atoms, even on one profile. Thus a desired error $`2^{-\delta H}`$ requires

```math
d\ge \delta H+\log h.
```

For positive $p$ there is a further bound independent of how well the distribution hides its labels. Put $D=kQ$, $`0\le p\le D`$, and

```math
B_p(h)=\sum_{j=0}^{p-1}\binom Dj+(h-1)\binom Dp,\qquad
V=\max(h,B_p(h)).
```

The same control can attain at least

```math
\min\{h\,2^{p-d},\,h/V\}. \qquad (4)
```

Indeed, if any canonical profile has more than $`B_p(h)`$ distinct supported negatives, pad it to $D$ coordinates by fixed zeros. The [rich projection lemma](Projection.lean) with deletion budget $h-1$ gives $p$ coordinates with at least $h$ distinct representatives for **each** pattern. A shattered nonempty set cannot use any padding coordinate. Each representative has probability at least $`2^{-d}`$. In this case the rule catches at least $`h\,2^{p-d}`$ even using that profile alone. Otherwise selecting the $h$ largest atoms of each profile captures at least the fraction $h/V$ of its mass. Sum over profiles.

In particular whenever $`2^p V\le 2^d`$, the lower bound is $`h\,2^{p-d}`$ for **every** such law. This range includes $d=H$ with $`p\log Z+\log h=o(H)`$ and also a sufficiently small fixed multiple of $`H/\log Z`$ pins with $`\log h\le H/2`$, by $`V\le h(p+1)D^p`$. For error $`2^{-\delta H}`$ in this range the necessary bits increase by $p$ in addition to $`\log h`$. The lower bound (3) for the particular paired list continues through $p=H$. A matching necessity for every law over that full pin range is not shown.

## Finite controls

[prices.py](prices.py) considered 6,809 integer multiplicity laws on three-bit words, through three fair draw bits, with three profile partitions. It checked 245,124 choices of law, partition, pin budget and menu size. Of these 157,896 used multiple nonempty profiles and 573 attained equality in the stated rich range. [overlap.py](overlap.py) checked 85 menu schedules including compatibility for all off-list comparison words. The designated negative comparisons were always reached, with the equal one last. These checks use abstract marked subsets. They test the probability and timing arguments independently of how expensive the preprocessing is.

```sh
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-draw
python3 -B "$d/prices.py"
python3 -B "$d/overlap.py"
```
