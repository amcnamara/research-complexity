import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring

namespace DenseMixtures

/-- Two nonnegative factor columns vanish coordinatewise wherever one
sampled row is positive and both table entries vanish. -/
theorem vanish {ι : Type*} (s : Finset ι) (u v : ι → ℝ)
    (hu : ∀ i ∈ s, 0 ≤ u i) (hv : ∀ i ∈ s, 0 ≤ v i)
    (hz : (∑ i ∈ s, u i * v i) = 0)
    (i : ι) (hi : i ∈ s) (hp : 0 < u i) : v i = 0 := by
  have h := Finset.single_le_sum
    (f := fun j => u j * v j) (fun j hj => mul_nonneg (hu j hj) (hv j hj)) hi
  rw [hz] at h
  apply le_antisymm _ (hv i hi)
  exact le_of_mul_le_mul_left (by simpa using h : u i * v i ≤ u i * 0) hp

/-- No differentiability. Paired differences at two sampled weights
annihilate a common deficit for each pair of columns. -/
theorem mixed {ι : Type*} (s : Finset ι) (f g v w : ι → ℝ)
    (x y dx dy z t : ℝ)
    (fv : (∑ i ∈ s, f i * v i) = x + z)
    (fw : (∑ i ∈ s, f i * w i) = x + dx + z)
    (gv : (∑ i ∈ s, g i * v i) = y + t)
    (gw : (∑ i ∈ s, g i * w i) = y + dy + t) :
    (∑ i ∈ s, (g i - f i) * (w i - v i)) = dy - dx := by
  simp only [sub_mul, mul_sub, Finset.sum_sub_distrib]
  rw [gw, gv, fw, fv]
  ring

#print axioms vanish
#print axioms mixed

end DenseMixtures
