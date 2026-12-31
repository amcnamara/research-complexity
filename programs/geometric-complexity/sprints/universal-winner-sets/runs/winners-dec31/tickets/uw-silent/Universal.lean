import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace UniversalPayments
open Finset

/-- One deterministic evaluation suffices for each of the k completions. -/
theorem compulsory {I U Y : Type*} [Fintype I] [Fintype U] [DecidableEq U]
    (other : I → Y → ℝ) (mass : U → Y → ℝ) (atom : U → Y)
    (loss coef : U → ℝ) (w : I → ℝ)
    (cn : ∀ u, 0 ≤ coef u) (pos : ∀ i y, 0 ≤ other i y) (wn : ∀ i, 0 ≤ w i)
    (pattern : ∀ i u v, 0 < other i (atom u) → 0 < other i (atom v))
    (unit : ∀ v u, mass v (atom u) = if v = u then 1 else 0)
    (winner : ∃ u, loss u = 0)
    (split : ∀ y, (∑ v, coef v * mass v y) + (∑ i, w i * other i y) =
        ∑ v, loss v * mass v y) :
    coef = loss ∧ ∀ y i, w i * other i y = 0 := by
  have at_atom (u : U) : coef u + (∑ i, w i * other i (atom u)) = loss u := by
    simpa [unit, sum_ite_eq'] using split (atom u)
  have nn (y : Y) (i : I) (_ : i ∈ (univ : Finset I)) :
      0 ≤ w i * other i y := mul_nonneg (wn i) (pos i y)
  obtain ⟨v, zero⟩ := winner
  have winzero : (∑ i, w i * other i (atom v)) = 0 := by
    have lower := sum_nonneg (nn (atom v))
    linarith [at_atom v, cn v]
  have same : coef = loss := by
    funext u
    have hz : (∑ i, w i * other i (atom u)) = 0 := by
      apply sum_eq_zero
      intro i hi
      rcases (pos i (atom u)).eq_or_lt with h | h
      · rw [← h, mul_zero]
      have z := (sum_eq_zero_iff_of_nonneg (nn (atom v))).mp winzero i hi
      rw [(mul_eq_zero.mp z).resolve_right (pattern i u v h).ne', zero_mul]
    simpa [hz] using at_atom u
  refine ⟨same, ?_⟩
  intro y i
  have hz : (∑ j, w j * other j y) = 0 :=
    add_left_cancel (by simpa only [same, add_zero] using split y :
      (∑ j, loss j * mass j y) + (∑ j, w j * other j y) = (∑ j, loss j * mass j y) + 0)
  exact (sum_eq_zero_iff_of_nonneg (nn y)).mp hz i (mem_univ _)

/-- Variable-mass contamination is dominated whenever either kind of
    leakage occurs. The loss bounds include both dimension and price norm. -/
theorem strict_gap (a b c d δ σ : ℝ) (hδ : 0 ≤ δ) (hσ : 0 ≤ σ)
    (hc : a < c) (hd : b < d) (leak : δ ≠ 0 ∨ σ ≠ 0) :
    a * δ + b * σ < c * δ + d * σ := by
  rcases leak with h | h
  · exact add_lt_add_of_lt_of_le (mul_lt_mul_of_pos_right hc (lt_of_le_of_ne hδ (Ne.symm h)))
      (mul_le_mul_of_nonneg_right hd.le hσ)
  · exact add_lt_add_of_le_of_lt (mul_le_mul_of_nonneg_right hc.le hδ)
      (mul_lt_mul_of_pos_right hd (lt_of_le_of_ne hσ (Ne.symm h)))

/-- Face union distributes over adding the same nonempty target.
    K is a set of branch indices whose scores tie for the maximum. -/
theorem switches {I E : Type*} [Add E] (K : Set I)
    (neg plus : I → Set E) (target : Set E)
    (faces : ∀ i ∈ K, ∀ x, x ∈ plus i ↔
       ∃ u ∈ target, ∃ q ∈ neg i, x = u + q) (x : E) :
    (∃ i ∈ K, x ∈ plus i) ↔
      ∃ u ∈ target, ∃ q, (∃ i ∈ K, q ∈ neg i) ∧ x = u + q := by
  constructor
  · rintro ⟨i, hi, hx⟩
    obtain ⟨u, hu, q, hq, rfl⟩ := (faces i hi x).mp hx
    exact ⟨u, hu, q, ⟨i, hi, hq⟩, rfl⟩
  · rintro ⟨u, hu, q, ⟨i, hi, hq⟩, rfl⟩
    exact ⟨i, hi, (faces i hi _).mpr ⟨u, hu, q, hq, rfl⟩⟩

theorem same_comparisons (r₀ q₀ r₁ q₁ h : ℝ) (hq₀ : r₀ = h + q₀)
    (hq₁ : r₁ = h + q₁) : r₀ ≤ r₁ ↔ q₀ ≤ q₁ := by
  rw [hq₀, hq₁, add_le_add_iff_left]

#print axioms compulsory
#print axioms strict_gap
#print axioms switches
#print axioms same_comparisons
end UniversalPayments
