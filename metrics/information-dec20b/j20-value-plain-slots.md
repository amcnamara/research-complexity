# When simultaneous recovery pays for an answer list

**VALUE · j20-value-plain · 20 December 2026 · arbitrary joint decoders.** A dimension-independent bound on shared lottery size holds at the original price and fixed additional TV if sets of answer categories can be regenerated at the information cost certified by their simultaneous validity. This condition permits arbitrarily many low-probability answers in each input row. Two consequences across **all** rates are independent tagged fields of arbitrary lengths and random vectors of prefixes of a fixed number of strings. In particular the growing-price prefix obstruction at [`7e73cddd3`](../information-dec20/i20-value-noside.md) does not survive fixed extra TV.

## Model

Use [announced pairs (1)](../information-dec20/i20-value-subsets.md) at `028c60768`, checked at [`445f7a961`](../information-dec20/i20-check-subsets.md). The observation and baseline are constant. Alice sends a fixed-length message before Bob learns any two distinct positions. He answers them jointly. Test TV to independent prescribed rows $`C_x,C_y`$ averaged over coins, worst over words and pairs. Independent shared bits and private coins are unlimited. In the criterion, each full-support prior may choose a finite shared lottery. In a branch the two records are drawn independently from the same one-site channel $`P_x`$ given their respective states. Any joint response is allowed. The cost is the largest branch mutual information and errors are measured after mixing, with arbitrarily small slack. All alphabets are finite. Logs are binary.

Fix a feasible limiting price $R$ at tolerance $e$, in particular $`e=2/5`$. Write $`0\lt\delta\lt1`$ and $`t=\delta/32`$. We bound the number of shared branches at cap $R$ and tolerance $`e+\delta`$. There is no bound on total public randomness. The [direct-response compression](j20-value-plain-local.md) at `9d08202d4` would require a word chosen before the positions. [The finite-record reduction](j20-value-plain-records.md) at `f1ee096ec` controls the local record size at bounded prices but leaves the number of shared branches unrestricted. Here we give conditions that permit a joint decoder to be replaced by a **choice from a list** without increasing wire cost.

## Sufficient condition at high rates

Fix positive integers $g,d$. At any work prior $`\pi`$ of full support allow a partition of the states into at most $g$ groups and a full-support test prior $`\rho`$ giving each group the same mass as $`\pi`$. In each state divide the positive target letters into at most $d$ slots. Other letters are invalid. A slot may be missing, and at most one slot per group can be designated as a tail. Assume the following.

1. Within each group the distributions of the target slots have TV diameter at most $t$.
2. For a group $G$ and a set $F$ of slots specify a nonnegative charge $`c_G(F)`$. For every tuple of fixed letters $`(z_j)_{j\in F}`$ we have

```math
\Pr_{X\sim\rho\mid G}\{z_j\text{ belongs to slot }j\text{ at }X
         \text{ for all }j\in F\}\le 2^{-c_G(F)+tR}. \qquad (1)
```

3. For every $`G,F`$ a new record can be generated from the state in $G$ that permits any **one** of the ordinary slots in $F$ to be answered with the target conditional law given that slot. This must work for every state where the slot exists. The same record channel must serve every choice, with mutual information at most $`(1+t)c_G(F)+tR`$ at the work prior conditional on $G$. The record may be generated afresh after $F$ has been selected. If $F$ contains the designated tail then $`c_G(F)\ge R/(t\pi(G))`$.

In particular (1) may be a count of jointly consistent strings. It need not impose additive costs on nested or overlapping answers. It is enough to take

```math
M=\lceil d/t\rceil,\qquad L=2gM,\qquad
H=1+\frac{d\log(L+1)+d+\log g+1}{t}.
```

**If $`R\ge H`$, then $`1+(g2^d)^2`$ shared branches suffice.** The bounds are independent of the number of letters or states.

### A short list against all partner groups

Take the original criterion at $`\rho`$ with cost at most $`R+1`$ and error at most $`e+t`$. In a fixed branch, given a single record $U$, simulate $M$ fresh independent hypothetical partners from every group using the conditional test prior and the record channel. Use the original decoder on each pair with fresh coins and list our own proposed letters. Do this for either position in the ordering, giving at most $L$ letters. Their generation uses no further information about our state. At the true state $X$, let $F$ consist of the slots hit by the list.

Test two independent inputs from specified groups using $`\rho`$ conditional on each, with independent lists and the actual joint rule. For either position condition on that site's state and record. If an actual slot has probability $p$ of being named by the decoder against that partner group, the chance it is named but absent from the list is at most

```math
p(1-p)^M\le 1/(M+1).
```

