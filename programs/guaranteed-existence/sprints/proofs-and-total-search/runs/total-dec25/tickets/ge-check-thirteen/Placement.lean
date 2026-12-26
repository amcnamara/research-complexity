import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic

/-! Sum over exact endpoint subsets, after the matching and block estimates.
The contribution indexed by S includes its placement probability. -/

namespace Placement
open Finset

theorem large (x B : ℝ) (hx : 0 ≤ x) (hB : 1 ≤ B)
    (cost : x * B ≤ 1/8) {a K : ℕ} (ha : K ≤ a) :
    x^a * B^K ≤ (1/4)^a * (1/2)^K := by
  calc
    x^a * B^K ≤ x^a * B^a :=
      mul_le_mul_of_nonneg_left (pow_le_pow_right₀ hB ha) (by positivity)
    _ = (x * B)^a := (mul_pow _ _ _).symm
    _ ≤ ((1/4) * (1/2) : ℝ)^a := by
      apply pow_le_pow_left₀ (by positivity)
      linarith
    _ ≤ _ := by
      rw [mul_pow]
      exact mul_le_mul_of_nonneg_left
        (pow_le_pow_of_le_one (by norm_num) (by norm_num) ha) (by positivity)

theorem geometric {V : Type*} (P : Finset V) {q : ℕ} (hP : P.card = 2*q) :
    (∑ S ∈ P.powerset, (1/2 : ℝ)^q * (1/4 : ℝ)^S.card) ≤ 1 := by
  have he := prod_one_add (f := fun _ : V => (1/4 : ℝ)) P
  simp only [prod_const] at he
  rw [← mul_sum, ← he, hP, pow_mul, ← mul_pow]
  exact pow_le_one₀ (by norm_num) (by norm_num)

theorem placement {V : Type*} (P : Finset V) {q K : ℕ} (hP : P.card = 2*q)
    (x B E : ℝ) (hx : 0 ≤ x) (hB : 1 ≤ B) (hE : 0 ≤ E) (cost : x * B ≤ 1/8)
    (v : Finset V → ℝ)
    (small : ∀ S ∈ P.powerset, S.card ≤ K →
      |v S| ≤ (1/2)^q * (x * B)^S.card * E)
    (big : ∀ S ∈ P.powerset, K < S.card →
      |v S| ≤ (1/2)^q * (x^S.card * B^K)) :
    |∑ S ∈ P.powerset, v S| ≤ E + (1/2)^K := by
  have h : ∀ S ∈ P.powerset, |v S| ≤
      ((1/2)^q * (1/4)^S.card) * (E + (1/2)^K) := by
    intro S hS
    rcases le_or_gt S.card K with h | h
    · refine (small S hS h).trans ?_
      have hb : 0 ≤ B := by linarith
      exact mul_le_mul
        (mul_le_mul_of_nonneg_left
          (pow_le_pow_left₀ (mul_nonneg hx hb) (show x*B ≤ 1/4 by linarith) _)
          (by positivity))
        (le_add_of_nonneg_right (by positivity)) hE (by positivity)
    · refine (big S hS h).trans ?_
      rw [mul_assoc]
      exact mul_le_mul_of_nonneg_left
        ((large x B hx hB cost h.le).trans
          (mul_le_mul_of_nonneg_left (le_add_of_nonneg_left hE) (by positivity)))
        (by positivity)
  refine ((abs_sum_le_sum_abs v P.powerset).trans (sum_le_sum h)).trans ?_
  rw [← sum_mul]
  exact mul_le_of_le_one_left (by positivity) (geometric P hP)

#print axioms large
#print axioms geometric
#print axioms placement

end Placement
