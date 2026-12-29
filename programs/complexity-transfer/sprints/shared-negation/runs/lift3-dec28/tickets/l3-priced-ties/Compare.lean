import Mathlib.Tactic

namespace LiftThree.Guard.Compare

/-- A full-information oracle can be replaced in opposite directions
    even though it need not behave monotonically within the band. -/
theorem replaceQuery (k d u v a b i w : ℤ) (hA : a ≤ b)
    (paid : v-u ≤ d-w) : i ≤ k-u+a → i+w ≤ k+d-v+b := by
  omega

/-- There is no width-g shift even with no omissions. -/
theorem firstFailure (g : ℕ) : ¬ (0 : ℤ) ≤ (g : ℤ)-1-g := by
  omega

/-- Conditional errors from the two signs are charged against their own
    comparison distributions. -/
theorem twoSigns (u v x y p q s t r : ℝ)
    (lower : u ≤ x) (upper : y ≤ v)
    (errL : |x-p| ≤ s) (errR : |y-q| ≤ t)
    (order : p-q ≤ r) : u-v ≤ r+s+t := by
  have h := abs_le.mp errL
  have h' := abs_le.mp errR
  linarith

/-- Reattach a common exterior count with different masses at equality.
    Both tail comparisons matter. -/
theorem tie (p q a b x y err : ℝ)
    (ha : 0 ≤ a) (hy : 0 ≤ y) (hy' : y ≤ 1)
    (gap : x ≤ y + err) (openTail : p ≤ q)
    (closedTail : p+a ≤ q+b) :
    p - q + a*x - b*y ≤ a*err := by
  have e := mul_le_mul_of_nonneg_left gap ha
  have u := mul_le_mul_of_nonneg_right openTail (sub_nonneg.mpr hy')
  have v := mul_le_mul_of_nonneg_right closedTail hy
  linarith

/-- Transfer of an absolute discrepancy bound through a signed sum. -/
theorem terms {ι : Type} (I : Finset ι) (z c : ι → ℂ) (e : ℝ)
    (bound : ∀ i ∈ I, ‖z i‖ ≤ e) :
    ‖∑ i ∈ I, c i * z i‖ ≤ (∑ i ∈ I, ‖c i‖) * e := by
  apply (norm_sum_le _ _).trans
  rw [Finset.sum_mul]
  apply Finset.sum_le_sum
  intro i hi
  rw [norm_mul]
  exact mul_le_mul_of_nonneg_left (bound i hi) (norm_nonneg _)

#print axioms replaceQuery
#print axioms firstFailure
#print axioms twoSigns
#print axioms tie
#print axioms terms

end LiftThree.Guard.Compare
