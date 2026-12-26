import Std

/- The arithmetic forcing a constant box from a short diagonal chain.
   A point y is in the box if all its count coordinates lie between
   the corresponding two ends. No rank symmetry inside the gap g. -/
namespace SeedBoxes

variable {I X : Type}

theorem constantBox (rank : X → Nat) (count : X → I → Nat)
    (g : Nat) (ordered : ∀ x y, (∀ i, count x i + g ≤ count y i) → rank x ≤ rank y)
    (chain : Nat → X) (start : I → Nat)
    (t d : Nat)
    (atLow : ∀ i, count (chain t) i = start i + t)
    (atHigh : ∀ i, count (chain (t + (2*g+d))) i = start i + (t + (2*g+d)))
    (equal : rank (chain t) = rank (chain (t + (2*g+d))))
    (y : X)
    (inside : ∀ i, start i + t + g ≤ count y i ∧ count y i ≤ start i + t + g + d) :
    rank y = rank (chain t) := by
  have le := ordered (chain t) y (by
    intro i
    rw [atLow]
    exact (inside i).1)
  have ge := ordered y (chain (t + (2*g+d))) (by
    intro i
    rw [atHigh]
    have h := (inside i).2
    omega)
  omega

/-- With no surviving flat interval spanning step, the range cannot
    cover total + 1 diagonal points if total ≥ (u+1)*step. -/
theorem diagonalBound (r : Nat → Nat) (total u step : Nat)
    (cap : ∀ i, i ≤ total → r i ≤ u)
    (jump : ∀ i, i + step ≤ total → r i < r (i + step)) :
    total < (u+1) * step := by
  have grow : ∀ j, j * step ≤ total → j ≤ r (j * step) := by
    intro j
    induction j with
    | zero => intro _; exact Nat.zero_le _
    | succ j ih =>
      rw [Nat.succ_mul]
      intro le
      have h := ih (by omega)
      have inc := jump (j * step) le
      omega
  apply Nat.lt_of_not_ge
  intro bad
  have h := grow (u+1) bad
  have h' := cap _ bad
  omega

#print axioms constantBox
#print axioms diagonalBound
end SeedBoxes
