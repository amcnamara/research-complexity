import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.EquivFin
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SharedInput
open Finset

/-- Linear equations for all requested traces may be imposed first.
If each scale separately survives those equations then they can all survive. -/
theorem joint {E I : Type*} [AddCommGroup E] [Module ℝ E]
    (J : Finset I) (D : Submodule ℝ E) (s : I → E →ₗ[ℝ] ℝ)
    (possible : ∀ i ∈ J, ∃ v ∈ D, s i v ≠ 0) :
    ∃ v ∈ D, ∀ i ∈ J, s i v ≠ 0 := by
  classical
  letI : Infinite ℝ := Infinite.of_injective (fun n : ℕ => (n : ℝ)) Nat.cast_injective
  induction J using Finset.induction_on with
  | empty => exact ⟨0, D.zero_mem, by simp⟩
  | @insert i J _ ih =>
    obtain ⟨x, hx, xi⟩ := possible i (mem_insert_self _ _)
    obtain ⟨y, hy, ok⟩ := ih (fun j hj => possible j (mem_insert_of_mem hj))
    obtain ⟨c, hc⟩ := Infinite.exists_not_mem_finset
      ((insert i J).image fun j => -(s j y) / s j x)
    refine ⟨y+c • x, D.add_mem hy (D.smul_mem c hx), ?_⟩
    intro j hj h
    rw [map_add, map_smul, smul_eq_mul] at h
    by_cases no : s j x = 0
    · rw [no, mul_zero, add_zero] at h
      rcases mem_insert.mp hj with rfl | hm
      · exact xi no
      · exact ok j hm h
    · have eq : c = -(s j y) / s j x := (eq_div_iff no).mpr (by linarith)
      exact hc (mem_image.mpr ⟨j, hj, eq.symm⟩)

/-- Both orientations work with one paid positive part. -/
theorem signedScale (x g c : ℝ) (nz : c ≠ 0) (agree : g = c*x) :
    (max g 0 - (if c < 0 then g else 0))/|c| = max x 0 := by
  subst g
  apply (div_eq_iff (abs_ne_zero.mpr nz)).mpr
  rcases lt_or_gt_of_ne nz with hn | hp
  · rw [if_pos hn, abs_of_neg hn]
    rcases le_total x 0 with hx | hx
    · rw [max_eq_right hx, max_eq_left (mul_nonneg_of_nonpos_of_nonpos hn.le hx)]
      ring
    · rw [max_eq_left hx, max_eq_right (mul_nonpos_of_nonpos_of_nonneg hn.le hx)]
      ring
  · rw [if_neg (not_lt.mpr hp.le), abs_of_pos hp, sub_zero]
    rcases le_total x 0 with hx | hx
    · rw [max_eq_right hx, max_eq_right (mul_nonpos_of_nonneg_of_nonpos hp.le hx)]
      ring
    · rw [max_eq_left hx, max_eq_left (mul_nonneg hp.le hx)]
      ring

/-- A single bound on finitely many rays transfers to all nonnegative sums. -/
theorem rays {I : Type*} (J : Finset I) (f d t : I → ℝ) (c : ℝ)
    (nn : ∀ j ∈ J, 0 ≤ t j) (bound : ∀ j ∈ J, f j ≤ c * d j) :
    (∑ j ∈ J, t j * f j) ≤ c * ∑ j ∈ J, t j * d j := by
  rw [mul_sum]
  refine sum_le_sum fun j hj => ?_
  calc
    _ ≤ t j * (c*d j) := mul_le_mul_of_nonneg_left (bound j hj) (nn j hj)
    _ = _ := by ring

/-- The restriction to the zero set of an available guard is sufficient
once the missed positive part has been dominated on the remaining rays. -/
theorem repair (f d y c : ℝ) (hd : 0 ≤ d)
    (support : 0 < d → y = 0) (matchZero : d = 0 → max f 0 = y)
    (control : max f 0 - y ≤ c*d) :
    max (f-c*d) 0 = y := by
  rcases hd.eq_or_lt with h | h
  · rw [← h, mul_zero, sub_zero, matchZero h.symm]
  · rw [support h] at control ⊢
    exact max_eq_right (by linarith [le_max_left f 0])

/-- On an inactive cone for a negative outgoing weight, the two extreme
rays of opposite input sign constrain the interpolation at their crossing. -/
theorem crossing (f g a b : ℝ) (p : 0 < a) (n : b < 0)
    (middle : -b * f + a * g ≤ 0) : f/a ≤ g/b := by
  rw [div_le_iff₀ p, div_mul_eq_mul_div, le_div_iff_of_neg n]
  linarith

#print axioms joint
#print axioms signedScale
#print axioms rays
#print axioms repair
#print axioms crossing
end SharedInput
