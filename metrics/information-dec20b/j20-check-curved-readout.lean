import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CheckCurved

theorem resetGap (δ t : ℝ) (h : δ ≤ 1 / 128) (ht : t^2 ≤ 1 / 64) :
    δ + 2*t < 1 / 2 := by
  have hu : t ≤ 1 / 8 := by
    by_contra! h1
    nlinarith [sq_nonneg (t-1/8)]
  linarith

theorem productOverlap (a b c : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (ha' : a ≤ c) (hb' : b ≤ c) :
    0 ≤ a*b ∧ a*b ≤ c^2 := by
  exact ⟨mul_nonneg ha hb,
    (mul_le_mul ha' hb' hb (ha.trans ha')).trans (by rw [sq])⟩

-- Sector types 0=E, 1=G, 2=complement.
theorem kernelCoefficients (i j : Fin 3) :
    ((i = 0 ∨ j = 1) ∧ (i = 1 ∨ j = 0)) ↔
      ((i = 0 ∧ j = 0) ∨ (i = 1 ∧ j = 1)) := by
  revert i j
  decide

theorem boundaryRank (r : ℕ) (h : r ≤ 2^25) : 4*r ≤ 2^27 := by
  exact (Nat.mul_le_mul_left 4 h).trans (by decide)

#print axioms resetGap
#print axioms productOverlap
#print axioms kernelCoefficients
#print axioms boundaryRank
end CheckCurved
