import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Finite arithmetic used in the radius obstruction. -/
namespace FiniteDiameter

/-- Coordinate boxes control the contribution of any group imbalance. -/
theorem boxBound {D : Type} [Fintype D] (z v : D → ℝ) (R : ℝ)
    (hz : ∀ d, |z d| ≤ R) :
    -(∑ d, z d * v d) ≤ R * ∑ d, |v d| := by
  rw [← Finset.sum_neg_distrib, Finset.mul_sum]
  apply Finset.sum_le_sum
  intro d _
  calc
    -(z d * v d) ≤ |z d * v d| := neg_le_abs _
    _ = |z d| * |v d| := abs_mul _ _
    _ ≤ R * |v d| := mul_le_mul_of_nonneg_right (hz d) (abs_nonneg _)

/-- H i is group reward, b i the linear height on its lifted imbalance. -/
theorem balance {I D : Type} [Fintype I] [Fintype D] (H b : I → ℝ)
    (z v : I → D → ℝ) (R : ℝ)
    (hz : ∀ i d, |z i d| ≤ R)
    (support : ∀ i, H i ≤ b i - ∑ d, z i d * v i d)
    (total : ∑ i, b i = 0) :
    (∑ i, H i) ≤ R * ∑ i, ∑ d, |v i d| := by
  calc
    _ ≤ ∑ i, (b i + R * ∑ d, |v i d|) := by
      apply Finset.sum_le_sum
      intro i _
      have h := boxBound (z i) (v i) R (hz i)
      linarith [support i]
    _ = _ := by rw [Finset.sum_add_distrib, total, zero_add, Finset.mul_sum]

/-- A fourth row difference evaluated at a maximizing column.
    Hp, Hm, Hi are the three support heights; cp, cm are the
    evaluations of z+ and z- at the center; dp, dm are the two slopes. -/
theorem forcedSpread (L ε Hp Hm Hi cp cm dp dm : ℝ)
    (plus : Hp = cp + ε * dp) (minus : Hm = cm - ε * dm)
    (inP : 0 ≤ Hi + (Hp+Hm-Hi-L) - 2*cp)
    (inM : 0 ≤ Hi + (Hp+Hm-Hi-L) - 2*cm) :
    L ≤ ε * (dp-dm) := by
  linarith

/-- Nonnegative transport on the four rays for every point of the segment. -/
theorem four (p m i o : ℝ) (hp : 0 ≤ p) (hm : 0 ≤ m)
    (hi : 0 ≤ i) (ho : 0 ≤ o) (h : p+m = i+o) :
    ∃ a b c d : ℝ, 0 ≤ a ∧ 0 ≤ b ∧ 0 ≤ c ∧ 0 ≤ d ∧
      a+b=p ∧ c+d=m ∧ a+c=i ∧ b+d=o := by
  rcases le_total p i with hpi | hip
  · refine ⟨p, 0, i-p, o, hp, le_rfl, ?_, ho, ?_, ?_, ?_, ?_⟩ <;> linarith
  · refine ⟨i, p-i, 0, m, hi, ?_, le_rfl, hm, ?_, ?_, ?_, ?_⟩ <;> linarith

/-- Lift weights are positive through an unscaled first clipping switch. -/
theorem kink (mass slope ε : ℝ) (hm : 1 ≤ mass) (he : 0 < ε)
    (hs : 2 * ε * slope = mass) : 1 / (2*ε) ≤ slope := by
  have hp : 0 < 2 * ε := by linarith
  apply (div_le_iff₀ hp).mpr
  linarith

#print axioms boxBound
#print axioms balance
#print axioms forcedSpread
#print axioms four
#print axioms kink
end FiniteDiameter
