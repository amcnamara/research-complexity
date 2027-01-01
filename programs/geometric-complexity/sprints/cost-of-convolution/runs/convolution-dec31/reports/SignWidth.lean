import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Price-wise transfer after the two normalized domain comparisons. -/
namespace SignWidth

theorem width_pair (r s q t a b : ℝ)
    (ha : r - q ≤ a) (hb : s - t ≤ b) :
    r+s ≤ (q+t) + a + b := by linarith

theorem same_sample (r q r' q' w : ℝ)
    (hneg : r-q ≤ w-1+1/4) (hpos : w-1/4 ≤ r'-q')
    (hr : r' ≤ r+1/8) (hq : q ≤ q'+1/8) : False := by linarith

theorem binary_margin (u v : ℝ)
    (hu : u=0 ∨ u=1) (hv : v=0 ∨ v=1) :
    (2*u-1)*v = u - |u-v| := by
  rcases hu with rfl|rfl <;> rcases hv with rfl|rfl <;> norm_num

#print axioms width_pair
#print axioms same_sample
#print axioms binary_margin
end SignWidth
