import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ShiftReview

def clip (T a : ℝ) : ℝ := min T (max (-T) a)

theorem incr (T a b : ℝ) (hab : a ≤ b) :
    0 ≤ clip T b - clip T a ∧ clip T b - clip T a ≤ b - a := by
  unfold clip
  constructor
  · exact sub_nonneg.mpr (min_le_min le_rfl (max_le_max le_rfl hab))
  · rcases le_total T (max (-T) a) with h | h
    · rw [min_eq_left h]
      linarith [min_le_left T (max (-T) b)]
    · rw [min_eq_right h]
      have upper := min_le_right T (max (-T) b)
      rcases le_total (-T) b with h' | h'
      · rw [max_eq_right h'] at upper ⊢
        linarith [le_max_right (-T) a]
      · rw [max_eq_left h'] at upper ⊢
        linarith [le_max_left (-T) a]

/-- Changing a bounded log ratio after clipping has an error only outside the
central interval. There is no hypothesis on the mean of the initial log. -/
theorem tail (T a v L : ℝ) (hv : |v| ≤ L) :
    |clip T (a+v) - clip T a - v| ≤ if |a| ≤ T-L then 0 else L := by
  obtain ⟨vlo, vhi⟩ := abs_le.mp hv
  split
  next h =>
    obtain ⟨alo, ahi⟩ := abs_le.mp h
    have ca : clip T a = a := by
      unfold clip
      rw [max_eq_right (by linarith : -T ≤ a), min_eq_right (by linarith : a ≤ T)]
    have cb : clip T (a+v) = a+v := by
      unfold clip
      rw [max_eq_right (by linarith : -T ≤ a+v), min_eq_right (by linarith : a+v ≤ T)]
    rw [ca, cb, abs_le]
    constructor <;> linarith
  next =>
    rw [abs_le]
    rcases le_total a (a+v) with h | h
    · obtain ⟨lo, hi⟩ := incr T _ _ h
      constructor <;> linarith
    · obtain ⟨lo, hi⟩ := incr T _ _ h
      constructor <;> linarith

#print axioms tail
end ShiftReview
