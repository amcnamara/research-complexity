import Mathlib.Tactic.Ring
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Group.List.Basic

/-! Local algebra in the sequential block calculation. -/
namespace OrderingBlocks

/-- The failure at a given index is guarded by all earlier successes. -/
def failures : List ℤ → ℤ
  | [] => 0
  | a :: as => (1-a) + a * failures as

/-- Applies to the lists of star sums and to the final comparisons. -/
theorem complete (as : List ℤ) : failures as + as.prod = 1 := by
  induction as with
  | nil => simp [failures]
  | cons a as ih =>
    simp only [failures, List.prod_cons]
    rw [add_assoc, ← mul_add, ih, mul_one, sub_add_cancel]

/-- The coefficient of P after counting winners in k blocks of total size n. -/
theorem terminals (as : List ℤ) (s : ℤ) :
    (as.map (fun a => s - a)).sum = (as.length : ℤ) * s - as.sum := by
  induction as with
  | nil => simp
  | cons a as ih =>
    simp only [List.map_cons, List.sum_cons, List.length_cons, ih, Nat.cast_add, Nat.cast_one]
    ring

/-- Normalized sum of sequential costs after retaining only the first blocks
    whose remaining size exceeds the fixed cutoff. -/
theorem charge (q : ℕ → ℝ) (w : ℕ → ℝ) (m : ℕ)
    (h : ∀ i < m, q i + w (i+1) ≤ w i) :
    (∑ i ∈ Finset.range m, q i) + w m ≤ w 0 := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Finset.sum_range_succ, add_assoc]
    exact (add_le_add_left (h m (Nat.lt_succ_self m)) _).trans
      (ih fun i hi => h i (Nat.lt_succ_of_lt hi))

end OrderingBlocks

#print axioms OrderingBlocks.complete
#print axioms OrderingBlocks.terminals
#print axioms OrderingBlocks.charge
