import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace NegativeRows

/-- No power estimate at zero is needed for the comparison. -/
theorem loss (r : ℕ) (y : ℝ) (hy : 0 ≤ y) (h : y ≤ 1) :
    1 - y^r ≤ (r : ℝ) * (1-y) := by
  induction r with
  | zero => simp
  | succ r ih =>
    rw [pow_succ, Nat.cast_succ]
    have z := mul_nonneg (sub_nonneg.mpr (pow_le_one₀ hy h (n := r)))
      (sub_nonneg.mpr h)
    linarith

/-- H maximizes rank^r divided by row count. y is the residual
    rank ratio after deleting B, f is the deleted fraction, K the
    rank of H and b the local rank budget. -/
theorem sparse (r : ℕ) (y f K b : ℝ) (hf : 0 ≤ f)
    (hy : 0 ≤ y) (hy' : y ≤ 1) (hK : 0 ≤ K)
    (maximal : y^r ≤ 1-f) (subadd : K ≤ K*y + b) (R : ℝ) (half : R ≤ 2*K) :
    f * R ≤ 2 * r * b := by
  have loss' : f ≤ (r : ℝ) * (1-y) := by linarith [loss r y hy hy']
  have localRank : (1-y)*K ≤ b := by linarith
  calc
    f * R ≤ f * (2*K) := mul_le_mul_of_nonneg_left half hf
    _ = 2 * (f * K) := by ring
    _ ≤ 2 * ((r : ℝ) * (1-y) * K) := by
      linarith [mul_le_mul_of_nonneg_right loss' hK]
    _ = 2 * (r : ℝ) * ((1-y) * K) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left localRank (by positivity)

/-- One-hot controls can isolate one selected row. If the full reward
    is bounded by cap, even one conflict is strictly worse than zero. -/
theorem conflict (reward cap violations : ℤ)
    (hc : 0 ≤ cap) (hr : reward ≤ cap) (hv : 1 ≤ violations) :
    reward - (cap+1)*violations < 0 := by
  nlinarith [mul_nonneg (show 0 ≤ cap+1 by linarith) (sub_nonneg.mpr hv)]

/-- A valid local upper bound suffices. The row need not be tight. -/
theorem pad (support bound defect tol score : ℝ)
    (hs : support ≤ bound) (hd : defect ≤ tol) :
    0 ≤ bound + tol - (support + defect) ∧
    support + defect - score + (bound + tol - (support + defect)) =
      bound + tol - score := by
  constructor <;> linarith

#print axioms loss
#print axioms sparse
#print axioms conflict
#print axioms pad

end NegativeRows
