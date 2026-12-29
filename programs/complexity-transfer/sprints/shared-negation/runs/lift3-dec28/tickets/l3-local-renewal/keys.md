# Prepare the remote labels locally

**WINDOW · circuit · additional deterministic result.** The [coarse interface](reset.md#translating-a-request-across-centers) permits lookup at $`H'((U_b Z)_{J_\lambda(r,0)},0)`$ for a particular sender. Applying every other center's dense window change separately can cost too much. Here is a way to supply the **entire array of sender labels** of a given receiving vector for a projected scalar implementation, without assuming fast matrix multiplication or free access to another center. It changes the labels used for these remote lookups only. The body of the long sums remains a separate problem.

## A fixed dictionary of observations

Let a common sequence have $m$ fine versions in total across all centers. Suppose $`m=O(S)`$, with $`p=\Theta(s)`$ fine versions per center. More generally a subpolynomial overhead in $`m/S`$ can be absorbed as specified below. Take $t$ lists and $t$ maps per version and $q$ bits per map with $`t,q=O(u)`$, $`u=\lceil\log_2(n+2)\rceil`$. The list and rank hypotheses are those of [the local scan](record.md#data-and-premises). In particular the relevant zero fibers have dimension at most $`q-7`$ for the additional injection estimate below. This dimension bound follows from the usual rank loss $f$ by choosing $`q\ge g+d+f+6`$.

For each possible sender $a$ fix $t$ global maps
```math
      \widehat H_{a,l}(Y,z)=G_{a,l}Z+F_{a,l}z,
       \qquad Z=CY,\qquad 1\le l\le t .
```
Here $G$ has $N$ columns, $F$ has $d$ and each has $q$ rows. All are fixed for the lifetime of the scan. For one vector $Y$ concatenate, in public order,
```math
                        \mathcal D(Y)=(G_{a,l}Z)_{a,l}.
```
It has length $`m t q`$. It is independent of rank, prefix, list, right side and auxiliary value once $Y$ is given. Add the following linear observations to every stored row in fine version $j$ of a center.

1. Keep the $`tq`$ bits of that version's **own** part of the dictionary.
2. Split the entire dictionary into groups of $s$ consecutive bits, padding the last by zero. Store $`\phi_j`$ of each group, using that center's local code.

These observations are initialized at zero and are ordinary data under every sum, copy, admission and rank increment. On the adding branch the required observations of the incoming column are precomputed constants, included once by the same coefficient as the other data. They never enter the definition of a local label. The dictionary and its coded groups are not replaced at a coarse reset. Thus this construction does not ask the external service to create the labels it needs in order to operate.

In fact this argument stores *any* fixed dictionary of that many linear forms on $Y$. Its use here will be to give the exact label $`\widehat H_{a,l}(Y,0)`$ for the known member in each requested remote fiber. Sharing a name alone would not give that label.

## Storage and scale

The new term is $`tq+\lceil mtq/s\rceil`$ **bits of observation**, each with two value flags. To retain the strict $`O(s+S/s+n/S)`$ observation count, choose the two allowed scales with some room. For example put
```math
  z_0=\lceil n^{1/3}\rceil,\qquad
  s=u z_0,\qquad S=s\lceil z_0/u\rceil .
```
Then $`s=n^{1/3+o(1)}`$, $`S=n^{2/3+o(1)}`$, $s$ divides $S$, $`S/s=\Theta(z_0/u)`$ and $`n/S=O(z_0)`$. In particular $`S t q/s=O(s)`$. All interval and ring arguments used only $`S\ge s`$, the stated displacements and padding. Take $`N=4S\lceil(n+4\Delta+4S)/(4S)\rceil`$ as before. The costs $`s^2`$ per local renewal and $`Ss`$ per coarse preparation below have the requested exponents at these scales. With $`m\le S h(n)`$ for a specified $`h(n)=n^{o(1)}\ge1`$, replace $u$ in this scale choice by $`\lceil u\sqrt{h(n)}\rceil`$ only in the definitions of $s,S$. Then the same count holds with the extra subpolynomial cost allowed in the question. At exactly $`S=s^2`$ without such slack this particular dictionary can require an extra $`O(tq)`$ factor in observation count. The [basic record](record.md#record-on-one-row) does not have that limitation.

## Local extraction at an old receiving row

At each coarse boundary perform the [ordinary fine read](local.md#a-correction-between-two-fine-versions) on each dictionary group. Within the center the scalar used by a fine sender is its position of that group. The exact same $`Q_c`$ and **ordinary** fine key $\alpha'$ as in the small-window proof suffice, even though the value is a function of the entire global tape. Each reliable asserted flag is from the specific $Y$ requested. Each group costs $`O(s^2)`$ per receiving name up to the label factors, including all rank and activation checks, sums and the positive decoder. Consequently the aggregate cost per receiving name is at most
```math
   O\big((1+mtq/s)s^2\big)
           =O(s^2+mtq s)\le Ss\,2^{o(\log n)}
```
before the label factors. The resulting array is temporary, needed only to perform the long requests. Do not treat it as a stored part of every ordinary step. In particular all of these gate counts charge for obtaining the keys even when most fine versions are queried.

Require all needed bits of a key before using it. A missing bit silences the affected lookup. If the construction instead requires a complete array at a particular receiver, a failed local preparation can suppress that receiver's row on a false guess. Neither operation alters the always available ordinary center keys of the other old records, since all questions use the unmodified pre-reset banks. At true indices the whole array for each relied-upon row is exact. With faulty fine versions the same fixed local budget applies separately to every dictionary group, even when the fault changes its answers across groups.

## Building sender tables under the new keys

Fix a sending version $a$, its active slot, a list, a name and a chosen scalar observation $\sigma$ for a long group. At each of the original local maps, reindex the complete rows by the **new** key $`G_{a,l} Z+F_{a,l}z`$, computed from the stored own bits and the actual auxiliary part. For each key and value take the OR of all matching complete rows, then take the majority of these bits over the original local maps for that same list, name and choice of $l$. In particular the new index is computed on one local row before mixing contributions.

On any good original map the row gives true data. Hence all its deposits are present in the mathematical projection to $`(\widehat H_{a,l},\sigma)`$. At the true state it deposits every such flag. A strict majority of original maps suffice for these two claims even if the new map has collisions. Reindexing is a positive operation using the two rails of the key. Direct testing of all destinations costs $`2^{2g+O(\sqrt u)}`$ up to polynomial factors in $u$ per name and scalar, including the old labels and the new ones. The projection never depends on a chosen inverse, a guess of a good old map or a table produced at a later stage. The old complete checks cost $`O(s+S/s+n/S)`$ times the label factors once per row. Reindexing all long code groups is possible at the same order with that record length. Reindex before any use of the projected tables to form new names.

Now let the external procedure form a projected sender table at the [translated center name](reset.md#translating-a-request-across-centers) $`U_bQ_0`$. Its proposed bit must be below the exact projected fiber flag, and exact on a true matching slot at an onto list. The fine equations have the known member $`(Y,0)`$ there. The receiver's newly decoded $`G_{a,l}Z`$ is its label. Thus at any injective new map a lookup of that key gives only the desired symbol, and gives it exactly on the true path with the specified list. A missing matching slot is silent. Vote over new maps at one list, then OR lists. A colliding local map alone, an omitted auxiliary term in the deposits, or an OR across maps before the first vote would not justify this step.

## Additional label premise and what remains

For fixed good spaces the extra requirement is modest. Draw each $`(G_{a,l},F_{a,l})`$ independently and uniformly. On the zero fiber, $`(Z,z)`$ is an injective observation by the common-sequence premise. Thus a fixed map collides with probability at most $`2^{-7}`$ by union over the nonzero elements of that fiber. Failure of a strict majority costs at most $`2^t 2^{-7t/2}`$ per list and state. With $`t=16u+1`$, union over at most $`(n+1)^2t`$ triples of prefix, rank and list gives less than $`n^{-10}`$ per eligible version eventually. This event concerns the actual mathematical spaces. Conditional on the spaces it is independent across versions. Carrying symbols of all the other maps as values does not alter local membership, mathematical kernels or that calculation. If counting failed maps as failed versions, reserve room in the local and outer fault budgets. This estimate alone does not guarantee the other hypotheses for either population.

This solves the problem of giving each receiving row all remote **keys** within the local preparation price. It does not sum the corresponding projected names simultaneously. Charging $`\Theta(S)`$ operations for every one of $`\Theta(S)`$ different senders per row would still cost $`\Theta(S^2)`$ before the label factors. A compatible long-sum or transfer method is necessary for the stronger global exponent.
