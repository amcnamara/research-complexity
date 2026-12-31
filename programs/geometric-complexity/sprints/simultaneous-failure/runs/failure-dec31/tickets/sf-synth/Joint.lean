import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! Charge the opposite list using the slack at one retained point.
All right coefficients are for the same left array. -/
namespace JointRestriction
variable {W I : Type} [Fintype W] [Fintype I]

/-- The adjustment is incident only at the chosen basepoint. Negative entries
of F are confined to rows with a bounded target deficit. -/
theorem across (F a H : W → ℝ) (M base cross opposite : ℝ)
    (hM : 0 ≤ M) (incident : ∀ w, a w = 0 ∨ H w = 0)
    (nonneg : ∀ w, 0 ≤ H w)
    (small : ∀ w, F w < 0 → H w ≤ M)
    (charge : ∑ w, max 0 (-F w) ≤ 1000 * base)
    (difference : cross - opposite = ∑ w, (F w + a w) * H w) :
    opposite ≤ cross + M * (1000 * base) := by
  have point : ∀ w, -((F w + a w) * H w) ≤ M * max 0 (-F w) := by
    intro w
    rw [add_mul, mul_eq_zero.mpr (incident w), add_zero]
    by_cases h : F w < 0
    · rw [max_eq_right (neg_nonneg.mpr h.le), ← neg_mul, mul_comm M]
      exact mul_le_mul_of_nonneg_left (small w h) (neg_nonneg.mpr h.le)
    · exact (neg_nonpos.mpr (mul_nonneg (le_of_not_gt h) (nonneg w))).trans
        (mul_nonneg hM (le_max_left _ _))
  have hb := Finset.sum_le_sum (s := Finset.univ) (fun w _ => point w)
  rw [Finset.sum_neg_distrib, ← Finset.mul_sum, ← difference] at hb
  linarith [hb.trans (mul_le_mul_of_nonneg_left charge hM)]

/-- The common upper bound can be the sum of nonnegative payments on all
retained generators. Summing this linear bound permits different basepoints. -/
theorem uniform (M base cross opposite total : ℝ)
    (hM : 0 ≤ M) (hb : base ≤ total) (hc : cross ≤ total)
    (ho : opposite ≤ cross + M * (1000 * base)) :
    opposite ≤ (1 + 1000 * M) * total := by
  linarith [mul_le_mul_of_nonneg_left hb hM]

/-- A coefficient positive at one coordinate and a nonnegative right column
with zero total pairing force a zero entry of that column. -/
theorem vanish (v z : I → ℝ) (hv : ∀ i, 0 ≤ v i) (hz : ∀ i, 0 ≤ z i)
    (zero : ∑ i, v i * z i ≤ 0) (i : I) (hi : 0 < v i) : z i = 0 := by
  by_contra hn
  have pos := mul_pos hi ((hz i).lt_of_ne (Ne.symm hn))
  exact (pos.trans_le ((Finset.single_le_sum (f := fun j => v j * z j)
    (fun j _ => mul_nonneg (hv j) (hz j)) (Finset.mem_univ i)).trans zero)).false

/-- The unmodified good labels have a uniform gap after price restoration. -/
theorem goodLabel {bad hit gap c : ℝ} (hc : 0 ≤ c)
    (hb : bad ≤ 1/2) (hh : (1-bad)/10 ≤ hit)
    (hg : c * (hit/20) ≤ gap) :
    c / 400 ≤ gap := by
  have h : (1 : ℝ)/400 ≤ hit/20 := by linarith
  linarith [mul_le_mul_of_nonneg_left h hc]

#print axioms across
#print axioms uniform
#print axioms vanish
#print axioms goodLabel
end JointRestriction
