import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.Linarith

/-! Rounding log orders with one-sided errors on the individual bits. -/
open Finset

namespace PackingWeights

variable {R : Type} [Field R] [LinearOrder R] [IsStrictOrderedRing R]

/-- Ordered subset weights can approximate from below with the largest
single gap. In particular the errors need not be summed across bits. -/
theorem fill (w : ℕ → R) (m : ℕ) (D : R) (hd : 0 ≤ D)
    (gaps : ∀ i < m, w i ≤ (∑ j ∈ range i, w j) + D)
    (x : R) (lo : 0 ≤ x) (hi : x ≤ ∑ i ∈ range m, w i) :
    ∃ S ⊆ range m, (∑ i ∈ S, w i) ≤ x ∧ x ≤ (∑ i ∈ S, w i) + D := by
  induction m generalizing x with
  | zero =>
    simp only [range_zero, sum_empty] at hi
    exact ⟨∅, empty_subset _, by simpa, by rw [sum_empty]; exact hi.trans (by simpa)⟩
  | succ m ih =>
    have prev := ih (fun i h => gaps i (by omega))
    rw [sum_range_succ] at hi
    rw [range_add_one]
    by_cases small : x ≤ ∑ i ∈ range m, w i
    · obtain ⟨S, sub, a, b⟩ := prev _ lo small
      exact ⟨S, sub.trans (subset_insert ..), a, b⟩
    by_cases take : w m ≤ x
    · obtain ⟨S, sub, a, b⟩ := prev (x - w m) (by linarith) (by linarith)
      have fresh : m ∉ S := fun h => notMem_range_self (sub h)
      refine ⟨insert m S, insert_subset_insert m sub, ?_, ?_⟩ <;>
        rw [sum_insert fresh] <;> linarith
    · exact ⟨range m, subset_insert .., le_of_not_ge small, (le_of_not_ge take).trans
        (gaps m (by omega))⟩

theorem binary (w : ℕ → R) (m : ℕ) (c E : R) (hc : 0 ≤ c) (he : 0 ≤ E)
    (bounds : ∀ i < m, c * 2^i ≤ w i ∧ w i ≤ c * 2^i + E)
    (x : R) (lo : 0 ≤ x) (hi : x ≤ c * (2^m - 1)) :
    ∃ S ⊆ range m, (∑ i ∈ S, w i) ≤ x ∧ x ≤ (∑ i ∈ S, w i) + (c + E) := by
  have lower (i : ℕ) (h : i ≤ m) : c * (2^i - 1) ≤ ∑ j ∈ range i, w j := by
    induction i with
    | zero => simp
    | succ i ih =>
      rw [pow_succ, sum_range_succ]
      linarith [(bounds i h).1, ih (by omega)]
  apply fill w m _ (add_nonneg hc he) _ x lo (hi.trans (lower m le_rfl))
  intro i h
  linarith [(bounds i h).2, lower i h.le]

#print axioms binary
end PackingWeights
