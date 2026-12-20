import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace PartialExchange
open Finset

/-- Integrating the sorted-weight prefix inequalities against successive drops.
Short prefixes are paid for by the mass of the first j places. -/
theorem layers {ι : Type*} (s : Finset ι) (gap hits kept first : ι → ℝ)
    (hgap : ∀ i ∈ s, 0 ≤ gap i)
    (prefixBound : ∀ i ∈ s, 4 * hits i ≤ kept i + 4 * first i)
    (p : ℝ) (mass : ∑ i ∈ s, gap i * kept i ≤ p)
    (cap : 16 * ∑ i ∈ s, gap i * first i ≤ p) :
    16 * ∑ i ∈ s, gap i * hits i ≤ 5 * p := by
  have h := sum_le_sum (s := s) (fun i hi =>
    mul_le_mul_of_nonneg_left (prefixBound i hi) (hgap i hi))
  simp only [mul_add, mul_left_comm (gap _) 4, sum_add_distrib, ← mul_sum] at h
  linarith

/-- Combining the charge and the tree concentration bound. -/
theorem step (l demand heavy hit miss w cost : ℝ)
    (hw : 0 ≤ w) (hc : 0 ≤ cost) (hd : l/2 ≤ demand) (hh : heavy ≤ l/16)
    (hi : hit ≤ 64*w) (hm : miss ≤ 256*cost)
    (split : demand ≤ heavy + hit + miss) :
    l ≤ 2048*(w + cost) := by
  linarith

theorem recurrence (D : ℕ) (w : ℕ → ℝ) (a c : ℝ) (ha : 1 ≤ a) (hc : 0 ≤ c)
    (stepBound : ∀ i < D, w i ≤ a * (w (i+1) + c))
    (leaf : w D ≤ c) :
    w 0 ≤ (2*a)^D * c := by
  have aux (n i : ℕ) (h : i + n = D) : w i ≤ (2*a)^n * c := by
    induction n generalizing i with
    | zero => simpa [show i = D by omega] using leaf
    | succ n ih =>
      have h1 := ih (i+1) (by omega)
      have h2 : c ≤ (2*a)^n * c :=
        le_mul_of_one_le_left hc (one_le_pow₀ (by linarith))
      apply (stepBound i (by omega)).trans
      rw [pow_succ]
      nlinarith [mul_le_mul_of_nonneg_left (add_le_add h1 h2)
        (show 0 ≤ a by linarith)]
  exact aux D 0 (by omega)

#print axioms layers
#print axioms step
#print axioms recurrence
end PartialExchange
