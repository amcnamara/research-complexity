import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CanonicalGroups

/-- After subtracting a threshold, changing from the selected top set
    to any other set costs two nonnegative orientation terms. -/
theorem oriented (x t : ℝ) (a b : ℝ)
    (ha : a = 0 ∨ a = 1)
    (hi : a = 1 → t ≤ x) (lo : a = 0 → x ≤ t) :
    (a-b)*(x-t) = (1-b)*max (x-t) 0 + b*max (t-x) 0 := by
  rcases ha with rfl | rfl
  · have h := lo rfl
    rw [max_eq_right (by linarith : x-t ≤ 0), max_eq_left (by linarith : 0 ≤ t-x)]
    ring
  · have h := hi rfl
    rw [max_eq_left (by linarith : 0 ≤ x-t), max_eq_right (by linarith : t-x ≤ 0)]
    ring

/-- The threshold contribution cancels for two sets of the same size. -/
theorem offset {ι : Type*} (I : Finset ι) (a b x : ι → ℝ) (t : ℝ)
    (h : ∑ i ∈ I, a i = ∑ i ∈ I, b i) :
    ∑ i ∈ I, (a i - b i)*(x i-t) =
        ∑ i ∈ I, a i*x i - ∑ i ∈ I, b i*x i := by
  simp only [mul_sub, sub_mul, Finset.sum_sub_distrib, ← Finset.sum_mul, h]
  ring

/-- One shared payment. R is the upper reading on the required word,
    d the magnitude at the defect, and g the change of top sets. -/
theorem charge (H e R d g : ℝ) (hd : 0 < d) (hr : 0 ≤ R) (hg : 0 ≤ g) :
    0 ≤ (R+g)/d ∧ H - e*((R+d+g)/d) + e*((R+g)/d) = H-e := by
  constructor
  · exact div_nonneg (add_nonneg hr hg) hd.le
  · have h : (R+d+g)/d = (R+g)/d + 1 := by
      calc
        _ = ((R+g)+d)/d := by congr 1; ring
        _ = _ := by rw [add_div, div_self hd.ne']
    rw [h]
    ring

#print axioms oriented
#print axioms offset
#print axioms charge
end CanonicalGroups
