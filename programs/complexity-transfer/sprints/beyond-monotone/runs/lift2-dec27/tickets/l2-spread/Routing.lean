import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring

namespace Routing
open Finset

/-- The number of cut tests that pass, starting at threshold zero and
using the true answer at the tie. -/
theorem tie (p M : ℕ) (lt : p < M) (y : Bool) :
    ∑ a ∈ range M, (if a < p ∨ (a = p ∧ y = true) then 1 else 0 : ℕ) =
      p + y.toNat := by
  have one (m : ℕ) (hm : m ≤ M) :
      ∑ a ∈ range M, (if a < m then 1 else 0 : ℕ) = m := by
    have eq : (range M).filter (fun a => a < m) = range m := by
      ext a
      simp only [mem_filter, mem_range]
      omega
    rw [← sum_filter, eq, sum_const, card_range, nsmul_eq_mul, Nat.cast_id, mul_one]
  cases y
  · simpa using one p (by omega)
  · have h (a : ℕ) : a < p ∨ a = p ↔ a < p+1 := by omega
    simpa [h] using one (p+1) lt

/-- Translate a sum over consecutive padding weights by one. -/
theorem slide (g : ℕ → ℕ) (j m : ℕ) :
    (∑ t ∈ range m, g (j+1+t)) + g j =
    (∑ t ∈ range m, g (j+t)) + g (j+m) := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ, sum_range_succ, show j+1+m = j+(m+1) by omega]
    omega

/-- The cancellation upper bound over any d shifts. -/
theorem drift (g : ℕ → ℕ) (M : ℕ) (bound : ∀ i, g i ≤ M) (j m d : ℕ) :
    (∑ t ∈ range m, g (j+d+t)) ≤ (∑ t ∈ range m, g (j+t)) + d*M := by
  induction d with
  | zero => simp
  | succ d ih =>
    rw [Nat.succ_mul, show j+d.succ = j+d+1 by omega]
    have s := slide g (j+d) m
    have b := bound (j+d+m)
    omega

/-- Common denominators are cleared. The shifted amounts are
nonnegative on all branches. Every winning branch costs at least a. -/
theorem fraction (N a b : ℕ) (hit : Finset ℕ) (x : ℕ → ℕ)
    (sub : hit ⊆ range N) (ok : ∀ i ∈ hit, a ≤ x i)
    (avg : ∑ i ∈ range N, x i ≤ b*N) :
    hit.card * a ≤ b*N := by
  calc
    hit.card * a = ∑ _i ∈ hit, a := by rw [sum_const, nsmul_eq_mul, Nat.cast_id]
    _ ≤ ∑ i ∈ hit, x i := sum_le_sum ok
    _ ≤ ∑ i ∈ range N, x i := sum_le_sum_of_subset sub
    _ ≤ b*N := avg

/-- No independence assumption. Counts can include all completions
of successful prefixes on the fixed finite injection space. -/
theorem successive (N a b : ℕ) (good : ℕ → ℕ) (start : good 0 ≤ N)
    (step : ∀ i, a * good (i+1) ≤ b * good i) (i : ℕ) :
    a^i * good i ≤ b^i * N := by
  induction i with
  | zero => simpa using start
  | succ i ih =>
    calc
      a^(i+1) * good (i+1) = a^i * (a * good (i+1)) := by ring
      _ ≤ a^i * (b * good i) := Nat.mul_le_mul_left _ (step i)
      _ = b * (a^i * good i) := by ring
      _ ≤ b * (b^i * N) := Nat.mul_le_mul_left _ ih
      _ = b^(i+1) * N := by ring

#print axioms tie
#print axioms slide
#print axioms drift
#print axioms fraction
#print axioms successive
end Routing
