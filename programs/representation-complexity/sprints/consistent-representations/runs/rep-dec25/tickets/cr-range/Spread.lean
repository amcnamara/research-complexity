import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! An input-dependent set captures nearly all the mass of each vector,
    but each coordinate is included with low probability. Bound the mean
    mass in a fixed projection from its diagonal and projection identities. -/

open Finset

namespace Spread

variable {I X : Type} [Fintype I] [DecidableEq I] [Fintype X]

theorem row (A : Finset I) (v z h : I → ℝ) (δ ρ c : ℝ)
    (unit : ∑ i, v i ^ 2 = 1) (small : ∑ i ∈ Aᶜ, v i ^ 2 ≤ δ)
    (size : ∑ i, z i ^ 2 = c) (orth : ∑ i, z i * v i = c)
    (leverage : ∀ i, z i ^ 2 ≤ c * h i)
    (hn : ∀ i, 0 ≤ h i) (hd : 0 ≤ δ) (hr : 0 < ρ) :
    ρ*c ≤ (ρ+1)*((∑ i ∈ A, h i) + ρ*δ) := by
  have hc : 0 ≤ c := size ▸ (sum_nonneg fun i _ => sq_nonneg (z i))
  rcases hc.eq_or_lt with he | hp
  · rw [← he, mul_zero]
    exact mul_nonneg (by positivity)
      (add_nonneg (sum_nonneg fun i _ => hn i) (mul_nonneg hr.le hd))
  let a := ∑ i ∈ A, z i * v i
  let b := ∑ i ∈ Aᶜ, z i * v i
  have ab : a + b = c := (A.sum_add_sum_compl _).trans orth
  have ha : a^2 ≤ c * ∑ i ∈ A, h i := by
    have hv : ∑ i ∈ A, v i ^ 2 ≤ 1 := by
      rw [← unit]
      exact sum_le_sum_of_subset_of_nonneg (subset_univ _) fun i _ _ => sq_nonneg _
    calc
      _ ≤ _ := sum_mul_sq_le_sq_mul_sq A z v
      _ ≤ (∑ i ∈ A, z i ^ 2) * 1 :=
        mul_le_mul_of_nonneg_left hv (sum_nonneg fun i _ => sq_nonneg _)
      _ ≤ _ := by
        rw [mul_one, mul_sum]
        exact sum_le_sum fun i _ => leverage i
  have hb : b^2 ≤ c * δ := by
    have hz : ∑ i ∈ Aᶜ, z i ^ 2 ≤ c := by
      rw [← size]
      exact sum_le_sum_of_subset_of_nonneg (subset_univ _) fun i _ _ => sq_nonneg _
    exact (sum_mul_sq_le_sq_mul_sq Aᶜ z v).trans
      (mul_le_mul hz small (sum_nonneg fun i _ => sq_nonneg _) hc)
  apply le_of_mul_le_mul_left _ hp
  have w := mul_le_mul_of_nonneg_left ha (show 0 ≤ ρ+1 by positivity)
  have u := mul_le_mul_of_nonneg_left hb (show 0 ≤ ρ*(ρ+1) by positivity)
  calc
    _ = ρ*(a+b)^2 := by rw [ab]; ring
    _ ≤ _ := by linarith only [w, u, sq_nonneg (a-ρ*b)]

theorem mean (A : X → Finset I) (p : X → ℝ) (v z : X → I → ℝ)
    (h : I → ℝ) (δ ρ : ℝ) (c : X → ℝ)
    (dist : ∑ x, p x = 1) (pn : ∀ x, 0 ≤ p x)
    (unit : ∀ x, ∑ i, v x i ^ 2 = 1)
    (small : ∀ x, ∑ i ∈ (A x)ᶜ, v x i ^ 2 ≤ δ)
    (rare : ∀ i, (∑ x, if i ∈ A x then p x else 0) ≤ δ)
    (size : ∀ x, ∑ i, z x i ^ 2 = c x)
    (orth : ∀ x, ∑ i, z x i * v x i = c x)
    (leverage : ∀ x i, z x i ^ 2 ≤ c x * h i)
    (hn : ∀ i, 0 ≤ h i) (hd : 0 ≤ δ) (hr : 0 < ρ) :
    ρ * (∑ x, p x * c x) ≤ (ρ+1)*((∑ i, h i) + ρ)*δ := by
  have low : ∑ x, p x * (∑ i ∈ A x, h i) ≤ (∑ i, h i)*δ := by
    calc
      _ = ∑ i, h i * (∑ x, if i ∈ A x then p x else 0) := by
        simp only [mul_sum]
        rw [sum_comm (s := univ) (t := univ)]
        apply sum_congr rfl
        intro x _
        simp [mul_ite, ← sum_filter, mul_comm]
      _ ≤ _ := by
        rw [sum_mul]
        exact sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (rare i) (hn i)
  calc
    _ ≤ ∑ x, p x * ((ρ+1)*((∑ i ∈ A x, h i) + ρ*δ)) := by
      rw [mul_sum]
      apply sum_le_sum
      intro x _
      rw [mul_left_comm]
      exact mul_le_mul_of_nonneg_left (row (A x) (v x) (z x) h δ ρ (c x)
        (unit x) (small x) (size x) (orth x) (leverage x) hn hd hr) (pn x)
    _ = (ρ+1)*((∑ x, p x * (∑ i ∈ A x, h i)) + ρ*δ) := by
      simp_rw [mul_left_comm (p _ ) (ρ+1), ← mul_sum, mul_add (p _) _ (ρ*δ),
        sum_add_distrib, ← sum_mul, dist, one_mul]
    _ ≤ _ := by
      linarith only [mul_le_mul_of_nonneg_left low (show 0 ≤ ρ+1 by positivity)]

#print axioms row
#print axioms mean

end Spread
