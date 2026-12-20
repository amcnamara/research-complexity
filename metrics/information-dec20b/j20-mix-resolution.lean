import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Resolution
open Finset

/-- Given the trace bound one chosen column has leverage at most one third. -/
theorem small {ι : Type*} (S : Finset ι) (h : ι → ℝ) (d : ℕ)
    (card : S.card = 3*d) (hd : 0 < d) (trace : ∑ i ∈ S, h i ≤ (d : ℝ)) :
    ∃ i ∈ S, h i ≤ 1/3 := by
  by_contra! allLarge
  have hS : S.Nonempty := Finset.card_pos.mp (by rw [card]; omega)
  have bigger := Finset.sum_lt_sum_of_nonempty hS allLarge
  rw [sum_const, nsmul_eq_mul, card] at bigger
  push_cast at bigger
  linarith

/-- Local maximality for a single swap implies the exterior leverage bound. -/
theorem outside (a b c : ℝ) (ha : a ≤ 1/3) (hb : 0 ≤ b)
    (swap : (1-a)*(1+b)+c^2 ≤ 1) : b ≤ 1/2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr ha) (show (0:ℝ) ≤ 1+b by linarith),
    sq_nonneg c]

/-- Common slab incidences transfer through a jitter of low total energy. -/
theorem jitter {ι : Type*} (S : Finset ι) (a e : ι → ℝ) (W L : ℝ)
    (ha : ∀ i ∈ S, (a i)^2 ≤ W) (he : ∑ i ∈ S, (e i)^2 ≤ L) :
    ∑ i ∈ S, (a i + e i)^2 ≤ 2 * ((S.card : ℝ)*W + L) := by
  calc
    _ ≤ ∑ i ∈ S, 2 * (W+(e i)^2) := by
      apply Finset.sum_le_sum
      intro i hi
      nlinarith [ha i hi, sq_nonneg (a i - e i)]
    _ ≤ _ := by
      rw [← Finset.mul_sum, sum_add_distrib, sum_const, nsmul_eq_mul]
      linarith

#print axioms small
#print axioms outside
#print axioms jitter
end Resolution
