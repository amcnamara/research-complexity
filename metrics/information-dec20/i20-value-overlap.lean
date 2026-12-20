import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

noncomputable section
namespace ValueOverlap

/-- All information quantities are in block units. Shift is the increase
in reference entropy when the observation word is split into letters.
Seed is the correlation charged by (5). Feedback and forward are the
two signed information differences in (8). -/
theorem twoExcesses (loss target base shift seed feedback forward b c : ℝ)
    (hTarget : target ≤ loss) (hBase : base + shift + seed ≤ loss)
    (hShift : 0 ≤ shift) (hSeed : 0 ≤ seed)
    (hBack : feedback ≤ b + seed + shift) (hOut : forward ≤ c) :
    max target (base + max (feedback - b) 0 + max (forward - c) 0) ≤ loss := by
  refine max_le hTarget ?_
  have hb : max (feedback - b) 0 ≤ shift + seed :=
    max_le (by linarith) (by linarith)
  rw [max_eq_right (sub_nonpos.mpr hOut)]
  linarith

/-- Conditional race success costs at most one bit beyond the excess
information. The two conclusions clear the denominators in (9), with
t the target-to-proposal likelihood ratio. -/
theorem raceCases (N t : ℝ) (hN : 0 < N) :
    (t ≤ N → N + t ≤ 2 * N) ∧ (N ≤ t → N * (N + t) ≤ 2 * t * N) := by
  constructor
  · intro h
    linarith
  · intro h
    nlinarith [mul_le_mul_of_nonneg_left h hN.le]

#print axioms twoExcesses
#print axioms raceCases
end ValueOverlap
