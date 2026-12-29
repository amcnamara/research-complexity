# A tight result for a unique other endpoint

**Candidate.** Keep the [whole-map split and explicit input convention](checkpoints.md#application-to-actual-maps). Let $q$ be the number of genuine sinks in the mutual graph, including the end of the source path. With arbitrary local computation and no randomness, a deterministic binary protocol uses at most

```math
 O\!\left(\min\{N,\ q\,m(1+\log\log(m+2))\}\right) \qquad (5)
```

bits on each valid-source input at locality two. Both parties learn the colour of an actual nonzero endpoint. In particular (5) does not charge for recognizing the promise or require a specific answer on any mixed description. The protocol need not know $q$. The same asymptotic upper bound holds at every fixed locality cap with constants depending on the cap.

**Consequence.** On the full subpromise with exactly one other endpoint the cost at cap two is $`\Theta(m\log\log m)`$, equivalently $`\Theta(N\log\log N/\log N)`$. Use (5) for the upper bound and the [earlier construction](https://github.com/amcnamara/research-complexity/blob/2ae9842a531e56af553fc5d07ea7a5e00553e07f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-private-wiring/wiring.md) on the single-change subpromise for the lower bound. The latter uses exactly one nonzero endpoint per lower-test pair. The upper bound allows every cycle and isolated vertex. More generally, a family with uniformly $`q=o(\log m/\log\log m)`$ cannot have worst cost linear in printed length. The number of nonzero endpoints is $`2q-1`$, since each finite nontrivial path has one source and one sink and one source is excluded.

## A test which certifies another starting point

Call the first hitting time of $s$ under $P$ the height of a vertex, when finite. In particular $s$ has height zero. A starting point $u$ is public, has finite height $h$, and is either $s$ or has a genuine incoming edge. Initially use $s$.

Alice writes $`x_i=S^i(u)`$ for $`0\le i\le p=2^m`$. Let $t$ be the number of initial true edges from $u$. On each true step from a finite-height point of this path the height increases by one. Indeed $P$ maps the head to the tail, and the head cannot be $s$ by source validity. Thus $`t\lt p`$ by distinct heights. Vertex $`x_t`$ is a genuine nonzero sink, including when $`t=0`$ at a later starting point. Its height is $`h+t`$.

Accept index zero, reject sentinel $`p+1`$, and at real $`i\ge1`$ test **both** conditions

```math
 \begin{aligned}
 &P^i(x_i)=u,\quad P^k(x_i)\ne u\quad(0\le k\lt i),\\[0pt]
 &P(x_i)=x_{i-1}.
 \end{aligned}
```

Alice sends the index and the two vertex names. Bob returns one bit. Every $`i\le t`$ passes, and then Bob reconstructs the exact prefix from $`x_i`$ by iterating $P$ backwards along it. At a later passing index the prefix can be wrong. Still $`x_i`$ has a genuine incoming edge by the second test and the successor definition. It has height $`h+i`$ by the first test. To see the latter when $`u\ne s`$, an earlier visit to $s$ would trap the predecessor orbit there before reaching $u$. When $`u=s`$ the test itself excludes earlier arrival.

In particular a later passing index starts a genuine path suffix ending in a sink of height **strictly greater** than $`h+t`$. A return to an earlier vertex at the wrong time cannot pass. A cycle cannot produce a passing vertex either. With only one sink this proves that the test is positive **exactly** through $t$. The extra incoming-edge check is important because a reverse history alone can visit isolated vertices.

## The protocol for any number of paths

At each new starting point use the full public catalogue of legal successor descriptions and the [conditional prefix dictionary](checkpoints.md#choosing-positions-without-sending-a-list) with $`a=N/2`$ and $`b=m`$. Build the words starting at the current $u$. All ranks and prefix counts are relative to this start. The initial position and sentinel bracket one positive and one negative test.

1. Send $`L-1`$ and binary search the checkpoint list by ordinal. Keep a positive left and negative right answer regardless of the intervening answers. Finish with **consecutive** checkpoints $`i,j`$ with those respective answers. Every actual position through $t$ tests positive, so $`j\gt t`$.
2. Try the [rank and verification procedure](checkpoints.md#application-to-actual-maps) relative to $u$. Send $`i,j,x_i`$, the rank of the extension through $`j-1`$ and $`x_j`$ if real. Bob takes his predecessor history from $`x_i`$ back to $u$ as the proposed prefix. A zero prefix count or invalid rank fails the trial. Otherwise he appends the decoded extension and any real final symbol, and proposes the tail of the first failed edge with tail index $`k\ge i`$. A missing proposal is encoded by zero. Check actual incidence at the proposed nonzero vertex using the two map values and two mutuality bits. On success both parties output its colour.
3. If $`i\le t`$, the prefix used in step 2 is exact and $`i\le t\lt j`$. The trial must then succeed at $`x_t`$. Hence after failure $`i\gt t`$ and the passing left checkpoint supplies a new public starting point $`x_i`$. Restart there.

Charge each round to its true sink $`x_t`$ **whether or not the protocol found that sink**. The next starting point has height greater than the charged sink and its own true sink is at least that high. No charge repeats. The number of rounds is at most $q$. In fact it is at most the number of distinct finite sink heights on the successor orbit of $s$. This excludes unrelated padded paths from the charge.

Put $`u_0=\lceil\log_2(p+2)\rceil`$ for a position width and $`c=\lceil\log_2(1+\lfloor a/b\rfloor)\rceil`$. A round costs at most

```math
 c+c(u_0+2m+1)+2u_0+5m+b+2.
```

The last term group includes the trial and actual endpoint verification. All operations, including the next start, are known from the transcript. Local work can be exponential as in [the dictionary accounting](checkpoints.md#finding-a-trial-with-few-false-returns). If communication reaches $`N/2`$, one may stop and send Alice's whole description plus Bob's one output bit for a total at most $`N+1`$. This preserves (5) and bounds even off-promise computation in the communication model. There is no implication for efficient centralized time.

## A genuine restart at locality two

Use vertices $`(c,a,b,d)`$, colour $c$, always outputting zero in that coordinate. For two possible successors and a predecessor take

```math
 S=(0,1,a,b),\qquad \widetilde S=(0,1,a,0),\qquad P=(0,d,a\land b,0).
```

In integer notation with the colour bit most significant, the actual pair $`S,P`$ has edges $`0\to4`$ and $`6\to7`$ only. Its nonzero endpoints are all blue. For illustration take just these two successors as the public catalogue with a one-bit budget per dictionary extension. Alice's proposed path starts $`0,4,6,7,7`$. The only drop is at three, so the checkpoints are $`0,3,17`$. The reverse chain from seven runs through six and two to zero in three steps. The last incoming edge passes, yet the reversed prefix is absent from the catalogue. A trial fails and the restart at seven succeeds immediately. This tests the restart logic. It makes no lower-bound claim about a different protocol or a larger catalogue.

## Verification

* [Restarts.lean](Restarts.lean) proves existence of a first failed edge on a finite type, exact reverse decoding up to it, validity of any passing starting point, the exact test for a single sink, and the distinct-sink bound on every trace with a late passing index after each failed round. The projection from the charged transcript to these hypotheses, dictionary sizing, and message accounting are proved by hand. All nine `#print axioms` reports use at most `propext`, `Classical.choice` and `Quot.sound`.
* [restart.py](restart.py) uses the public count routines from [orbit.py](orbit.py). Run `python3 -B restart.py`. At each of three budgets it checks all 3,072 valid-source pairs on four vertices, the exact test on every one-sink pair, and the verified reply on all cases. Two further samples of 16,384 pairs each use eight vertices with general tables. Five trials in the second sample required a second round. The explicit locality-two example is checked separately.

Replay the formal lemmas from the checkout root with the pinned Lean 4.19.0 and the existing sibling Mathlib build.

```sh
work="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-interaction-gap"
(
  set -e
  export PATH="$HOME/.elan/bin:$PATH"
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH |
    tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  lean -t 0 -j 2 -DwarningAsError=true --root="$work" "$work/Restarts.lean"
)
```
