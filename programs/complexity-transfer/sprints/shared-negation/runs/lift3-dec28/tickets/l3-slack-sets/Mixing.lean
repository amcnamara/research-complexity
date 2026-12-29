import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.GeomSum
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Collision estimates given squared mixing bounds. The expander gap,
the conditioning of the two walks and the local lemma are separate. -/
namespace SlackMixing
open Finset

theorem collision {I : Type*} [Fintype I] (p q : I → ℝ) (v a l : ℝ) (i j : ℕ)
    (pv : (∑ _ : I, v) = 1)
    (hp : (∑ x, p x) = 1) (hq : (∑ x, q x) = 1)
    (hl : 0 ≤ l) (ha : 0 ≤ a)
    (ep : (∑ x, (p x - v)^2) ≤ a * (l^i)^2)
    (eq : (∑ x, (q x - v)^2) ≤ a * (l^j)^2) :
    (∑ x, p x * q x) ≤ v + a * l^i * l^j := by
  have cs := sum_mul_sq_le_sq_mul_sq univ (fun x ↦ p x - v) (fun x ↦ q x - v)
  have sq : (∑ x, (p x - v) * (q x - v))^2 ≤ (a*l^i*l^j)^2 := by
    refine cs.trans ?_
    rw [show (a*l^i*l^j)^2 = a * (l^i)^2 * (a * (l^j)^2) by ring]
    exact mul_le_mul ep eq (by positivity) (by positivity)
  have shift : (∑ x, (p x - v) * (q x - v)) = (∑ x, p x * q x) - v := by
    simp only [sub_mul, mul_sub, sum_sub_distrib, ← sum_mul, ← mul_sum, hp, hq, pv]
    ring
  rw [shift] at sq
  have pos : 0 ≤ a*l^i*l^j := by positivity
  nlinarith

theorem total (v a l : ℝ) (n : ℕ) (h : ℕ → ℕ → ℝ)
    (ha : 0 ≤ a) (hl : 0 ≤ l) (small : l < 1)
    (meet : ∀ i j, h i j ≤ v + a*l^i*l^j) :
    (∑ i ∈ range n, ∑ j ∈ range n, h i j) ≤
      (n:ℝ)^2 * v + a * (1 / (1-l))^2 := by
  have geo : (∑ i ∈ range n, l^i) ≤ 1 / (1-l) := by
    apply (le_div_iff₀ (sub_pos.mpr small)).mpr
    rw [geom_sum_mul_neg]
    exact sub_le_self _ (pow_nonneg hl n)
  calc
    _ ≤ ∑ i ∈ range n, ∑ j ∈ range n, (v + a*l^i*l^j) :=
      sum_le_sum fun i _ ↦ sum_le_sum fun j _ ↦ meet i j
    _ = (n:ℝ)^2 * v + a * (∑ i ∈ range n, l^i)^2 := by
      simp only [sum_add_distrib, ← mul_sum, ← sum_mul, sum_const,
        card_range, nsmul_eq_mul]
      ring
    _ ≤ _ := add_le_add le_rfl (mul_le_mul_of_nonneg_left
      (pow_le_pow_left₀ (by positivity) geo 2) ha)

#print axioms collision
#print axioms total

end SlackMixing
