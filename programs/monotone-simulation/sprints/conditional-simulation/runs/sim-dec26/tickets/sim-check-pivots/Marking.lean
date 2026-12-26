import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace PivotalCheck
open Finset

variable {Ω I X : Type}

/-- A separate bound for each index controls the expected total number
of failures. Different indices can inspect exactly the same random bits. -/
theorem expected_count (s : Finset Ω) (p : Ω → ℝ) (A : Finset I)
    (bad : I → Ω → Bool) (b : ℝ)
    (each : ∀ i ∈ A, (∑ w ∈ s, if bad i w then p w else 0) ≤ b) :
    (∑ w ∈ s, p w * ((A.filter fun i => bad i w).card : ℝ)) ≤ (A.card : ℝ)*b := by
  have h := sum_le_sum (s := A) each
  rw [sum_comm, sum_const, nsmul_eq_mul] at h
  refine le_trans (le_of_eq (sum_congr rfl ?_)) h
  intro w _
  rw [← sum_filter, sum_const, nsmul_eq_mul, mul_comm]

/-- I indexes the dimension test and all support tests. X indexes the
family of words, with no bound in terms of the number of tests.
The same marking meets every test and loses less than half the words. -/
theorem one_mark (s : Finset Ω) (p : Ω → ℝ)
    (tests : Finset I) (words : Finset X) (nonempty : words.Nonempty)
    (bad : I → Ω → Bool) (lost : X → Ω → Bool)
    (a b : ℝ) (pos : ∀ w ∈ s, 0 ≤ p w) (norm : ∑ w ∈ s, p w = 1)
    (upper : ∀ i ∈ tests, (∑ w ∈ s, if bad i w then p w else 0) ≤ a)
    (lower : ∀ x ∈ words, (∑ w ∈ s, if lost x w then p w else 0) ≤ b)
    (budget : (tests.card : ℝ)*a + 2*b < 1) :
    ∃ w ∈ s, (∀ i ∈ tests, bad i w = false) ∧
      2 * (words.filter fun x => lost x w).card < words.card := by
  have ha := expected_count s p tests bad a upper
  have hb := expected_count s p words lost b lower
  have hw : (0 : ℝ) < words.card := by exact_mod_cast card_pos.mpr nonempty
  by_contra! fail
  have pointwise (w : Ω) (h : w ∈ s) :
      (words.card : ℝ)*p w ≤
        (words.card : ℝ)*(p w*((tests.filter fun i => bad i w).card : ℝ)) +
        2*(p w*((words.filter fun x => lost x w).card : ℝ)) := by
    have pp := pos w h
    by_cases ok : ∀ i ∈ tests, bad i w = false
    · have hfail : (words.card : ℝ) ≤ 2*((words.filter fun x => lost x w).card : ℝ) := by
        exact_mod_cast fail w h ok
      have zero : 0 ≤ (words.card : ℝ)*(p w*((tests.filter fun i => bad i w).card : ℝ)) :=
        by positivity
      linarith [mul_le_mul_of_nonneg_right hfail pp]
    · push_neg at ok
      obtain ⟨i, hi, e⟩ := ok
      have ht : 1 ≤ ((tests.filter fun j => bad j w).card : ℝ) := by
        have hit : 0 < (tests.filter fun j => bad j w).card :=
          card_pos.mpr ⟨i, mem_filter.mpr ⟨hi, by simpa using e⟩⟩
        exact_mod_cast hit
      have zero : 0 ≤ p w*((words.filter fun x => lost x w).card : ℝ) := by positivity
      linarith [mul_le_mul_of_nonneg_left ht (mul_nonneg hw.le pp)]
  have total := sum_le_sum (s := s) pointwise
  rw [← mul_sum, norm, sum_add_distrib, ← mul_sum, ← mul_sum] at total
  linarith [mul_le_mul_of_nonneg_left ha hw.le, mul_lt_mul_of_pos_left budget hw]

#print axioms expected_count
#print axioms one_mark
end PivotalCheck
