import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace ResidualPrice
open Finset

/-- t points, affine span size r, c nonzero annihilators. -/
theorem ordinary {N t r c : ℕ} (size : t ≤ r) (ann : r * (c+1) = N) :
    t*c + t ≤ N := by
  simpa only [Nat.mul_add, Nat.mul_one] using
    (Nat.mul_le_mul_right (c+1) size).trans_eq ann

/-- Delete the normal of the selected edge, if present. Pay using the
number q of column choices forced to contain this coordinate. -/
theorem price {N t r c u q : ℕ} (size : t ≤ r) (ann : r * (c+1) = N)
    (direction : (u = 0 ∧ q = 2) ∨ (u = 1 ∧ 1 ≤ c ∧ q = 1)) :
    t * (c-u) + 2*t ≤ N*q := by
  have h := ordinary size ann
  rcases direction with ⟨rfl, rfl⟩ | ⟨rfl, hc, rfl⟩
  · simp only [Nat.sub_zero]
    have h' := Nat.zero_le (t*c)
    omega
  · have ident : t * (c-1) + t = t*c := by
      conv => lhs; rhs; rw [← Nat.mul_one t]
      rw [← Nat.mul_add, Nat.sub_add_cancel hc]
    omega

/-- Summing the endpoint price after covering all pairs off the
unit direction, counting overlaps without any disjointness. -/
theorem endpoint {I : Type} [Fintype I] (N : ℕ) (t r c u q : I → ℕ)
    (size : ∀ i, t i ≤ r i) (ann : ∀ i, r i * (c i + 1) = N)
    (direction : ∀ i, (u i = 0 ∧ q i = 2) ∨ (u i = 1 ∧ 1 ≤ c i ∧ q i = 1))
    (cover : N*(N-2) ≤ ∑ i, t i * (c i - u i)) :
    N * (N-2) + 2 * ∑ i, t i ≤ N * ∑ i, q i := by
  rw [mul_sum, mul_sum]
  refine (Nat.add_le_add_right cover _).trans ?_
  rw [← sum_add_distrib]
  exact sum_le_sum fun i _ => price (size i) (ann i) (direction i)

/-- A prefix comparison on two extreme weights must put the entire
overlap in one bin. No strict monotonicity or common image map is needed. -/
theorem width (idx : ℕ → ℕ) (mono : Monotone idx)
    {lo hi w x y a : ℕ}
    (span : ∀ i j, lo ≤ i → j ≤ hi → i ≤ j → idx i = idx j → j ≤ i+w)
    (pos : lo ≤ x) (neg : y ≤ hi) (left : a ≤ idx x) (right : idx y ≤ a) :
    y ≤ x+w := by
  rcases le_total x y with h | h
  · exact span x y pos neg h (le_antisymm (mono h) (right.trans left))
  · omega

/-- Exact integer loss of one more bisection. -/
theorem halve (L d : ℕ) : L / 2^(d+1) = (L / 2^d) / 2 := by
  rw [Nat.div_div_eq_div_mul, pow_succ]

#print axioms ordinary
#print axioms price
#print axioms endpoint
#print axioms width
#print axioms halve
end ResidualPrice
