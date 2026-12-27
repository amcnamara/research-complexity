import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! One-way communication from orthogonal centered incidence rows.
The sender partitions points by an arbitrary fixed-seed message.
The receiver may use different signs for every question and message. -/

noncomputable section
open Finset
open scoped BigOperators
namespace GateCost

variable {X M Z : Type} [Fintype X] [Fintype M] [Fintype Z]
    [DecidableEq X] [DecidableEq M]

def tagged (enc : X → M) (row : X → Z → ℝ) (x : X) (t : M × Z) : ℝ :=
  if t.1 = enc x then row x t.2 else 0

lemma energy (enc : X → M) (row : X → Z → ℝ) (c : ℝ)
    (gram : ∀ x y, ∑ z, row x z * row y z = if x = y then c else 0) :
    ∑ t, (∑ x, tagged enc row x t) ^ 2 = (Fintype.card X : ℝ) * c := by
  have pair (x y : X) :
      ∑ t, tagged enc row x t * tagged enc row y t =
        if x = y then c else 0 := by
    rw [Fintype.sum_prod_type]
    by_cases h : enc x = enc y
    · simp [tagged, h, ite_mul, mul_ite, gram]
    · have ne : x ≠ y := fun e => h (congrArg enc e)
      simp [tagged, Ne.symm h, ne, ite_mul, mul_ite]
  calc
    _ = ∑ t, ∑ x, ∑ y, tagged enc row x t * tagged enc row y t := by
      simp only [sq, sum_mul]
      simp only [mul_sum]
    _ = ∑ x, ∑ y, ∑ t, tagged enc row x t * tagged enc row y t := by
      rw [sum_comm]
      exact sum_congr rfl fun x _ => sum_comm
    _ = _ := by simp [pair]

/-- The coordinates in Z stand for a direction and a proposed scalar. -/
theorem size_bound (enc : X → M) (row : X → Z → ℝ) (sign : M × Z → ℝ)
    (q : ℝ) (hq : 1 < q) (hx : 0 < (Fintype.card X : ℝ))
    (hz : (Fintype.card Z : ℝ) = (Fintype.card X : ℝ) * q)
    (gram : ∀ x y, ∑ z, row x z * row y z =
      if x = y then (Fintype.card X : ℝ) * q * (q - 1) else 0)
    (unit : ∀ t, sign t ^ 2 = 1)
    (win : 2 * (Fintype.card X : ℝ) ^ 2 * (q - 1) ≤
      3 * ∑ t, (∑ x, tagged enc row x t) * sign t) :
    4 * (Fintype.card X : ℝ) * (q - 1) ≤ 9 * (Fintype.card M : ℝ) * q ^ 2 := by
  have cs := sum_mul_sq_le_sq_mul_sq univ
    (fun t => ∑ x, tagged enc row x t) sign
  rw [energy enc row _ gram] at cs
  have ss : ∑ t, sign t ^ 2 =
      (Fintype.card M : ℝ) * ((Fintype.card X : ℝ) * q) := by
    simp [unit, Fintype.card_prod, hz]
  rw [ss] at cs
  have hq' : 0 < q - 1 := sub_pos.mpr hq
  have comp := pow_le_pow_left₀ (by positivity) win 2
  apply le_of_mul_le_mul_left _ (show 0 < (Fintype.card X : ℝ) ^ 3 * (q - 1) by positivity)
  nlinarith only [cs, comp]

#print axioms energy
#print axioms size_bound
end GateCost
