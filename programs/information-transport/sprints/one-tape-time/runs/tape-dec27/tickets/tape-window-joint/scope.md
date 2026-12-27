# Which use of soundness changes the answer?

**Windows · candidate.** The [joint price](joint.md) is a statement about how much can be inferred from one full catalogue bound, with sharpness witnessed even on [a deterministic sparse family](examples.md). The [timed sweeps](closure.md) bound a stronger relaxation that has all selected paths and tests local tape compatibility against one reference. The two arguments have different hypotheses. No time lower bound on a specific circuit language follows.

## A separation by the permitted recombinations

Consider the change that produced the odd word in the four-bit test. Keep timed ports, all work reads and writes, input symbols and the ordinary one-tape and head rules. Drop the requirement to match a common reference at switches. Demand soundness on **every** path assembled by taking any observed transition at each time and checking the adjacent ports and successive cell uses, with the correct initial blank, one consistent input and final acceptance. One may keep restricting all pieces to the supplied paths. This is weaker than requiring soundness on every branch of the transition relation.

This change rules out the universal fast construction, independently of how short the average message for the *observed* records is. In fact for $`h=\lfloor\sqrt N\rfloor`$, almost every catalogue of $`2^h`$ words of length $N$ has no such evidence of common duration at most $`L=\lfloor 2^{h/3}\rfloor`$ for machines with at most $N$ states. Here “almost every” refers to uniform choice of a subset of that size as $N$ tends to infinity.

To see this, record the **set** of observed transitions at each time, ignoring multiplicity and donor identity. Include pre- and post-ports, scanned and written work symbols, and the two motions. There are at most $`L+1`$ times, $`L+1`$ possible pre-step work positions, $`N+1`$ cursor positions, and at most $`N^2`$ pairs of states after renaming. Positions after a transition are determined by the motions. All remaining fields have constant range. Store a bit for each possible entry and include the duration, start state and accepting labels. The description uses

```math
O\big(N^2(N+1)(L+1)^2\big)
   =o\big(2^h(N-h)\big)
```

bits. It specifies a unique catalogue if the requirement holds. Every supplied path is compatible. Conversely every compatible sequence has a contributing donor for each step, and the demanded soundness includes exactly that assembly. The description does not need the original transition table. The number of catalogues is at least

```math
\binom{2^N}{2^h}\ge (2^{N-h})^{2^h}
```

by multiplying the successive ratios in the binomial coefficient. Thus the fraction described tends to zero. In the common-reference relaxation, the timed construction works for **all** the same catalogues in $`O(N^{3/2}/\log N)`$ steps with constant control.

This comparison uses the support of unobserved combinations of locally observed transitions. One can view a compatible assignment of seam values as fixing an independent choice set at each step. Its whole vector of seam values may never occur in the original sample, so a joint code for the observed vectors need assign it no mass. This is precisely where the inference from the observed distribution ends. The counting argument identifies no explicit hard target. In particular circuit catalogues have short descriptions by their conventions and size parameters. The description count supplies no missing lower bound there.

## Comparison and limits

* [The previous numerical ceiling](../tape-window/ceiling.md) at `be8904f75b59f21cf2090cd195ea8581ce76433e` has fixed fractional charges for changing ownership. The present path relaxation removes the positive price floor entirely, uses actual contents and allows iteration, but restricts the use of soundness as specified. It considers discrete replay. The prior fractional test continues to have its own scope.
* [The motion criterion](../tape-reuse/motion.md) at `597c14ed1efc2016ca3a85d33b982768adb7ea3b` uses a restriction on the mass of a box and matching of a whole record. The present correction treats local availability separately from global decoding. A theorem forcing small boxes on a particular machine is extra information beyond a catalogue debit.
* The [December source comparison](../tape-window/comparison.md) at `be8904f75b59f21cf2090cd195ea8581ce76433e` records the exact versions. The adaptive v1.0.2 source already compares the conventions of both papers. The simultaneous local replay and its separate prices are prior work. The [research note, exclusions 1 and 2](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/RESEARCH_NOTE.md) gives the entropy limitation on local uniformity and an actual guessed description with verification. That control applies even if we choose one path per word. Requiring all accepting paths to be sound leaves the guessed verifier available but excludes the faster unsound relation in our construction.
* Classical splicing under equality of a crossing sequence already allows rejoining two computations. See [Pighizzini, page 5](https://arxiv.org/pdf/0905.1271#page=5) and [Jeandel, §3.3](https://arxiv.org/pdf/1302.1170#page=8). There the input configuration is on the same tape. Timing and a separate paused input symbol enter explicitly here. The total correlation references and the exact limits of the Lean checks appear with the corresponding proofs. The argument by counting descriptions above is elementary and has no formal verification.

I used the shared program and historical search, including semantic searches on correlation, entropy coding and synchronized crossing sequences. The local historical vectors were stale. I also checked the academic index and primary sources. With S2AG CS dated 10 November 2026, Crossref to arXiv from July 2026 and arXiv metadata through 25 December, citation lookups for Watanabe's DOI and Ver Steeg and Galstyan's `arXiv:1406.1222` gave 357 and 44 S2AG citing records, respectively. The index gave 12 for Pighizzini and 10 for Jeandel, matching the preprints and journal or proceedings DOIs `10.25596/jalc-2009-107` and `10.4230/LIPIcs.STACS.2014.421`. Outgoing references were missing for these lookups. Coverage of the December preprints and alternate editions remains incomplete as detailed in the [prior search record](../tape-window/calibration.md). I have no independent check or claim of priority for the new application, timed construction or separation.

**Next decision.** A distinct test would force a compatible combination outside the observed joint support on a named sparse family with a short description, using only a shared deterministic transition function and charged one-tape resources. It must survive a free transition table as a negative control and explain where guessing fails. A smaller average description of the observed ports alone does not supply that step.
