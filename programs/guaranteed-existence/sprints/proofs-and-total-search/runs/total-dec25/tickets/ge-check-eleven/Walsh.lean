import Mathlib.Data.Finset.SymmDiff
import Mathlib.Data.Real.Basic
import Mathlib.Tactic

/-! Multiply a truncated character sum by a local label. All algebra
is pointwise, so global independence of decoded bits is unnecessary. -/

namespace LocalWalsh
open Finset
open scoped symmDiff
noncomputable section

variable {I : Type*} [DecidableEq I]
variable (J : Finset I) (D : ℕ) (q a : Finset I → ℝ)

def cut (S : Finset I) := if S.card ≤ D then q S else 0

def coeff (T : Finset I) :=
  ∑ U ∈ J.powerset, a U * cut D q (T ∆ U)

def shift (U : Finset I) : Finset I ≃ Finset I :=
  ⟨fun T => T ∆ U, fun T => T ∆ U, symmDiff_symmDiff_cancel_right U,
   symmDiff_symmDiff_cancel_right U⟩

theorem pointwise [Fintype I] (sign : Finset I → ℝ)
    (law : ∀ S U, sign S * sign U = sign (S ∆ U)) :
    (∑ S, cut D q S * sign S) * (∑ U ∈ J.powerset, a U * sign U) =
    ∑ T, coeff J D q a T * sign T := by
  rw [mul_sum]
  simp_rw [coeff, sum_mul]
  rw [sum_comm (s := univ) (t := J.powerset)]
  refine sum_congr rfl fun U _ => ?_
  refine Fintype.sum_equiv (shift U) _ _ (fun S => ?_)
  change _ = a U * cut D q (S ∆ U ∆ U) * sign (S ∆ U)
  rw [symmDiff_symmDiff_cancel_right, ← law]
  ring

theorem radius (T U : Finset I) : (T ∆ U).card ≤ T.card + U.card := by
  refine (card_le_card (t := T ∪ U) ?_).trans (card_union_le _ _)
  intro i hi
  exact mem_union.mpr ((mem_symmDiff.mp hi).imp And.left And.left)

variable (small : J.card ≤ 3)
include small

theorem inside (T : Finset I) (ht : T.card + 3 ≤ D) :
    coeff J D q a T = ∑ U ∈ J.powerset, a U * q (T ∆ U) := by
  refine sum_congr rfl fun U hU => ?_
  have h := (card_le_card (mem_powerset.mp hU)).trans small
  have h' := radius T U
  simp [cut, show (T ∆ U).card ≤ D by omega]

theorem outside (T : Finset I) (ht : D + 3 < T.card) :
    coeff J D q a T = 0 := by
  refine sum_eq_zero fun U hU => ?_
  have h := (card_le_card (mem_powerset.mp hU)).trans small
  have h' := radius (T ∆ U) U
  rw [symmDiff_symmDiff_cancel_right] at h'
  simp [cut, show ¬(T ∆ U).card ≤ D by omega]

theorem boundary (T : Finset I)
    (ha : ∀ U ∈ J.powerset, |a U| ≤ 1)
    (hq : ∀ S, S.card ≤ D → |q S| ≤ 2 * 3^S.card) :
    |coeff J D q a T| ≤ 432 * 3^T.card := by
  unfold coeff
  refine (abs_sum_le_sum_abs _ _).trans ?_
  have size : (J.powerset.card : ℝ) ≤ 8 := by
    have h : J.powerset.card ≤ 8 := by
      rw [card_powerset]
      exact (Nat.pow_le_pow_right (by decide : 0 < 2) small).trans (by decide)
    exact_mod_cast h
  calc
    _ ≤ ∑ _U ∈ J.powerset, (2 : ℝ) * 3^(T.card + 3) := by
      refine sum_le_sum fun U hU => ?_
      rw [abs_mul]
      refine (mul_le_of_le_one_left (abs_nonneg _) (ha U hU)).trans ?_
      unfold cut
      split
      · rename_i hs
        refine (hq _ hs).trans (mul_le_mul_of_nonneg_left ?_ (by norm_num))
        exact pow_le_pow_right₀ (by norm_num : (1 : ℝ) ≤ 3)
          ((radius T U).trans (Nat.add_le_add_left ((card_le_card (mem_powerset.mp hU)).trans small) _))
      · rw [abs_zero]
        positivity
    _ ≤ 8 * ((2 : ℝ) * 3^(T.card + 3)) := by
      rw [sum_const, nsmul_eq_mul]
      exact mul_le_mul_of_nonneg_right size (by positivity)
    _ = _ := by rw [pow_add]; ring

#print axioms pointwise
#print axioms radius
#print axioms inside
#print axioms outside
#print axioms boundary

end
end LocalWalsh