Indeed the event of exactly one hit in $`M+1`$ independent trials has probability at most one. The total loss for the pair is at most $`2t`$. This avoids needing to name all possible answers in a slot, which could defeat the posterior enumeration in [the bounded support proof](../information-dec20/i20-value-slack-lists.md) at `5a91e0659`.

### Paying for the whole set

At a fixed group use the list, record and true state to specify for each slot its first witnessing index, or zero for absence. The witness vector $W$ has at most $`(L+1)^d`$ values and determines $F$. For any fixed record, list and witnesses the true state lies in the event in (1). Thus the divergence of its posterior to the conditional group prior is at least $`c_G(F)-tR`$, by conditioning the prior on that event. This works for a random $F$ because the entire witness vector was disclosed for the calculation. Averaging gives

```math
\mathbb E c_G(F)\le I_\rho(X;U\mid G)+ d\log(L+1)+tR
\le R+1+d\log(L+1)+tR\le(1+2t)R. \qquad (2)
```

Here $G$ denotes the random group in the expectation, and the branch is fixed. The list is independent of the true state conditional on the record, while conditioning the information on a function of the state cannot increase it. Compare [Scarlett and Cevher v3, Theorem 2](https://arxiv.org/pdf/1901.00555v3#page=10) for approximate recovery. The present claim uses a separate charge for each subset selected by the witnesses.

In particular within **each group** the probability a tail occurs in the set is at most $`(1+2t)t\le2t`$, by the threshold in assumption 3 and the equal group masses.

### Replacing records and compressing branches

In a fixed branch draw $F$ at a site from the above conditional law given its group **alone**. Include $`G,F`$ in its new record and use the simultaneous generator of assumption 3. The information at $`\pi`$ is bounded by

```math
\log g+d+(1+t)\mathbb E c_G(F)+tR\le(1+6t)R .
```

Conditionally on $`G,F`$ the work prior within the group is unchanged, so (2) and the group mass equality apply.

For any two groups the mixed set pair has precisely the law in the short-list test. Use the conditional law of the actual slot pair in that test given the groups and sets, **averaging out the branch**. Treat invalid, absent from the set, and tail choices as failures. This gives a decoder using only the groups and sets before asking each new generator for its selected ordinary letter.

To check TV, the actual slot pair with invalid choices marked has overlap at least $`1-e-t`$ with the average product of target slots at the two independently sampled states. This is contraction at each state and then averaging. Changing to the target slots at any two fixed states of these groups costs at most $`2t`$ more. Removing valid choices missing from the lists costs at most $`2t`$ and removing tails costs at most $`4t`$. On retained common mass, the two requested slots necessarily exist at the fixed states. The generator draws are independent conditional on those states and sets and play no role in slot selection. They restore the exact conditional product law on the common mass. Fill failures arbitrarily. This gives TV at most $`e+9t`$ on every pair.

Only the mixed tables of sets for each ordered group pair matter. Preserve these tables by Carathéodory in at most $`(g2^d)^2`$ coordinates, retaining the individual branch bound. Finally erase each site record independently with probability $`6t`$, giving any fallback on erasure. The cost is multiplied by $`1-6t`$ while TV rises by at most $`12t`$. This proves the bound.

## Two applications with unrestricted numbers of tags

Pick any tag independently of the state according to a fixed distribution. Report the tag together with true bits as follows. All combinations of input bits are allowed.

- **Independent fields.** Each tag names a field of arbitrary length and reports the entire field. Different fields use disjoint input bits. Repeated tags for one field are allowed.
- **Prefix vectors.** There are $h$ strings. Each tag specifies a vector of prefix lengths and reports all these prefixes together. There is no bound on the string lengths.

For independent fields use $`h=1`$ for bookkeeping regardless of the number of fields. **At all prices the bound depends only on $`\delta,h`$.** This includes the prefix obstruction in [the no-observation lower bound](../information-dec20/i20-value-noside.md), independently checked at [`744cd6911`](../information-dec20/i20-check-noside.md). The slack there decreases with the number of tags.

### Large prices

Use one group with the uniform test prior. Tags with some length exceeding $`R/t`$ form the tail. For independent fields bin the other lengths starting with $`[0,tR]`$, then intervals open on the left and closed on the right with endpoint ratio $`1+t`$. Charge for a set of ordinary bins the sum of their lower endpoints. Witnesses in different bins prescribe distinct fields and so satisfy (1). To regenerate, independently sample one tag per selected bin with the conditional target probabilities and include its identity and true field. The tags themselves carry no state information. Combined field lengths cost at most the sum of the lower endpoints times $`1+t`$, plus $`tR`$ **once** for the first bin. Geometric binning avoids paying an additive error for each occupied bin.

For prefix vectors bin ordinary lengths coordinatewise by rounding down to multiples of $`tR/h`$. Charge the sum of the coordinatewise maxima of the rounded lengths over selected bins, with zero for no bins. Each consistent witness tuple specifies at least these many distinct bits. Store the longest prefix needed in each coordinate across all tags in all selected bins, at cost at most the charge plus $`tR`$. Answer a selected bin by drawing a conditional tag and shortening the stored prefixes.

In both cases if the tail is selected take the maximum of the ordinary charge and $`R/t`$. A tail witness alone specifies this many bits, and the generator need not answer the tail. This bound on slots suffices.

```math
d=2+\left\lceil\frac{\log(1/t^2)}{\log(1+t)}\right\rceil
        +(1+\lceil h/t^2\rceil)^h .
```

Use $H$ above for this $d$ and $`g=1`$. The proof applies for $`R\ge H`$. At these prices even restricting inputs to any subset of density at least $`2^{-tR}`$ is allowed. Conditioning the test prior on this subset incurs at most the permitted loss in (1).

### Smaller prices by reduction to bounded alphabets

Return to all input combinations. For $`R\lt H`$ set $`T=\lceil(H+2)/t\rceil`$. Form a smaller experiment adding together tag masses according to these rules.

1. For independent fields use one string for each occurring length up to $T$, and an extra length-$T$ string if longer fields occur. Merge tags by exact length up to $T$ and have the merged tag request the corresponding string. Merge all longer tags into one tail tag requesting the extra string.
2. For prefix vectors truncate each string to at most $T$ bits. Merge ordinary tags by exact vector if all lengths are at most $T$. For other tags retain only the index of the first length exceeding $T$ and the length-$T$ prefix at that index. These are tail tags.

State and output alphabet sizes are now bounded in terms of $`T,h`$ only. This experiment is attainable at cap $R$ and the original tolerance. Indeed embed its states in the original problem by repeating the same field at each occurrence of a given short length, using the extra string for every longer field with zero padding, or by padding each truncated input in the prefix case. A fixed local output transformation gives the prescribed smaller law. Apply this restriction to whole words. By the announced-pair criterion at the uniform smaller prior, take a lottery with cap at most $`R+\epsilon`$ and error at most $`e+\epsilon`$ for arbitrarily small $`0\lt\epsilon\lt1`$. Preserve its entire mixed pair table by Carathéodory. If the smaller state and output counts are $a,b$, at most $`1+a^2 b^2`$ branches suffice.

To lift a branch at each site, independently preselect one original tag for each ordinary merged tag with the true conditional weights. For independent fields feed the corresponding selected fields to the smaller channel and use arbitrary dummy tail bits. For prefix vectors use the truncated inputs. Before feeding them in, add a fresh independent uniform bit mask to **all** smaller strings modulo two. Include masks and preselected tags in the record. They cost no information by themselves. Given these variables the channel sees only a deterministic function of the original state. Averaging the induced smaller priors over masks gives the uniform distribution, so concavity of mutual information in the input prior bounds the cost by $`R+\epsilon`$ for every work prior.

Run the smaller joint decoder without access to masks or preselected tags. On ordinary answers undo the relevant masks and restore the preselected tag. Conditional on masks and preselection, the smaller output still has the row TV guarantee after branch mixing. The smaller target restricted to ordinary answers on both sites lifts after averaging to exactly the ordinary part of the original product law.

It remains to justify discarding all tail matches, even when total target tail probability is large. At any two fixed original states and fixed preselection the masked smaller inputs are independent uniform. In a branch the probability $p$ of naming a correct tail on one site satisfies

```math
pT-1\le R+\epsilon.
```

Indeed decouple that site's smaller record from its uniform input while preserving the independent other site and the decoder. This costs divergence at most $`R+\epsilon`$ from the original law to the decoupled law. In the decoupled law a correct tail requires guessing $T$ independent fair bits even for the decoder's chosen index, hence has probability at most $`2^{-T}`$. Binary data processing proves the inequality. Thus on average discarding overlap on tails loses at most $`2t`$ for the pair. Any fallback completes the law. The total error is at most $`e+\epsilon+2t`$, proving the all-price claim.

## Checks and remaining boundary

[Exact controls](j20-value-plain-slots.py) check 5,083 hit inequalities, 3,840 independent-field and 992 overlapping-prefix witness and regeneration cases, and 30,948 masked prefix recoveries. [Lean](j20-value-plain-slots.lean) checks the missed-slot inequality and the final erasure budget. The information, list and lifting arguments are hand proofs. No priority claim.

A general row need not admit a chosen slot partition with a simultaneous generator at the validity charge. For example a uniform positive floor over all labels permits every letter as a valid witness in the one-slot partition even when most of the law is sharply state dependent. Nor is the bounded-alphabet restriction automatic for such rows. The unrestricted joint question remains open here. A route beyond this condition would need to price mass within slots, or prove that a channel can be redesigned to ignore the gap between validity and faithful regeneration.
