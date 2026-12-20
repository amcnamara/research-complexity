import Mathlib.Combinatorics.SetFamily.Shatter
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace JointSlabs
open Finset
variable {ι : Type*} [DecidableEq ι]

/-- An immediate use of the library's shattering inequality, with no
assumption that the family is closed under any operation. -/
theorem trace (F : Finset (Finset ι)) (d : ℕ)
    (h : #{s ∈ F.shatterer | #s < d} < #F) :
    ∃ s, F.Shatters s ∧ d ≤ #s := by
  by_contra! hn
  have e : {s ∈ F.shatterer | #s < d} = F.shatterer := by
    exact filter_true_of_mem (fun s hs => hn s (mem_shatterer.mp hs))
  rw [e] at h
  exact (not_le_of_gt h) (card_le_card_shatterer F)

/-- Fix the coefficients outside s. Their contribution is t x and
may vary with the point, but cancels between the two slab tests. -/
theorem diameter (F : Finset (Finset ι)) (s : Finset ι)
    (a b : ι → ℝ) (t : Finset ι → ℝ) (w : ℝ) (hs : F.Shatters s)
    (ha : ∀ x ∈ F, t x + (∑ i ∈ s, if i ∈ x then a i else -a i) ≤ w)
    (hb : ∀ x ∈ F, -w ≤ t x + (∑ i ∈ s, if i ∈ x then b i else -b i)) :
    ∑ i ∈ s, |a i - b i| ≤ 2*w := by
  obtain ⟨x, hx, he⟩ := hs (filter_subset (fun i => b i ≤ a i) s)
  have e : ∑ i ∈ s, |a i - b i| =
      (∑ i ∈ s, if i ∈ x then a i else -a i) -
      (∑ i ∈ s, if i ∈ x then b i else -b i) := by
    rw [← sum_sub_distrib]
    apply sum_congr rfl
    intro i hi
    have hi' : i ∈ x ↔ b i ≤ a i := by
      have hi'' : i ∈ s ∩ x ↔ i ∈ {j ∈ s | b j ≤ a j} := by rw [he]
      simpa [hi] using hi''
    by_cases h : b i ≤ a i
    · simp [hi'.mpr h, abs_of_nonneg (sub_nonneg.mpr h)]
    · simp [mt hi'.mp h, abs_of_neg (sub_neg.mpr (lt_of_not_ge h))]
      linarith
  rw [e]
  linarith [ha x hx, hb x hx]

theorem count (n h : ℝ) (hh : 0 ≤ h) :
    n*(n+1)-(n-h)*(n-h-1) ≤ 2*n*h+2*n := by nlinarith

#print axioms trace
#print axioms diameter
#print axioms count
end JointSlabs
