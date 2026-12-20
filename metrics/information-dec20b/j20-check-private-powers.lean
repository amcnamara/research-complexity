import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace PowersCheck

/-- Low modes are annihilated by the difference of the two kernels. -/
theorem low (j k : ℝ) (hk : 0 < k) :
    1 - (2*(1-j/(2*k)) - (1-j/k)) = 0 := by
  field_simp
  ring

/-- In the transition band the residual keeps its sign. -/
theorem middle (j k : ℝ) (hk : 0 < k) (hj : k ≤ j) (hu : j ≤ 2*k) :
    0 ≤ 1 - 2*(1-j/(2*k)) ∧ 1 - 2*(1-j/(2*k)) ≤ 1 := by
  have h1 : 1 / 2 ≤ j/(2*k) := (le_div_iff₀ (by linarith : 0 < 2*k)).mpr (by linarith)
  have h2 : j/(2*k) ≤ 1 := (div_le_iff₀ (by linarith : 0 < 2*k)).mpr (by linarith)
  constructor <;> linarith

/-- Given a sorted realized sample, one pair among the five independent
replicates dominates the squared median displacement pointwise. -/
theorem medianPair (t a b m d e : ℝ) (ha : a ≤ b) (hb : b ≤ m)
    (hd : m ≤ d) (he : d ≤ e) :
    (m-t)^2 ≤ |a-t| * |b-t| ∨ (m-t)^2 ≤ |d-t| * |e-t| := by
  rcases le_total m t with h|h
  · left
    rw [abs_of_nonpos (by linarith : a-t ≤ 0), abs_of_nonpos (by linarith : b-t ≤ 0)]
    rw [sq, ← neg_mul_neg (m-t) (m-t)]
    exact mul_le_mul (by linarith) (by linarith) (by linarith) (by linarith)
  · right
    rw [abs_of_nonneg (by linarith : 0 ≤ d-t), abs_of_nonneg (by linarith : 0 ≤ e-t), sq]
    exact mul_le_mul (by linarith) (by linarith) (by linarith) (by linarith)

#print axioms low
#print axioms middle
#print axioms medianPair
end PowersCheck
