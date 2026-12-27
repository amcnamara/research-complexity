import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-!
An operation makes one block deletion or adds one direction.
It starts marked and ends marked, after any required repairs.
loss is measured on the old marked space, before an addition.
debt is the rank of the intersection paid at a block deletion.
-/
namespace BinarySplit
open Finset

theorem one {added saved loss cost : ℕ}
    (bit : added ≤ 1) (sub : saved ≤ added)
    (del : added = 0 → cost ≤ loss)
    (inc : added = 1 → (saved = 1 ∧ cost = 0) ∨
      (cost ≥ 1 ∧ cost + 1 + saved ≤ loss + 1)) :
    added ≤ saved + loss ∧ cost ≤ loss := by
  rcases Nat.eq_zero_or_pos added with h|h
  · have := del h
    omega
  · have := inc (by omega)
    omega

theorem telescope (N B P R : ℕ)
    (v t added saved loss cost block debt : ℕ → ℕ)
    (v0 : v 0 = 0) (t0 : t 0 = R) (tn : t N = P)
    (vstep : ∀ i < N, v (i+1) + loss i = v i + saved i)
    (tstep : ∀ i < N, t (i+1) + debt i = t i + block i + cost i)
    (prices : ∀ i < N, added i ≤ saved i + loss i ∧ cost i ≤ loss i)
    (marks : (∑ i ∈ range N, loss i) + v N ≤ B)
    (direct : ∑ i ∈ range N, block i = P) :
    (∑ i ∈ range N, debt i) = R + ∑ i ∈ range N, cost i ∧
    (∑ i ∈ range N, debt i) ≤ R + B ∧ (∑ i ∈ range N, added i) ≤ 2*B := by
  have bal : ∀ n ≤ N,
      v n + (∑ i ∈ range n, loss i) = ∑ i ∈ range n, saved i ∧
      t n + (∑ i ∈ range n, debt i) =
        R + (∑ i ∈ range n, block i) + (∑ i ∈ range n, cost i) := by
    intro n
    induction n with
    | zero => simp [v0, t0]
    | succ n ih =>
      intro hn
      simp only [sum_range_succ]
      have := ih (by omega)
      have := vstep n hn
      have := tstep n hn
      omega
  have add : (∑ i ∈ range N, added i) ≤ ∑ i ∈ range N, (saved i + loss i) :=
    sum_le_sum fun i hi => (prices i (mem_range.mp hi)).1
  rw [sum_add_distrib] at add
  have repair : (∑ i ∈ range N, cost i) ≤ ∑ i ∈ range N, loss i :=
    sum_le_sum fun i hi => (prices i (mem_range.mp hi)).2
  have := bal N le_rfl
  omega

#print axioms one
#print axioms telescope
end BinarySplit
