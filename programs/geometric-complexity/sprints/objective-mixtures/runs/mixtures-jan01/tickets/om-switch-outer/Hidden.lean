import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace SwitchHidden
open Finset

/-- A separated positive comparison cannot stay tied on this prefix. -/
theorem resolved (a old fresh gap tol : ℝ) (ha : 0 < a)
    (rel : old/2 ≤ fresh) (bound : gap ≤ old) (big : 2*tol < a*gap)
    (tie : |a*fresh| ≤ tol) : False := by
  linarith [(abs_le.mp tie).2, mul_le_mul_of_nonneg_left bound ha.le,
    mul_le_mul_of_nonneg_left rel ha.le]

/-- Distances vanish in an old class. Outside labels of low conditional
    frequency are separated even when the added masks contribute. -/
theorem distance (core extra x : ℝ) (hx : x ≤ core/2) (he : 0 ≤ extra) :
    core/2 ≤ core-x+extra := by linarith

/-- A gap exhibited by a single summand persists in the same order. -/
theorem order_gap {m : ℕ} (a b : Fin m → ℝ) (i : Fin m) (g : ℝ)
    (h : ∀ j, a j ≤ b j) (hi : a i + g ≤ b i) :
    (∑ j, a j) + g ≤ ∑ j, b j := by
  have hh := single_le_sum (f := fun j => b j - a j)
    (fun j _ => sub_nonneg.mpr (h j)) (mem_univ i)
  dsimp only at hh
  rw [sum_sub_distrib] at hh
  linarith

/-- Undo the positive integer coverage weights of a ray. -/
theorem undo (hit mass r t c : ℝ) (ht : 0 < t) (hc : 0 ≤ c)
    (h₁ : mass ≤ r) (h₂ : c*r ≤ t*hit) : c/t * mass ≤ hit := by
  rw [div_mul_eq_mul_div]
  apply (div_le_iff₀ ht).mpr
  linarith [mul_le_mul_of_nonneg_left h₁ hc]

/-- Pair entries of the remainder never hurt. Only its total singleton
    contribution is charged against the integer gap. -/
theorem remainder (value base mass ones pairs r L : ℝ)
    (hv : value = base + L*(mass-ones+pairs))
    (hb : 0 ≤ base) (hm : 0 ≤ mass) (hp : 0 ≤ pairs)
    (hs : ones ≤ r*mass) (hl : 0 ≤ L) :
    -(L*(r*mass)) ≤ value := by
  have : 0 ≤ L*(mass-ones+pairs+r*mass) :=
    mul_nonneg hl (by linarith)
  linarith

theorem integral_sign (a : ℤ) (z err allowance : ℝ)
    (he : z = a + err) (ok : -allowance ≤ z)
    (h : err + allowance < 1) : 0 ≤ a := by
  by_contra! hn
  have ha : (a : ℝ) + 1 ≤ 0 := by exact_mod_cast (Int.add_one_le_of_lt hn)
  linarith

#print axioms resolved
#print axioms distance
#print axioms order_gap
#print axioms undo
#print axioms remainder
#print axioms integral_sign
end SwitchHidden
