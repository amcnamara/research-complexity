import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Two-sided trimming at a pattern, given its separate list estimates. -/
namespace LiftReweight
noncomputable section
open Finset

variable {X I : Type} [Fintype X] [Fintype I]

/-- If the product is below threshold and the replacing product
dominates the geometric mean, the original contribution is covered. -/
theorem replace_product (a b threshold : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (small : a ≤ threshold) (sqrtBound : threshold * a ≤ b^2) : a ≤ b := by
  have h : a^2 ≤ b^2 := by
    rw [sq]
    exact (mul_le_mul_of_nonneg_right small ha).trans sqrtBound
  nlinarith

/-- Conditional trimming. Use a uniform conditional atom as part of
each weight. Here R i is the density with just index i replaced. -/
theorem trim_pattern (bad : X → Prop) [DecidablePred bad]
    (D : X → ℝ) (R : I → X → ℝ) (e : I → ℝ) (t : ℝ)
    (hD : ∀ x, 0 ≤ D x) (hR : ∀ i x, 0 ≤ R i x)
    (cover : ∀ x, bad x → ∃ i, D x ≤ R i x)
    (lower : 1-t ≤ ∑ x, D x) (upper : ∑ x, D x ≤ 1+t)
    (small : ∀ i, ∑ x, R i x ≤ e i) :
    1-t-(∑ i, e i) ≤ (∑ x, if bad x then 0 else D x) ∧
    (∑ x, if bad x then 0 else D x) ≤ 1+t := by
  have point (x : X) : D x ≤ (if bad x then 0 else D x) + ∑ i, R i x := by
    split
    next hx =>
      rw [zero_add]
      obtain ⟨i, hi⟩ := cover x hx
      exact hi.trans (single_le_sum (f := fun j => R j x)
        (fun j _ => hR j x) (mem_univ i))
    next => exact le_add_of_nonneg_right (sum_nonneg fun i _ => hR i x)
  have total := lower.trans (sum_le_sum (s := univ) fun x _ => point x)
  rw [sum_add_distrib, sum_comm (f := fun x i => R i x)] at total
  constructor
  · exact sub_le_iff_le_add.mpr
      (total.trans (add_le_add le_rfl (sum_le_sum (fun i _ => small i))))
  · refine le_trans (sum_le_sum fun x _ => ?_) upper
    split
    next => exact hD x
    next => exact le_rfl

/-- The squared scalar witness works on every row and therefore on
every reweighting, with no row-dependent summand selection. -/
theorem universal_square (mu P : X → ℝ) (c : ℝ)
    (h : ∀ x, 0 ≤ mu x) (total : ∑ x, mu x = 1)
    (point : ∀ x, c ≤ (P x)^2) :
    c ≤ ∑ x, mu x * (P x)^2 := by
  have q := sum_le_sum (s := univ)
    fun x _ => mul_le_mul_of_nonneg_left (point x) (h x)
  rwa [← sum_mul, total, one_mul] at q

/-- Scalar step of the fourth-moment induction with normalized sign. -/
theorem fourth (a b : ℝ) :
    ((a+b)^4 + (a-b)^4)/2 = a^4 + 6*a^2*b^2 + b^4 := by ring

#print axioms replace_product
#print axioms trim_pattern
#print axioms universal_square
#print axioms fourth
end
end LiftReweight
