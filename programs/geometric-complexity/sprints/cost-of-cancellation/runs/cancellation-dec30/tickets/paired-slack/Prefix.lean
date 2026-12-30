import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PairedSlack

/-- A deterministic version of integrating the threshold prefixes.
S is the excess on each prefix. The final term holds the remaining
weight at the common upper bound. -/
theorem prefixBound (S w : ℕ → ℝ) (K : ℝ) (n : ℕ)
    (h : ∀ i ≤ n, S i ≤ K) (dec : ∀ i < n, w (i+1) ≤ w i) :
    (∑ i ∈ Finset.range n, w i * (S (i+1) - S i)) +
      w n * (K - S n) ≤ w 0 * (K - S 0) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have prev := ih (fun i hi => h i (Nat.le.step hi))
      (fun i hi => dec i (Nat.lt.step hi))
    have step := mul_le_mul_of_nonneg_right (dec n (Nat.lt_succ_self n))
      (sub_nonneg.mpr (h (n+1) (le_refl _)))
    rw [Finset.sum_range_succ]
    linarith only [prev, step]

/-- The column weight g can be arbitrarily large. The row factor f
is sorted once, independently of g. -/
theorem capProduct (S f : ℕ → ℝ) (K g : ℝ) (n : ℕ)
    (h : ∀ i ≤ n, S i ≤ K) (zero : S 0 = 0)
    (dec : ∀ i < n, f (i+1) ≤ f i)
    (hf : ∀ i, 0 ≤ f i) (hg : 0 ≤ g) :
    (∑ i ∈ Finset.range n, min (f i * g) 1 * (S (i+1) - S i)) ≤ K := by
  have hk : 0 ≤ K := zero ▸ h 0 (Nat.zero_le _)
  have e := prefixBound S (fun i => min (f i * g) 1) K n h
    (fun i hi => min_le_min (mul_le_mul_of_nonneg_right (dec i hi) hg) (le_refl _))
  rw [zero, sub_zero] at e
  have rem := mul_nonneg (le_min (mul_nonneg (hf n) hg) zero_le_one)
    (sub_nonneg.mpr (h n (le_refl _)))
  have first := mul_le_mul_of_nonneg_right (min_le_right (f 0 * g) 1) hk
  linarith only [rem, first, e]

/-- Summing capped products treats the two layers asymmetrically. -/
theorem capSum {ι : Type*} (s : Finset ι) (f : ι → ℝ)
    (hf : ∀ i, 0 ≤ f i) :
    min (∑ i ∈ s, f i) 1 ≤ ∑ i ∈ s, min (f i) 1 ∧
    (∑ i ∈ s, min (f i) 1) ≤ ∑ i ∈ s, f i := by
  classical
  constructor
  · by_cases small : ∀ i ∈ s, f i ≤ 1
    · have eq : (∑ i ∈ s, min (f i) 1) = ∑ i ∈ s, f i :=
        Finset.sum_congr rfl fun i hi => min_eq_left (small i hi)
      rw [eq]
      exact min_le_left _ _
    · have ex : ∃ i ∈ s, 1 < f i := by
        by_contra h
        exact small fun i hi => le_of_not_gt fun hgt => h ⟨i, hi, hgt⟩
      obtain ⟨i, hi, hgt⟩ := ex
      have one := Finset.single_le_sum
        (f := fun j => min (f j) 1)
        (fun j _ => le_min (hf j) zero_le_one) hi
      change min (f i) 1 ≤ ∑ j ∈ s, min (f j) 1 at one
      rw [min_eq_right hgt.le] at one
      exact (min_le_right _ _).trans one
  · exact Finset.sum_le_sum fun i _ => min_le_left _ _

#print axioms prefixBound
#print axioms capProduct
#print axioms capSum

end PairedSlack
