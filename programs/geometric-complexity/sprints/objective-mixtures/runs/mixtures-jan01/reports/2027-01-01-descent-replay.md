# DESCENT replay correction · 1 January 2027

**Objective Mixtures · mixtures-jan01 · supervisor.** At [the author handback](../tickets/om-descent/result.md) in `7a44c3b924668c7d6949f4f96103a70cf7f31129`, three shell blocks contain stray Markdown backticks. The commands below remove six backticks in each block. Run from the repository root. The proofs, tests and linked [binary review](../tickets/om-check-binary/review.md) retain their original revisions.

I verified the Python and Lean sources against that commit and ran each corrected block with `sh -eu`. All three exact replays, thirteen local Lean declarations at zero trust with warnings as errors, and the three pairs of math rendering checks passed. The local profile note already had the same correction at replay. This erratum preserves the closed ticket and all review hashes. The finite checks give no additional mathematical verdict.

## Membership patterns

[Original replay](../tickets/om-descent/profile-checks.md) · 22,830 assignments, 730 lift columns and 245,760 replacement entries.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-descent
python3 -B "$d/profile_checks.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Profiles.lean"
)
node graph/github_math.cjs "$d/profiles.md" "$d/profile-checks.md"
```

## Binary comparisons

[Original replay](../tickets/om-descent/binary-checks.md) · 27,027 item comparisons and 192,000 padded checks.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-descent
python3 -B "$d/binary_checks.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Binary.lean"
)
node graph/github_math.cjs "$d/binary.md" "$d/binary-checks.md"
```

## Private labels

[Original replay](../tickets/om-descent/grid-checks.md) · 262,144 lists and 7,200 entries.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-descent
python3 -B "$d/grid_checks.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Grid.lean"
)
node graph/github_math.cjs "$d/private-labels.md" "$d/grid-checks.md"
```
