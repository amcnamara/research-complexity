import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- Numerical steps in phase.md and words.md. The laws, the interpretation of
   the edge array, and the logarithmic estimates are external. -/
namespace RealizeChoices

open Finset

/-- The source minus target equation on the observed phase alphabet gives
    the usual bound for a truncated directed distance, even with cycles. -/
theorem distance_bound {V : Type} [Fintype V] [DecidableEq V]
    (x y : V) (w : V → V → ℝ) (d : V → ℝ)
    (nonneg : ∀ i j, 0 ≤ w i j)
    (div : ∀ i, ∑ j, w i j - ∑ j, w j i =
      (if i = x then (1 : ℝ) else 0) - (if i = y then 1 else 0))
    (step : ∀ i j, 0 < w i j → d j ≤ d i + 1) :
    d y - d x ≤ ∑ i, ∑ j, w i j := by
  have h : ∀ i j, w i j * d j - w i j * d i ≤ w i j := by
    intro i j
    rcases (nonneg i j).eq_or_lt with he | hp
    · simp [← he]
    · have hh := mul_le_mul_of_nonneg_left (step i j hp) hp.le
      linarith
  have ht := sum_le_sum (s := univ) fun i _ =>
    sum_le_sum (s := univ) fun j _ => h i j
  simp only [sum_sub_distrib] at ht
  rw [sum_comm (f := fun i j => w i j * d j)] at ht
  have hdiv := congrArg (fun f : V → ℝ => ∑ i, f i * d i) (funext div)
  simp only [sub_mul, sum_mul, sum_sub_distrib, ite_mul, zero_mul, one_mul,
    sum_ite_eq', mem_univ, if_true] at hdiv
  linarith

/-- After separation, exact increments telescope even if the first
    short path obtained by the distance argument was not unique. -/
theorem time_eq_mass {V : Type} [Fintype V] [DecidableEq V]
    (x y : V) (w : V → V → ℝ) (t : V → ℝ)
    (nonneg : ∀ i j, 0 ≤ w i j)
    (div : ∀ i, ∑ j, w i j - ∑ j, w j i =
      (if i = x then (1 : ℝ) else 0) - (if i = y then 1 else 0))
    (zero : t x = 0)
    (step : ∀ i j, 0 < w i j → t j = t i + 1) :
    t y = ∑ i, ∑ j, w i j := by
  have h : ∀ i j, w i j * t j - w i j * t i = w i j := by
    intro i j
    rcases (nonneg i j).eq_or_lt with he | hp
    · simp [← he]
    · rw [step i j hp]
      ring
  have ht := sum_congr (s₁ := univ) rfl fun i _ =>
    sum_congr (s₁ := univ) rfl fun j _ => h i j
  simp only [sum_sub_distrib] at ht
  rw [sum_comm (f := fun i j => w i j * t j)] at ht
  have hdiv := congrArg (fun f : V → ℝ => ∑ i, f i * t i) (funext div)
  simp only [sub_mul, sum_mul, sum_sub_distrib, ite_mul, zero_mul, one_mul,
    sum_ite_eq', mem_univ, if_true] at hdiv
  linarith

/-- A gap after the prefix occurrence that overlaps it with period z
    gives the same next letter as the short period g. -/
theorem default_letter {α : Type} {p z g i : ℕ} (u w : ℕ → α)
    (hg : 0 < g) (hz : 0 < z) (small : z + g ≤ p)
    (per : ∀ j, j + g < p → u j = u (j + g))
    (first : ∀ j, j < p → w (i+j) = u j)
    (second : ∀ j, j < p → w (i+z+j) = u j) :
    w (i+p) = u (p-g) := by
  have hp : ∀ j, j+z < p → u j = u (j+z) := by
    intro j hj
    rw [← first _ hj, ← second _ (show j < p by omega)]
    congr 1
    omega
  calc
    w (i+p) = w (i+z+(p-z)) := by congr 1; omega
    _ = u (p-z) := second _ (by omega)
    _ = u (p-z-g) := by
      have h := per (p-z-g) (by omega)
      rw [show p-z-g+g = p-z by omega] at h
      exact h.symm
    _ = u (p-g) := by
      have h := hp (p-z-g) (by omega)
      rw [show p-z-g+z = p-g by omega] at h
      exact h

/-- Three exceptional occurrences cannot fit in an interval of spread p.
    The hypothesis gap uses minimality of g and default_letter. -/
theorem at_most_two {p g a b c : ℕ} (ab : a < b) (bc : b < c)
    (span : c ≤ a+p)
    (gap₁ : g ≤ b-a ∧ p < b-a+g)
    (gap₂ : g ≤ c-b ∧ p < c-b+g) : False := by
  omega

#print axioms distance_bound
#print axioms time_eq_mass
#print axioms default_letter
#print axioms at_most_two
end RealizeChoices
