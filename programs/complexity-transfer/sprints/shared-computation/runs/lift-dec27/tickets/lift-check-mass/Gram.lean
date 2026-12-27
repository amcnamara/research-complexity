import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Ring

/-!
Induction step for a signed sum of all products of centered table entries.
Use raw sums. C is the old number of rows times the old number of columns.
The two coefficient arrays can differ, even by nonseparable sign changes.
-/
namespace MassCheck
open Finset
variable {X Y I B : Type} [Fintype Y] [Fintype B] [DecidableEq X] [DecidableEq I]

theorem extendGram (U V : X → Y → ℝ) (D : I → B → ℝ) (C m : ℝ)
    (hu : ∀ x z, ∑ y, U x y * U z y = if x = z then C else 0)
    (hv : ∀ x z, ∑ y, V x y * V z y = if x = z then C else 0)
    (hz : ∀ i, ∑ b, D i b = 0)
    (hd : ∀ i j, ∑ b, D i b * D j b =
      (Fintype.card B : ℝ) * ((if i = j then m else 0) - 1))
    (x z : X) (i j : I) :
    ∑ y, ∑ b, (U x y + D i b * V x y) * (U z y + D j b * V z y) =
      if (x,i) = (z,j) then C * m * (Fintype.card B : ℝ) else 0 := by
  have one (y : Y) :
      ∑ b, (U x y + D i b * V x y) * (U z y + D j b * V z y) =
        (Fintype.card B : ℝ) * (U x y * U z y) +
        ((Fintype.card B : ℝ) * ((if i = j then m else 0) - 1)) * (V x y * V z y) := by
    calc
      _ = ∑ b, (U x y * U z y + D i b * (V x y * U z y) +
          D j b * (U x y * V z y) + D i b * D j b * (V x y * V z y)) := by
            apply sum_congr rfl
            intro b _
            ring
      _ = _ := by
        simp only [sum_add_distrib, ← sum_mul, hz, hd, sum_const, card_univ,
          nsmul_eq_mul, zero_mul, add_zero]
        rw [mul_assoc]
  simp only [one, sum_add_distrib, ← mul_sum, hu, hv, Prod.mk.injEq]
  by_cases h : x = z <;> by_cases k : i = j <;> simp [h, k]
  ring

variable [Fintype X]

theorem energy (K : X → Y → ℝ) (u : X → ℝ) (C : ℝ)
    (hg : ∀ x z, ∑ y, K x y * K z y = if x = z then C else 0) :
    ∑ y, (∑ x, u x * K x y)^2 = C * ∑ x, (u x)^2 := by
  calc
    _ = ∑ y, ∑ x, ∑ z, u x * u z * (K x y * K z y) := by
      simp only [sq, sum_mul, mul_sum]
      apply sum_congr rfl
      intro y _
      apply sum_congr rfl
      intro x _
      apply sum_congr rfl
      intro z _
      ring
    _ = ∑ x, ∑ z, u x * u z * ∑ y, K x y * K z y := by
      rw [sum_comm]
      apply sum_congr rfl
      intro x _
      rw [sum_comm]
      simp only [mul_sum]
    _ = _ := by
      simp [hg, mul_ite, mul_sum, sq, mul_comm]

private theorem unitEnergy {Z : Type} [Fintype Z] (v : Z → ℝ) (hv : ∀ z, |v z| ≤ 1) :
    ∑ z, (v z)^2 ≤ (Fintype.card Z : ℝ) := by
  calc
    _ ≤ ∑ _ : Z, (1 : ℝ) := sum_le_sum fun z _ => (sq_le_one_iff_abs_le_one _).mpr (hv z)
    _ = _ := by simp

-- No independence assumptions on u or v within either player's input.
theorem contract (K : X → Y → ℝ) (u : X → ℝ) (v : Y → ℝ)
    (hu : ∀ x, |u x| ≤ 1) (hv : ∀ y, |v y| ≤ 1)
    (hg : ∀ x z, ∑ y, K x y * K z y =
      if x = z then (Fintype.card X : ℝ) * Fintype.card Y else 0) :
    |∑ y, (∑ x, u x * K x y) * v y| ≤ (Fintype.card X : ℝ) * Fintype.card Y := by
  have nonneg : 0 ≤ (Fintype.card X : ℝ) * Fintype.card Y := by positivity
  refine (sq_le_sq.mp ?_).trans (abs_of_nonneg nonneg).le
  apply (sum_mul_sq_le_sq_mul_sq univ (fun y => ∑ x, u x * K x y) v).trans
  rw [energy K u _ hg]
  calc
    _ ≤ ((Fintype.card X : ℝ) * Fintype.card Y * Fintype.card X) * Fintype.card Y :=
      mul_le_mul (mul_le_mul_of_nonneg_left (unitEnergy u hu) nonneg)
        (unitEnergy v hv) (sum_nonneg fun _ _ => sq_nonneg _) (by positivity)
    _ = _ := by ring

#print axioms extendGram
#print axioms energy
#print axioms contract
end MassCheck
