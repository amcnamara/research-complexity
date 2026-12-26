import Std

/- A pivot is the first uncovered position at one step of the greedy cover.
   After deleting short-only positions, x 1 through x t are the good pivots,
   with sentinels x 0 = 0 and x (t+1) = G+1. Coordinates are one-based. -/

namespace BandProfile

theorem span {t G d : Nat} (x : Nat → Nat)
    (privateBand : ∀ i, i < t → ∃ a b, x i < a ∧ a ≤ x (i+1) ∧
      x (i+1) ≤ b ∧ b < x (i+2) ∧ a + d ≤ b + 1)
    (bound : ∀ i, i ≤ t+1 → x i ≤ G+1)
    (z j : Nat) (room : z + 2*j ≤ t+1) :
    x z + j * (d+1) ≤ G+1 := by
  have advance : x z + j * (d+1) ≤ x (z+2*j) := by
    induction j with
    | zero => simp
    | succ j ih =>
      obtain ⟨a, b, left, _, _, right, width⟩ := privateBand (z+2*j) (by omega)
      specialize ih (by omega)
      rw [Nat.succ_mul, show z + 2*(j+1) = z+2*j+2 by omega]
      omega
  exact Nat.le_trans advance (bound _ room)

/-- The good pivots contribute at most two per full (d+1)-block,
    plus one precisely when the remainder can fit a full d-band. -/
theorem goodPivots {t G d : Nat} (x : Nat → Nat)
    (privateBand : ∀ i, i < t → ∃ a b, x i < a ∧ a ≤ x (i+1) ∧
      x (i+1) ≤ b ∧ b < x (i+2) ∧ a + d ≤ b + 1)
    (one : 1 ≤ x 1) (bound : ∀ i, i ≤ t+1 → x i ≤ G+1) :
    t ≤ 2 * (G / (d+1)) + if G % (d+1) = d then 1 else 0 := by
  let h := G / (d+1)
  have decomp : h * (d+1) + G % (d+1) = G := by
    rw [Nat.mul_comm]
    exact Nat.div_add_mod G (d+1)
  have rem : G % (d+1) < d+1 := Nat.mod_lt G (Nat.succ_pos d)
  have even : t < 2*h + 2 := by
    apply Classical.byContradiction
    intro bad
    have h1 := span x privateBand bound 1 (h+1) (by omega)
    rw [Nat.succ_mul] at h1
    omega
  split
  · omega
  · apply Classical.byContradiction
    intro bad
    have h0 := span x privateBand bound 0 (h+1) (by omega)
    rw [Nat.succ_mul] at h0
    omega

/-- Folding a padded list of unary cuts, then recovering both halves.
    The only new negation in this step tests whether j is below h. -/
theorem foldStep {j h i : Nat} (small : j < 2*h) (slot : i < h) :
    let r := if j < h then j else j - h
    r < h ∧
    (i ≤ r ↔ h+i ≤ j ∨ (j < h ∧ i ≤ j)) ∧
    (j < i ↔ j < h ∧ r < i) ∧
    (j < h+i ↔ j < h ∨ r < i) := by
  dsimp only
  split <;> omega

#print axioms goodPivots
#print axioms foldStep

end BandProfile
