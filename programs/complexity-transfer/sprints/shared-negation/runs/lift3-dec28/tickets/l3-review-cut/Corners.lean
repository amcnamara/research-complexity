import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
open Finset

namespace JointCut

/-- Shifting a prefix window leaves only two strips. -/
theorem strip (f : ℕ → ℤ) (n r : ℕ) :
    ∑ i ∈ range n, (f (r+i) - f i) = ∑ j ∈ range r, (f (n+j) - f j) := by
  rw [sum_sub_distrib, sum_sub_distrib]
  have a := sum_range_add f r n
  have b := sum_range_add f n r
  rw [Nat.add_comm r n] at a
  linarith

/-- Sum the diagonal corner gaps of h rows with n candidate centers.
The horizontal displacement r can exceed n. -/
theorem telescope (F : ℕ → ℕ → ℤ) (h n r : ℕ) :
    (∑ t ∈ range h, ∑ i ∈ range n, (F t (r+i) - F (t+1) i)) =
    (∑ t ∈ range h, ∑ j ∈ range r, (F t (n+j) - F t j)) +
    ∑ i ∈ range n, (F 0 i - F h i) := by
  have v : (∑ t ∈ range h, ∑ i ∈ range n, (F t i - F (t+1) i)) =
      ∑ i ∈ range n, (F 0 i - F h i) := by
    rw [sum_comm]
    exact sum_congr rfl fun i _ => sum_range_sub' (fun t => F t i) h
  rw [← v, ← sum_add_distrib]
  apply sum_congr rfl
  intro t _
  rw [← strip, ← sum_add_distrib]
  exact sum_congr rfl fun _ _ => by ring

private theorem uniform {f : ℕ → ℤ} {n : ℕ} {m : ℤ} (le : ∀ i < n, f i ≤ m) :
    ∑ i ∈ range n, f i ≤ n*m := by
  simpa using sum_le_card_nsmul (range n) f m (fun i hi => le i (mem_range.mp hi))

/-- A separated-center bound enters only in the term h*cap.
The corner budget is additive and does not pay the transcript length. -/
theorem trade (F : ℕ → ℕ → ℤ) (h n r : ℕ) (m cap : ℤ)
    (box : ∀ t i, 0 ≤ F t i ∧ F t i ≤ m)
    (ord : ∀ t < h, ∀ i < n, F (t+1) i ≤ F t (r+i))
    (packing : ∀ t < h,
      (∑ i ∈ range n, if F t (r+i) = F (t+1) i then (1:ℤ) else 0) ≤ cap) :
    (h:ℤ)*n ≤ h*cap + ((n:ℤ) + h*r)*m := by
  have row (t : ℕ) (ht : t ∈ range h) :
      (n:ℤ) ≤ cap + ∑ i ∈ range n, (F t (r+i) - F (t+1) i) := by
    have good := packing t (mem_range.mp ht)
    apply le_trans _ (add_le_add good le_rfl)
    rw [← sum_add_distrib]
    have count : (n:ℤ) = ∑ _i ∈ range n, (1:ℤ) := by simp
    rw [count]
    apply sum_le_sum
    intro i hi
    have o := ord t (mem_range.mp ht) i (mem_range.mp hi)
    split <;> omega
  have rows := sum_le_sum row
  rw [sum_const, card_range, nsmul_eq_mul, sum_add_distrib, sum_const,
      card_range, nsmul_eq_mul, telescope] at rows
  have sides : (∑ t ∈ range h, ∑ j ∈ range r, (F t (n+j) - F t j)) ≤
      (h:ℤ)*((r:ℤ)*m) := by
    exact uniform fun t _ => uniform fun j _ =>
      (sub_le_self _ (box t j).1).trans (box t (n+j)).2
  have ends : (∑ i ∈ range n, (F 0 i - F h i)) ≤ (n:ℤ)*m :=
    uniform fun i _ => (sub_le_self _ (box h i).1).trans (box 0 i).2
  linarith

#print axioms strip
#print axioms telescope
#print axioms trade
end JointCut
