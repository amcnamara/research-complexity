# Predict any accepting name with a hidden deletion

[Earlier prediction inequality](../bit-redundant-seeds/prediction.md) · [Counting lemmas](Group.lean) · [Finite tests](check_group.py)

The earlier experiment asks for one consistent selection on each control before the ordered deletion is known. Here we can dispense with consistency, if we hide which of $d$ candidate deletions is the real one. **Any accepting name** will do. Choices may differ on every group and between the two roles of a control. The predictor has less exterior information but can take a separate direct budget in each hidden row. This gives another sufficient condition for linear cost.

## Distribution and model

Use the [actual printed image and common seed](../bit-redundant-seeds/exchange.md#printed-model-and-witness) at `a495f69c2e934b50818f2b03f7206b1288ef1476`. Write $`2^k=4n`$, $`w=k/16`$, $`N=\Theta(nk)`$, with $k$ a sufficiently large multiple of 32. Each row has eight fields, each encoded by a $k$-bit address in a prescribed fibre. Uniform independent fillings allow exact replay of any transcript constraining fewer than $w$ distinct bits per changed field. All printed copies of a site agree. Costs $p,q,e$ in printed bits cover shared setup, **one whole proposal** after setup and the additional decoded bit at any candidate respectively. Set
```math
a=\lfloor w/4\rfloor,\qquad b=4q+e,\qquad
\ell=2^{K'+1}-1,\qquad M=p+2\ell(T+4)q .
```
Fixed target locality $K'$ and a valid source are required on every promised print for every seed. An independent common seed gives probability at least $2/3$ of a unique nonzero endpoint reporting the right bit on each exact-three print. Failure multiplicity is unrestricted. Complete the deterministic trees at the caps off promise. No input-dependent advice is given to the transformation.

Use $`p+2q(\ell+1)\lt nk/4`$ as otherwise linear cost holds. The [spare extension](../bit-redundant-seeds/local.md#what-locality-supplies) then gives valid setup and the affine identity for the two proposals together on each control. It gives source validity there too. Indeed at most three additional proposals suffice to exhibit a failed source equation, and an untouched spare pair extends such a transcript to a promised input. Thus the auxiliary name of the earlier experiment is unnecessary here. One genuine nonzero endpoint always exists. No uniqueness or correct decoding is required off promise.

Use the [uniform ordered choices](../bit-redundant-seeds/exchange.md#two-controls-two-promised-tables). For clarity the active red set $R$ has size $n$. A derangement $f$ on $`R\cup\{s_0\}`$ gives the control $`X=I_f`$ by cutting the arrow from $`t=f^{-1}(s_0)`$ to the source. The eligible $r$ are red, distinct from $t$, with $`u=f(r)\ne t`$. There are at least $n-2$. Swapping images of $t,r$ gives $g$, the other control $`Y=I_g`$ with cut $r$ and eligible index $t$. This is an involution on ordered choices. The red table $J$ removes $`r\to u`$ from $X$ or $`t\to u`$ from $Y$. The blue table $L$ adds $`t\to v_1`$ and $`v_2\to v_3`$ to $X$, using the same three cyclic blue spares as in the exchange. Define
```math
D_X(r)=\{r,u,v_1,v_2,v_3\},\qquad D_Y(t)=\{t,u\},\qquad S=D_X(r)\cup D_Y(t).
```
For fixed control and role extend $`D_i(j)`$ by that role's formula to all its eligible indices $j$. On the first side a row occurs at most $`\Delta_X=3`$ times, on the second at most $`\Delta_Y=2`$. For red rows use injectivity, for spares use the cyclic order. When counting on the *same* control in both roles together, a given row occurs at most four times. The changes from side $i$ to $J$ are contained in its actual $`D_i`$, and the changes from $J$ to $L$ are contained in $S$.

## What the prediction rule sees

Choose $`1\le d\le n-2`$. On each side let $h$ denote its real eligible index ($r$ or $t$). Independently given the order, take a uniform $d$-subset $H$ of eligible indices containing $h$. Conditional on this side's control, the index $h$ is uniform, by uniform ordered choice and the involution. Equivalently we draw a uniform group $H$ and then a uniform secret member. The side's hidden rows are
```math
W_i=\{\text{cut of this control}\}\cup\bigcup_{j\in H}D_i(j).
```
On side $Y$ this set can omit the three blue spares. In both cases it contains $`\{r,t,u\}`$.

Give the predictor the nominal control, role, $H$, seed, setup transcript and nominal uniform filling outside $`W_i`$. **Do not give it the secret member.** It may take at most $a$ further direct bits in *each* hidden row, and at most $T$ adaptive calls returning both proposals at a chosen label. Allow arbitrary computation and independent private randomness. Let $`\epsilon_i`$ be its mean probability of failing to return any accepting name on that nominal control.

Then
```math
\frac13\le\epsilon_X+\epsilon_Y+
\frac{16M}{a(n-2)}+\frac5d+
\frac{5(d-1)b}{a(n-3)} .\qquad (1)
```
In particular for $`p+(1+T)q+e=o(N)`$, take $d$ tending to infinity slowly enough that $db=o(N)$. Every such rule has mean error at least $`1/6-o(1)`$ on a fair side. For a fixed error margin $\gamma$ below $1/6$ and bounded $T$, it suffices for linear cost to succeed with that margin for one fixed $`d\gt 5/(2\gamma)`$. These conclusions concern prediction of **acceptance**, without requiring the rule to decode the answer. Setup and the original decoding remain charged.

## Simulate and validate

Run each rule with its own nominal information on $J$ as well as on its control. For each requested label, simulate the reply by the [affine identity](../bit-redundant-seeds/prediction.md#simulate-a-prediction) with fresh independent directions. This XOR uses $\ell$ evaluations of the pair, individually uniform in label conditional on the entire filled table, seed and history before the call. The rule can also see the finished simulation transcripts. Validate the **returned** name by at most four more such calls checking the mutual directions, without the decoder. Reject malformed predictions. The simulations are exact by locality and spare extension.

Count setup and all these evaluations, counting distinct address bits separately within setup and each evaluation. Exclude the direct allowance. Declare a diagnostic hit if this count on $`D_i(h)`$ together with the cut row reaches $a$. The rule never sees this diagnostic. Denote the monitored union here by $`S_i`$, so $`S_X=S`$ and $`S_Y=\{t,r,u\}`$. Complete all rules on absent data within their caps.

The event of validation with no hit transfers from the nominal control to $J$ by exact stopped replay. Fix the order, group, seed and private randomness, including the directions. Couple all unchanged addresses identically. On changed rows there are at most $a$ direct bits each and fewer than $a$ other reads in total before a hit. All supplied exterior data agree.

For either rule the hit probability on $J$ is at most $`8M/(a(n-2))`$ on average. Split a hit into reaching $a/2$ on $`S_i\cap D_X(r)`$ or on $`S_i\cap D_Y(t)`$. For the former, transfer to $X$ stopping on the indicated intersection, for the latter to $Y$. Every row that can change on the corresponding leg lies in that intersection. The exterior granted to the rule is coupled identically even when replaying on the opposite control. When making this split ignore the original diagnostic, since the simulation can continue and does not see it.

On a fixed filled control, the expected row charges are bounded by the counts in setup plus $`\ell(T+4)`$ times the expected counts of the pair at a uniform label. Their sum is at most $M$. This envelope is independent of the group and secret, including on the opposite control. Markov's inequality, the four total incidences per control row across the two roles and at least $n-2$ eligible indices give the claimed bound. Hence validation without a hit fails on $J$ with probability at most $`\epsilon_i+8M/(a(n-2))`$.

## The first row read heavily

After successful validation with no hit, run the **original** complete endpoint test and decoder at the predicted name, from the original setup alone. Count the distinct additional bits per row of that test, with no assistance from the predictor. Mark a row as soon as its count reaches $a$. Fix any deterministic probe order. Consider only the first marked row in $`\bigcup_{j\in H}D_i(j)`$, if one exists. There are two different reasons it could occur.

1. **It belongs to the secret set.** Include validation and no hit, and transfer this event from $J$ back to the nominal control by replay stopped at this first row. The changed rows are in $`D_i(h)`$, so their complete test counts are at most $a$ each through this step. The total per changed row, including direct bits and simulation, is at most $`3a\lt w`$. On the control drop the diagnostic restriction. Run the unconstrained rule and validation, recording the first row if any. Given the control and group, filling, seed and private coins, this row does not depend on which member is secret. It lies in the secret set for at most $`\Delta_i`$ members. Thus the event has probability at most $`\Delta_i/d`$ on average. It would be invalid to condition on passing the diagnostic and still assume a uniform secret.
2. **It belongs only to other members.** Here work on $J$ and require success of the transformation. Fix the ordered choice, seed and filling. Every validated prediction is the unique name, so its complete post-setup transcript is fixed before the other group members are drawn. At most $b/a$ rows are marked anywhere in that transcript. Each has at most $`\Delta_i`$ incident indices. Each nonsecret index has inclusion probability at most $`(d-1)/(n-3)`$. A union bound costs at most $`\Delta_i(d-1)b/(a(n-3))`$. This bound uses no conditioning on the predictor having validated.

Consequently, except for the two losses just bounded, a prediction validating without a hit on a successful $J$ has a complete test using fewer than $a$ additional reads **in each row** of its own $`D_i(h)`$. This is the step that replaces a preselected common name. The hidden index is used on the control in the first case. The successful deletion is used in the second case.

## Return to the blue promise

Use both predictions on the **same** filling of $J$ with the same transformation seed. On success and with neither type of loss, the validated names coincide, the report is red and the original common test is light on each row of $S$. Retain an event involving just the first rule on $J$. Require validation, no hit, and an original acceptance reporting red with fewer than $a$ post-setup reads in each row of $S$. Drop success and all restrictions involving the second rule or the extra group members' test counts.

This last event transfers to $L$ by stopped replay. The first exterior omits $S$, and fewer than $w$ bits in each changed field suffice even including the direct allowance, setup, simulation and full test. The event forces failure on $L$. The two promised failure probabilities average to at most $2/3$ in sum, since the order and tables were chosen independently of the seed. Adding the two validation losses and both first-row bounds gives (1). The estimates never charge a bound on how many names accept on a failed seed.

## Limits and checks

The group is essential to this argument. A rule told the index can steer its original verification directly to that candidate's rows. Conversely a rule for the original experiment can rely on knowing the exact exterior of all other candidates. The assertion here is a sufficient condition without the consistency requirement, with a different observation experiment. It gives no general construction of either predictor.

[Group.lean](Group.lean) proves the secret-incidence bound after dropping the diagnostic, the bound for other members from their marginal counts and a weighted merge inequality for two losses on a common experiment. The trust-zero pinned Lean check with warnings fatal reports only `propext`, `Classical.choice` and `Quot.sound`. The transcript reductions, conditional coupling and applications to the graph family are hand proofs.

[check_group.py](check_group.py) uses five active red rows and groups of size three. It enumerates 840 orders, 4,720 first-row counts and 37,200 counts for marked sets of size one or two. A separate test lazily conditions four parity fields of eight bits. It compares 12 pairs of exact event histograms for a toy adaptive rule with two direct observations allowed per row, a diagnostic, and a post-setup test stopped at a first marked row or at a mark in the final transfer set. These are component tests, with no claim of independent review.

```sh
python3 -B programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-control-prediction/check_group.py
```
