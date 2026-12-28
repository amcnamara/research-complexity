import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Local inequalities in the load-two controls and the upper half
of the class probability range in the exception argument. -/

namespace QuestionLoad

/-- Pure mass, mixed mass, and the pure weighted fractions missing
from their groups. The last input is the aggregate area bound. -/
theorem deficit (pure mixed missing area : ℝ)
    (load : pure + mixed ≤ 2)
    (cover : 2 ≤ pure - missing + 2*mixed)
    (missing_nonneg : 0 ≤ missing)
    (area_bound : area ≤ 4*missing) :
    missing ≤ mixed ∧ 2 - 6*mixed ≤ pure - area := by
  constructor <;> linarith

theorem sum_deficit (groups mixed loss : ℝ)
    (hg : 7 < groups) (hm : 0 ≤ mixed)
    (h : groups*(groups-1) - 6*mixed ≤ (groups-1)*(loss - mixed)) :
    groups ≤ loss ∧ (loss = groups → mixed = 0) := by
  have pos : 0 < groups - 1 := by linarith
  have cost : (groups-7)*mixed ≤ (groups-1)*(loss-groups) := by linarith
  have seven : 0 < groups - 7 := by linarith
  constructor
  · by_contra hl
    have neg : loss-groups < 0 := by linarith
    exact (not_lt_of_ge ((mul_nonneg seven.le hm).trans cost))
      (mul_neg_of_pos_of_neg pos neg)
  · intro heq
    by_contra hne
    have hp := mul_pos seven (lt_of_le_of_ne hm (Ne.symm hne))
    rw [heq] at cost
    linarith

/-- Full conditional gain on a scale between r and 2r. -/
theorem upper_half (r l a : ℝ) (hr : 0 < r) (hlo : r ≤ l)
    (hhi : l ≤ 2*r) (ha : 1/2 ≤ a) (hb : a ≤ 1) :
    r*(1-a)/6 ≤ l*r/(l+r) - a*(l*(r/a)/(l+r/a)) := by
  have hl := hr.trans_le hlo
  have apos : 0 < a := by linarith
  have pp : 0 < l + r := add_pos hl hr
  have pq : 0 < a*l+r := add_pos (mul_pos apos hl) hr
  have hq : 0 < l+r/a := add_pos hl (div_pos hr apos)
  have eq : l*r/(l+r) - a*(l*(r/a)/(l+r/a)) =
      r*(1-a) * (l*r) / ((l+r)*(a*l+r)) := by
    field_simp
    ring
  rw [eq]
  have h1 : l + r ≤ 2*l := by linarith
  have h2 : a*l + r ≤ 3*r := by
    have := mul_le_mul_of_nonneg_right hb hl.le
    linarith
  have bound := mul_le_mul h1 h2 pq.le (by linarith : 0 ≤ 2*l)
  have res := mul_le_mul_of_nonneg_left bound
    (mul_nonneg hr.le (sub_nonneg.mpr hb))
  apply (div_le_div_iff₀ (by norm_num : (0 : ℝ) < 6) (mul_pos pp pq)).mpr
  linarith

#print axioms deficit
#print axioms sum_deficit
#print axioms upper_half
end QuestionLoad
