import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Tactic.Linarith

namespace CellPrice

open Finset

/-- Apply the independent zero equations bound term by term.
    The weights of words need not sum to one. For each selected row,
    z is (1 - t) times its zero indicator and q is (1 - t) / K. -/
theorem moment {I X : Type*} [DecidableEq I]
    (s : Finset I) (words : Finset X) (w : X → ℚ) (z : X → I → ℚ)
    (t q : ℚ) (ht : 0 ≤ t)
    (eqns : ∀ a ∈ s.powerset,
      (∑ x ∈ words, w x * ∏ i ∈ a, z x i) ≤ (∑ x ∈ words, w x) * q ^ a.card) :
    (∑ x ∈ words, w x * ∏ i ∈ s, (z x i + t)) ≤
      (∑ x ∈ words, w x) * (q + t) ^ s.card := by
  have pointwise (x : X) :
      (∏ i ∈ s, (z x i + t)) =
        ∑ a ∈ s.powerset, (∏ i ∈ a, z x i) * t ^ (s \ a).card := by
    rw [prod_add (z x) (fun _ => t) s]
    simp
  have constant :
      (q + t) ^ s.card =
        ∑ a ∈ s.powerset, q ^ a.card * t ^ (s \ a).card := by
    simpa using prod_add (fun _ : I => q) (fun _ => t) s
  simp_rw [pointwise, constant, mul_sum]
  rw [sum_comm]
  refine sum_le_sum ?_
  intro a ha
  simp_rw [← mul_assoc]
  rw [← sum_mul]
  exact mul_le_mul_of_nonneg_right (eqns a ha) (pow_nonneg ht _)

/-- After taking logs, charge the original activity once, even when a
    vector has many nonzero coordinates. -/
theorem combine {J : Type*} [Fintype J]
    (d a : J → ℚ) (rate price loss dim cost : ℚ) (hp : 0 ≤ price)
    (h : ∀ j, rate * d j ≤ loss + price * a j)
    (hd : (∑ j, d j) = dim) (ha : (∑ j, a j) ≤ cost) :
    rate * dim ≤ Fintype.card J * loss + price * cost := by
  have b := sum_le_sum (s := univ) (fun j _ => h j)
  rw [← mul_sum, hd, sum_add_distrib, ← mul_sum, sum_const, card_univ, nsmul_eq_mul] at b
  exact b.trans (add_le_add_left (mul_le_mul_of_nonneg_left ha hp) _)

#print axioms moment
#print axioms combine

end CellPrice
