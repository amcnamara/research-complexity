import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PilotReview

/-- At a repeated site, bound two slices by their Euclidean norms and
the other factors together by their uniform bound. -/
theorem repeated {ι : Type*} (s : Finset ι) (x y z : ι → ℝ) (e : ℝ)
    (hx : ∀ i, 0 ≤ x i) (hy : ∀ i, 0 ≤ y i)
    (hz : ∀ i, z i ≤ e) (he : 0 ≤ e) :
    ∑ i ∈ s, z i * (x i * y i) ≤
      e * (Real.sqrt (∑ i ∈ s, x i ^ 2) * Real.sqrt (∑ i ∈ s, y i ^ 2)) := by
  refine le_trans ?_ (mul_le_mul_of_nonneg_left
    (Real.sum_mul_le_sqrt_mul_sqrt s x y) he)
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum fun i _ =>
    mul_le_mul_of_nonneg_right (hz i) (mul_nonneg (hx i) (hy i))

/-- Each clipped twin product costs at most a single lost mass. -/
theorem tail (m u v : ℝ) (hu : u ≤ m) (hv : 0 ≤ v) (hm : m ≤ 1) :
    (u-m)*(v-m) ≤ m-u := by
  linarith [mul_le_mul_of_nonneg_left
    (show m-v ≤ 1 by linarith) (sub_nonneg.mpr hu)]

/-- Fiber replacement for an arbitrary normalized law, including a
zero old mass or zero new mass. -/
theorem fiber {ι : Type*} (s : Finset ι) (p : ι → ℝ) (a b : ℝ)
    (hp : ∀ i, 0 ≤ p i) (hone : ∑ i ∈ s, p i = 1) :
    ∑ i ∈ s, |a*p i-b*p i| = |a-b| := by
  simp_rw [← sub_mul, abs_mul, abs_of_nonneg (hp _)]
  rw [← Finset.mul_sum, hone, mul_one]

#print axioms repeated
#print axioms tail
#print axioms fiber
end PilotReview
