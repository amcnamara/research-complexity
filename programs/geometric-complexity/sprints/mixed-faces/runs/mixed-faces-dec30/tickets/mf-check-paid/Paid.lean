import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Use the full product of independent label tests. At each label the same
    draw tests every new row. No stochastic hypothesis relates different rows. -/
namespace Paid
open Finset

variable {J I K : Type} [Fintype J] [Fintype I] [Fintype K]

/-- A single row has frequencies t j in [0,2] and local miss rates 1 - t j / 2. -/
theorem charge (t : J → ℝ) (ht : ∀ j, t j ∈ Set.Icc (0 : ℝ) 2) :
    (∏ j, (1 - t j / 2)) * (∑ j, t j) ≤ 2 / Real.exp 1 := by
  let μ := (∑ j, t j) / 2
  have nn : 0 ≤ ∑ j, t j := sum_nonneg fun j _ => (ht j).1
  have surv : (∏ j, (1 - t j / 2)) ≤ Real.exp (-μ) := by
    calc
      _ ≤ ∏ j, Real.exp (-(t j * (2 : ℝ)⁻¹)) := by
        apply prod_le_prod
        · intro j _
          linarith [(ht j).2]
        · intro j _
          rw [div_eq_mul_inv]
          linarith [Real.add_one_le_exp (-(t j * (2 : ℝ)⁻¹))]
      _ = _ := by rw [← Real.exp_sum, sum_neg_distrib, ← sum_mul, ← div_eq_mul_inv]
  have m : μ ≤ Real.exp (μ - 1) := by linarith [Real.add_one_le_exp (μ - 1)]
  calc
    _ ≤ Real.exp (-μ) * (∑ j, t j) := mul_le_mul_of_nonneg_right surv nn
    _ = 2 * (Real.exp (-μ) * μ) := by unfold μ; ring
    _ ≤ 2 * (Real.exp (-μ) * Real.exp (μ - 1)) := by
        exact mul_le_mul_of_nonneg_left
          (mul_le_mul_of_nonneg_left m (Real.exp_pos _).le) (by norm_num)
    _ = _ := by
        rw [← Real.exp_add, show -μ + (μ - 1) = -1 by ring, Real.exp_neg, div_eq_mul_inv]

variable [DecidableEq J] [Nonempty K]

/-- A draw in K is a bank and word. Use the indicator of missing the support
    for miss i j. Only the local counts and nonnegativity are needed.
    The lower bound b per good test is supplied by successful-label traces. -/
theorem added_rows (t : I → J → ℝ) (miss : I → J → K → ℝ)
    (ht : ∀ i j, t i j ∈ Set.Icc (0 : ℝ) 2)
    (hm : ∀ i j k, 0 ≤ miss i j k)
    (count : ∀ i j, ∑ k, miss i j k = Fintype.card K * (1 - t i j / 2))
    (good : Finset (J → K)) (δ b : ℝ) (hb : 0 ≤ b)
    (coverage : (Fintype.card (J → K) : ℝ) * δ ≤ good.card)
    (loss : ∀ a ∈ good, b ≤ ∑ i, (∏ j, miss i j (a j)) * (∑ j, t i j)) :
    δ * b ≤ 2 * Fintype.card I / Real.exp 1 := by
  let N : ℝ := Fintype.card (J → K)
  have hn : 0 < N := by unfold N; exact_mod_cast Fintype.card_pos
  have row (i : I) :
      (∑ a : J → K, (∏ j, miss i j (a j)) * (∑ j, t i j)) ≤ N * (2 / Real.exp 1) := by
    rw [← sum_mul, ← Fintype.prod_sum (κ := fun _ : J => K) (miss i)]
    simp_rw [count]
    rw [prod_mul_distrib, prod_const, card_univ, mul_assoc]
    have ne : (Fintype.card K : ℝ) ^ Fintype.card J = N := by
      unfold N
      rw [Fintype.card_fun, Nat.cast_pow]
    rw [ne]
    exact mul_le_mul_of_nonneg_left (charge _ (ht i)) hn.le
  apply le_of_mul_le_mul_left _ hn
  calc
    _ = N * δ * b := by ring
    _ ≤ (good.card : ℝ) * b := mul_le_mul_of_nonneg_right coverage hb
    _ = ∑ _a ∈ good, b := by rw [sum_const, nsmul_eq_mul]
    _ ≤ ∑ a ∈ good, ∑ i, (∏ j, miss i j (a j)) * (∑ j, t i j) := sum_le_sum loss
    _ ≤ ∑ a : J → K, ∑ i, (∏ j, miss i j (a j)) * (∑ j, t i j) := by
      apply sum_le_sum_of_subset_of_nonneg (subset_univ _)
      intro a _ _
      exact sum_nonneg fun i _ => mul_nonneg (prod_nonneg fun j _ => hm i j _)
        (sum_nonneg fun j _ => (ht i j).1)
    _ ≤ ∑ _i : I, N * (2 / Real.exp 1) := by rw [sum_comm]; exact sum_le_sum fun i _ => row i
    _ = _ := by rw [sum_const, card_univ, nsmul_eq_mul]; ring

#print axioms charge
#print axioms added_rows
end Paid
