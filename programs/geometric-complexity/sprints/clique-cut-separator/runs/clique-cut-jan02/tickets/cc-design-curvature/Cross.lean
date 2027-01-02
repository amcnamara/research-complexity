import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Consequences of simultaneous safety on a family of paired toggles. -/
namespace CutCurvature
open Finset

/-- Positions outside a basis with at most half the indices have mass
    at least one half under a uniform choice of omitted index. -/
theorem omitted {I : Type*} [Fintype I] (B : Finset I) (captured : I → ℝ)
    (short : 2 * B.card ≤ Fintype.card I)
    (pos : ∀ i, 0 ≤ captured i) (spans : ∀ i ∉ B, 1 ≤ captured i) :
    (Fintype.card I : ℝ) ≤ 2 * ∑ i, captured i := by
  classical
  have h : (Fintype.card I : ℝ) ≤ B.card + ∑ i, captured i := by
    calc
      (Fintype.card I : ℝ) = ∑ _i : I, (1 : ℝ) := by simp
      _ ≤ ∑ i, ((if i ∈ B then (1 : ℝ) else 0) + captured i) := by
        refine sum_le_sum (fun i _ => ?_)
        by_cases hb : i ∈ B
        · rw [if_pos hb]
          linarith [pos i]
        · simpa [hb] using spans i hb
      _ = _ := by simp [sum_add_distrib, ← sum_filter]
  have hh : (2 : ℝ) * B.card ≤ Fintype.card I := by exact_mod_cast short
  linarith

/-- If two rows land in the same bins on the sample then their
    difference on a captured column costs only the sample length times
    the bin size. No bound on the other columns is assumed. -/
theorem capturedColumn {I : Type*} [Fintype I] (c u v : I → ℝ) (eps : ℝ)
    (coeff : ∀ i, |c i| ≤ 1) (binned : ∀ i, |u i - v i| ≤ eps)
    (mesh : (Fintype.card I : ℝ) * eps ≤ 1/8) :
    |(∑ i, c i * u i) - ∑ i, c i * v i| ≤ 1/8 := by
  rw [← sum_sub_distrib]
  calc
    _ ≤ ∑ i, |c i * u i - c i * v i| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ _i : I, eps := by
      refine sum_le_sum (fun i _ => ?_)
      rw [← mul_sub, abs_mul]
      exact (mul_le_of_le_one_left (abs_nonneg _) (coeff i)).trans (binned i)
    _ = (Fintype.card I : ℝ) * eps := by simp
    _ ≤ _ := mesh

/-- A difference pattern fixes the sign of every mixed product. -/
theorem mixed {I : Type*} [Fintype I] [DecidableEq I]
    (a x y u v : I → ℝ) (i : I) (positive : ∀ j, 1 ≤ a j)
    (same : ∀ j, x j - y j = u j - v j)
    (change : (x i - u i)^2 = 1) :
    1 ≤ (∑ j, a j * x j * y j) + (∑ j, a j * u j * v j)
        - (∑ j, a j * x j * v j) - (∑ j, a j * u j * y j) := by
  have h : 1 ≤ ∑ j, a j * (x j - u j)^2 := by
    apply le_trans (b := a i * (x i - u i)^2)
    · simpa [change] using positive i
    · exact single_le_sum (f := fun j => a j * (x j - u j)^2)
        (fun j _ => mul_nonneg (by linarith [positive j]) (sq_nonneg _)) (mem_univ i)
  rw [← sum_add_distrib, ← sum_sub_distrib, ← sum_sub_distrib]
  apply h.trans
  apply le_of_eq
  refine sum_congr rfl (fun j _ => ?_)
  have h' : y j = x j - u j + v j := by linarith [same j]
  rw [h']
  ring

/-- Two different pairs of one difference pattern cannot have light
    main readings and safe crosses in the same sampled bin. -/
theorem collision (xy uv xv uy p q : ℝ)
    (light₁ : xy ≤ 1/8) (light₂ : uv ≤ 1/8)
    (safe₁ : 0 ≤ xv) (safe₂ : 0 ≤ uy)
    (left : |p| ≤ 1/8) (right : |q| ≤ 1/8)
    (gap : 1 ≤ xy + uv - xv - uy - p + q) : False := by
  linarith [(abs_le.mp left).1, (abs_le.mp right).2]

#print axioms omitted
#print axioms capturedColumn
#print axioms mixed
#print axioms collision
end CutCurvature
