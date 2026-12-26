import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CrossingRepair
open Finset

/-- At each central index j choose a residual from that index's current
demand. Assume the greedy procedure leaves a value less than K. The
larger terms it spends need not be multiples of K. W only accounts for
charges sent strictly forward. -/
theorem payLater (n K C : ℕ) (P : ℕ → ℕ) (W rem : ℕ → ℕ → ℕ)
    (small : ∀ j v, rem j v < K) (available : ∀ j v, rem j v ≤ v)
    (bounded : ∀ i j, i < j → j < n → W i j ≤ C)
    (slack : ∀ j < n, j * (K * C) ≤ P j) :
    ∃ demand : ℕ → ℕ, ∀ j < n,
      demand j + ∑ i ∈ range j, rem i (demand i) * W i j = P j ∧
      rem j (demand j) ≤ demand j := by
  induction n with
  | zero => exact ⟨fun _ => 0, by simp⟩
  | succ n ih =>
    obtain ⟨D, hD⟩ := ih (fun i j ij jn => bounded i j ij (by omega))
      (fun j jn => slack j (by omega))
    let spent := ∑ i ∈ range n, rem i (D i) * W i n
    have le : spent ≤ P n := by
      calc
        spent ≤ ∑ _i ∈ range n, K * C := by
          refine sum_le_sum fun i hi => ?_
          exact Nat.mul_le_mul (small _ _).le (bounded i n (mem_range.mp hi) (by omega))
        _ = n * (K * C) := by simp
        _ ≤ P n := slack n (by omega)
    let A (i : ℕ) := if i = n then P n - spent else D i
    refine ⟨A, fun j hj => ⟨?_, available _ _⟩⟩
    have old : (∑ i ∈ range j, rem i (A i) * W i j) =
        ∑ i ∈ range j, rem i (D i) * W i j := by
      refine sum_congr rfl fun i hi => ?_
      have lt := mem_range.mp hi
      simp [A, show i ≠ n by omega]
    rw [old]
    by_cases eq : j = n
    · subst j
      have here : A n = P n - spent := by simp [A]
      rw [here]
      exact Nat.sub_add_cancel le
    · have here : A j = D j := if_neg eq
      rw [here]
      exact (hD j (by omega)).1

/-- The identity for the two half sizes. The factor (1+z) from
two adjacent ranks when the sizes differ by one is essential. -/
theorem twoClasses (x A B : ℕ) (le : A ≤ B) (z : ℤ) :
    z^x * (1+z)^(B-A) * (1+z)^A = z^x * (1+z)^B := by
  rw [mul_assoc, ← pow_add, Nat.sub_add_cancel le]

#print axioms payLater
#print axioms twoClasses
end CrossingRepair
