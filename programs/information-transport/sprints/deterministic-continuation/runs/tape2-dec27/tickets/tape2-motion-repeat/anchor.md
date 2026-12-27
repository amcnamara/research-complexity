# One intact core suffices for the exchange

**MOTION · strongest version of the [old-span result](repeat.md).** Keep the high address free when restricting the hybrid table. Then a single active slab containing the wrong complete core certifies NO, even if all other bits of the final block are arbitrary. This lets one progress count replace the list of cursor checks. It also identifies a common class of expensive negatives and shows why specifying their law before the machine is harder.

## Statement

Keep precisely [the repeated family, placements and cuts](https://github.com/amcnamara/research-complexity/blob/6860c84bc69740525c465d37d129d5910360952e/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-repeat/repeat.md#the-family-and-cuts) from [SOURCE at c84c83f65](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/crossed.md). In particular every $`256n\lceil\log_2 n\rceil\le S\le 2^{n/8}`$ is allowed eventually. At I the last $`L=2^{\lfloor n/2\rfloor}`$ bits remain. At II the first half of that block already matches, leaving $`L/2`$ bits. There are $`R=2^{k+d-a}`$ whole active slabs per half. Each ends with the very same $`m\sim S\log_2 S`$ bits. An **altered completion** here has a whole active slab of the last half with the canonical core of some $`v\ne u`$. Other unread bits can be anything. All such completions are NO.

On the uniform sprint machine from blank, at both cuts, outside $`2^{-\Omega_M(m)}`$ original mass of rows, the following hold for all sufficiently large $n$.

1. On the matching YES, even on **every accepting path** of a sound and complete guessed recognizer, with $V$ the span reached through that cut and $`t_e`$ counting post-cut work moves across edge $e$ through halt,

```math
\sum_{e\subset V}\min(m,t_e)\ \ge\ \Omega_M\big(m\min(R,m)\big).
\qquad (1)
```

2. For a deterministic decider one common list of that many distinct pairs of old edge and crossing ordinal up to $m$ is paid by the match and by at least $`2^{\Omega(m)}`$ different altered completions. The latter may depend on the machine. Each starts from the very same full configuration as the match.
3. With the [additional location hypothesis](alternatives.md#common-departures-at-retained-nonblank-cells) that the match uses at most $`N^C`$ work moves either through the cut or after it for fixed $`C\ge1`$, the deterministic runs in a possibly different such family have common departures from sites **nonblank at the cut** totaling

```math
\Omega_{M,C}\left(\frac{m}{n}\min(R,m)\right).
\qquad (2)
```

Use only unit departures with distinct site and ordinal and cap each site at $m$. This also holds on the matching accepting paths alone for sound guesses under the same hypothesis on that path. On a wrong word, splicing a guessed prefix could give a particular rejecting branch, with no control of a faster rejecting branch. Only determinism gives the stated charge on the unique rejection.

Each run with $P$ pre-cut work moves pays at least $P$ plus the displayed movement on that run. These are separate tests, with no addition over cuts or statements. The guarantees (1) and 2 have **no** cost hypothesis. For (2) if neither cap holds, the match already pays more than $`N^C`$ in each phase. A unit move at a formerly nonblank site need not recover the old symbol or write any new symbol.

## Keep the high address

Fix the prefix of row $`(A,u)`$ at I. In the entire candidate table suppose one slab at final $H$ with $`X_A=1`$ equals the reduced donor core $`g_v`$ on its $a$ low variables. Assume the entire table has size at most $`S=c+k+h`$. Fix each of the $k$ selected coordinates to one in turn, **leaving all of** $H$ **free**. Each choice removes at least one gate. Indeed an earlier block still witnesses essentiality of that coordinate by choosing the others one and the core at a one. The result after restriction still contains the nonconstant earlier core. Constant propagation in this nonconstant result works for either price of constants.

Set $D$, all unselected coordinates and the other $`d-a`$ core coordinates to the slab address. Use $`a=d`$ for unspecified placement. We have a table of cost at most $`c+h`$ which is $`g_u`$ at every nonfinal high address and $`g_v`$ at the final one. Both reduced cores have exact minimum $c$ since previously ignored inputs can be fixed without loss. The [one-wire rule](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/crossed.md#why-an-extra-gate-matters) makes a different nonconstant block of cost $c$ impossible. Distinct last $m$ bits make $`g_v\ne g_u`$. This proves the assertion. We never need to locate any guard zeros in the new block. At II the earlier unique completion argument also suffices.

## One progress count suffices

Use the [two exterior rays and the center](repeat.md#the-exchange-record) and the width and small-span tests from that proof. Keep the short record (4) there and **name just one active slab** processed entirely on a ray, its visit ordinal and the total number of center advances preceding that visit. These extra fields take $`O_M(n)`$ bits when the crossing threshold is $`u_0=\lfloor\eta m\rfloor`$. Give the same exposed letters as before for all holds. Total post-cut advances in the rays are matched.

Keep the reference center visits and use the donor ray visits in order. At the named visit, let $`E_i,C_i`$ count earlier exterior and center advances in run $i$, measured from the common cut. The mixed entry coordinate is

```math
E_{\rm donor}+C_{\rm ref}=E_{\rm donor}+C_{\rm donor}.
```

The whole slab lies in this one donor visit. It therefore appears in exactly its final address range, regardless of translations and changes to all other visits. The global exterior total ensures the whole input has exactly the right length. The same correction applies at a stop in [alternatives.md](https://github.com/amcnamara/research-complexity/blob/943cdc17125fcacc13298b9915f63998efdf5efe/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-repeat/alternatives.md#match-the-budget-without-sending-every-move) and in the one-interval version there. Use the number of earlier advances **outside the donated region** up to the named visit. Matching the **absolute** entry position, as in that first version, does not suffice. For alternating exterior and center visits starting outside, take advance counts $`(1,2,3,1,2)`$ and $`(2,1,3,2,1)`$. The middle visits both start at three and the exterior totals both equal six. Yet using the second exterior and the first center starts the middle visit at four. All joins can expose zero while the middle donor fragment is 010. Matching earlier center progress corrects both applications with the same bit allowance.

Equal records for different payloads would thus accept an altered completion. For (1) this contradicts soundness even when each accepting path is chosen separately. The record, including both old exterior words and $`J\lt 2u_0`$ crossings, costs at most $`4\lceil\log g\rceil w+O_M(J+n)`$ bits for alphabet size $`g\ge 2`$ and $`w=\lfloor\alpha m\rfloor`$. Choose $`\alpha,\eta`$ sufficiently small. This is below $`m/2`$ with slack. For each fixed $A$, even one bad path gives such an identifying record for $u$. If neither band pays $`wu_0`$, all slabs meet the center on the good rows. Each of the first $`\min(R,u_0)`$ disjoint segments then pays on at least $w$ distinct old edges by the width test. This proves (1) even with clip $`u_0`$ throughout. It supersedes both the conditional clipping at I and the smaller threshold for guesses. The [length lemma](stream.md) is useful for the cost on arbitrary inputs but unnecessary here.

### Stopping before a verdict

Use the [stopped proof](alternatives.md#stop-when-the-budget-is-reached) with the same clip $`u_0`$ at **both** cuts. If fewer than half the last half's active slabs are complete, its final slab is wholly uninspected for large lengths. Replace that entire slab by any different core. Otherwise some completed slab lies in a donated visit by the disjoint segment count there. Include total progress through the stop, total donated progress, and the earlier complementary progress at the named visit just proved sufficient. Exchange up to the stop and append the reference tail, with exposed letters matched. This yields an altered completion, with a distinct word per distinct donor payload. Preserve the common counts by the same unary rounding at cost at most $`20w`$ bits. Shrink $`\alpha`$ if needed. The number of retained ordinals is at least half the budget on each run.

For (2) take $`s=\lfloor\delta m/n\rfloor`$ and $`r=u_0`$ at both cuts. Donate [the single region](alternatives.md#an-interval-with-few-stored-changes) bounded by low-traffic nonblank sites, including its whole history up to the observation endpoint. The absolute location hypothesis applies to the matching reference only, with no restriction on later rejection. Again record only the earlier complementary advances for the named visit. The cost of matching the region's sparse contents, capped site counts and boundary records is now $`O_{M,C}(n(1+s)+r)`$ bits even at I. A true acceptance below threshold with this record would lack any distinct donor by soundness. That reasoning applies to a guessed path too. A true early halt in the first case, with a whole slab uninspected, is impossible by the same substitution.

In both arguments choose small constants so the number of records is at most $`2^{m/2}`$ including all labels and endpoints. For the deterministic multiple-word conclusions discard classes smaller than $`2^{m/4}`$. This loses at most $`2^{-m/4}`$ original mass per test conditional on $A$. The exceptional sets for the two cuts, width and span tests and short records still have exponentially small union. The counts include no physical transition twice on a run.

## Why a distribution of altered completions is different

For cut I on the fixed computable placements and thresholds of [controls.md](controls.md#the-uniform-implementation), **two fixed exact machines** cover all altered completions. Use the same expensive prefix verification, raw backup, small header moved to the fresh side and fallback on longer inputs. In particular the candidate end is checked before a verdict.

1. On the fresh side alone, check whether the final block depends on $D$, an unselected input or one of the $`d-a`$ unused inputs. If it does, reject by the one-wire rule. This costs $`O(n^2)`$ old moves including header transfer. Otherwise fall back.
2. Use the [cut I control](controls.md#cut-i-with-a-wrong-identity-column). When the first test would fall back on an altered completion, **every** active slab now has the donor core. Test the first active slab in the initial half for nonconstant cost at least $c$. This test on the fresh side suffices. On any YES the restriction argument forces this slab to equal $`g_u`$, and ignoring $D$, all unselected and all unused inputs forces the very last $m$ bits to equal $u$. Thus a discrepancy in the final comparison certifies NO. When the first machine falls back on an altered completion, this second test succeeds and rejects. The total old movement is $`O(n^2+m)`$.

Each machine has the explicit exponential setup and total time allowance in controls.md and works on the full domain. At cut II the two machines there already cover **all** wrong halves. Consequently, for any distribution fixed before the machine on altered completions at either cut, one fixed machine has cheap old movement on at least half its mass for infinitely many lengths. Here $`n^2+m=o(m\min(R,m))`$. This obstructs an eventual high-probability claim for that law with unrestricted earlier work. It does not contradict the existence of many machine-dependent negatives in 2 and 3. It leaves a time-capped preparation open.
