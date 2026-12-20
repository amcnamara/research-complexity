import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace EarlyHeader

/-- For one strategy table, x and y are event submasses by header under
the resampled and independent experiments. -/
theorem transfer {ι : Type} [Fintype ι] (p x y : ι → ℝ)
    (hx : ∀ i, 0 ≤ x i) (h : ∀ i, x i ≤ p i)
    (hy : ∀ i, p i * x i ≤ y i) :
    (∑ i, x i)^2 ≤ (Fintype.card ι : ℝ) * ∑ i, y i := by
  let L : ℝ := Fintype.card ι
  let a := ∑ i, x i
  have hL : 0 ≤ L := Nat.cast_nonneg _
  have ht : ∀ i, 2*a*L*x i ≤ L^2*y i + a^2 := by
    intro i
    have hsq : x i * x i ≤ y i :=
      (mul_le_mul_of_nonneg_right (h i) (hx i)).trans (hy i)
    nlinarith only [sq_nonneg (L*x i-a), mul_le_mul_of_nonneg_left hsq (sq_nonneg L)]
  have hc := Finset.sum_le_sum (s := Finset.univ) (fun i _ => ht i)
  rw [← Finset.mul_sum, Finset.sum_add_distrib, ← Finset.mul_sum,
    Finset.sum_const, Finset.card_univ, nsmul_eq_mul] at hc
  change 2*a*L*a ≤ L^2*(∑ i, y i) + L*a^2 at hc
  rcases hL.eq_or_lt with h0 | hpos
  · have hc0 : Fintype.card ι = 0 := by unfold L at h0; exact_mod_cast h0.symm
    letI := Fintype.card_eq_zero_iff.mp hc0
    simp
  · apply le_of_mul_le_mul_left _ hpos
    change L*a^2 ≤ L*(L*∑ i, y i)
    linarith only [hc]

/-- Extra dependence of the independent mark with the correlated type. -/
theorem covariance (a g d : ℝ) (ha : a < g) (hd : d < 1) :
    (a+g*d)/2 < ((a+g)/2)*((1+d)/2) := by
  nlinarith [mul_pos (sub_pos.mpr ha) (sub_pos.mpr hd)]

theorem independent (a g : ℝ) (ha : 0 ≤ a) (hg : 1/25 < g) :
    1/2 + (1/100)/((a+g)/2) < 1 := by
  have h : 0 < (a+g)/2 := by linarith
  rw [← lt_sub_iff_add_lt', div_lt_iff₀ h]
  linarith

#print axioms transfer
#print axioms covariance
#print axioms independent
end EarlyHeader
