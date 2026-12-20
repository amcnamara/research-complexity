import Mathlib.Analysis.Complex.Basic
import Mathlib.Algebra.Order.BigOperators.Expect
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith

open Finset Complex
open scoped BigOperators ComplexConjugate

noncomputable section
namespace OrderBox
variable {α β : Type*} [Fintype α] [Fintype β] [Nonempty α]

/-- A squared average can be evaluated with two independent copies. -/
lemma pair_average (f : β → ℂ) :
    (𝔼 i, 𝔼 j, f i * conj (f j)) = ((‖𝔼 i, f i‖ ^ 2 : ℝ) : ℂ) := by
  rw [← Fintype.expect_mul_expect f (fun j => conj (f j))]
  have h : (𝔼 j, conj (f j)) = conj (𝔼 i, f i) := by
    simp [Finset.expect_eq_sum_div_card]
  rw [h, Complex.mul_conj, Complex.normSq_eq_norm_sq]

/-- One step of box Cauchy–Schwarz. The missing string has type β.
All other variables, including previously doubled strings, are collected in α. -/
theorem remove_factor (g : α → ℂ) (hg : ∀ a, ‖g a‖ = 1)
    (f : α → β → ℂ) :
    ‖𝔼 a, 𝔼 i, g a * f a i‖ ^ 2 ≤
    ‖𝔼 a, 𝔼 i, 𝔼 j, f a i * conj (f a j)‖ := by
  simp_rw [pair_average]
  have h : (𝔼 a, ((‖𝔼 i, f a i‖ ^ 2 : ℝ) : ℂ)) =
      ((𝔼 a, ‖𝔼 i, f a i‖ ^ 2 : ℝ) : ℂ) := by
    simp [Finset.expect_eq_sum_div_card]
  rw [h, Complex.norm_real, Real.norm_eq_abs]
  refine le_trans ?_ (le_abs_self _)
  simp_rw [← Finset.mul_expect]
  have h1 : ‖𝔼 a, g a * 𝔼 i, f a i‖ ≤ 𝔼 a, ‖𝔼 i, f a i‖ := by
    simpa only [norm_mul, hg, one_mul] using
      (RCLike.norm_expect_le (K := ℝ) (s := univ) (f := fun a => g a * 𝔼 i, f a i))
  refine (pow_le_pow_left₀ (norm_nonneg _) h1 2).trans ?_
  simpa only [mul_one, one_pow, Fintype.expect_const] using
    (Finset.expect_mul_sq_le_sq_mul_sq univ (fun a => ‖𝔼 i, f a i‖) (fun _ => (1 : ℝ)))

/-- Boundary loss after releasing a block activation of mass N*s.
Here y is the local root of the box average, L = 1 - cos(t*Δ). -/
theorem activation (N : ℕ) (s y L : ℝ) (hs : 0 ≤ s)
    (hy : 0 ≤ y) (box : y ^ N = 1 - L / N) :
    1 - N*s + N*s*y ≤ Real.exp (-(s/N * L)) := by
  have h := one_add_mul_le_pow (show -2 ≤ y - 1 by linarith) N
  rw [show 1 + (y - 1) = y by ring, box] at h
  apply le_trans _ (Real.add_one_le_exp _)
  rw [div_mul_eq_mul_div, mul_div_assoc]
  linarith [mul_le_mul_of_nonneg_left h hs]

#print axioms remove_factor
#print axioms activation
end OrderBox
