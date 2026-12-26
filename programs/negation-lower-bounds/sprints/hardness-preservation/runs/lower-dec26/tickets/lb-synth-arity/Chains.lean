import Mathlib.Topology.MetricSpace.Pseudo.Defs
import Mathlib.Algebra.Order.BigOperators.Group.List
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/- A word of increments consists of one contiguous interval per chain,
concatenated in a fixed order. A block of k adjacent increments must
have total at least C. This file checks the uniform bound on the
distortion, with every quantity multiplied by C. -/
open Finset
namespace ThresholdChains

theorem blocks (k : ℕ) (hk : 1 ≤ k) (C : ℝ) (hc : 0 ≤ C) (w : List ℝ)
    (nonneg : ∀ a ∈ w, 0 ≤ a)
    (windows : ∀ j : ℕ, j + k ≤ w.length → C ≤ ((w.drop j).take k).sum) :
    (w.length:ℝ)*C - k*w.sum ≤ (k-1:ℕ)*C := by
  by_cases short : w.length < k
  · have le : (w.length:ℝ) ≤ ((k-1:ℕ):ℝ) := by exact_mod_cast (show w.length ≤ k-1 by omega)
    have pos : 0 ≤ w.sum := List.sum_nonneg nonneg
    exact sub_le_self _ (mul_nonneg (Nat.cast_nonneg _) pos) |>.trans
      (mul_le_mul_of_nonneg_right le hc)
  have first : C ≤ (w.take k).sum := by simpa using windows 0 (by omega)
  have rest : ∀ x ∈ w.drop k, 0 ≤ x :=
    fun x hx => nonneg x (List.mem_of_mem_drop hx)
  have later : ∀ j : ℕ, j + k ≤ (w.drop k).length →
      C ≤ (((w.drop k).drop j).take k).sum := by
    intro j h
    rw [List.length_drop] at h
    rw [List.drop_drop]
    apply windows
    omega
  have tail := blocks k hk C hc (w.drop k) rest later
  have add : (w.take k).sum + (w.drop k).sum = w.sum := by
    rw [← List.sum_append, List.take_append_drop]
  have len : (w.length:ℝ) = k + ((w.drop k).length : ℝ) := by
    exact_mod_cast (show w.length = k + (w.drop k).length by simp; omega)
  rw [len, ← add]
  linarith [mul_le_mul_of_nonneg_left first (Nat.cast_nonneg (α := ℝ) k)]
termination_by w.length
decreasing_by simp only [List.length_drop]; omega

/-- Use one maximizing interval ending at the chosen level per group.
Its sum of weights and total length are the two statistics needed
from the concatenation. -/
theorem distortion {r : ℕ} (k : ℕ) (hk : 1 ≤ k) (C : ℝ) (hc : 0 ≤ C)
    (w : List ℝ) (nonneg : ∀ a ∈ w, 0 ≤ a)
    (windows : ∀ j : ℕ, j + k ≤ w.length → C ≤ ((w.drop j).take k).sum)
    (q p : Fin r → ℕ) (u v z : Fin r → ℝ)
    (len : (w.length:ℝ) = ∑ i, ((q i:ℝ) - p i))
    (total : w.sum = ∑ i, (u i - v i))
    (chosen : ∀ i, z i = k * v i - C * p i)
    (maximal : ∀ i, k * u i - C * q i ≤ z i) :
    let E := ∑ i, (C * q i + z i - k * u i)
    0 ≤ E ∧ E ≤ (k-1:ℕ)*C := by
  dsimp
  constructor
  · exact sum_nonneg fun i _ => by linarith [maximal i]
  have h := blocks k hk C hc w nonneg windows
  rw [len,total,sum_mul,mul_sum,← sum_sub_distrib] at h
  refine le_trans (le_of_eq ?_) h
  refine sum_congr rfl fun i _ => ?_
  rw [chosen]
  ring

#print axioms blocks
#print axioms distortion
end ThresholdChains
