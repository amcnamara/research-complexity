import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Ring.Nat

/- After identifying equal work columns, encode each remaining distinct
   binary column as a natural with a leading one. The input stays separate. -/
namespace Rate
open Finset

theorem columns (s : Finset ℕ) (len : ℕ → ℕ) (L k : ℕ)
    (codes : ∀ x ∈ s, x < 2^(len x + 1))
    (total : ∑ x ∈ s, len x ≤ k) :
    (s.card+1)*L ≤ 4*k + (2^(L/4+1)+1)*L := by
  let small := s.filter (fun x => 4*len x < L)
  have sub : small ⊆ range (2^(L/4+1)) := by
    intro x hx
    obtain ⟨mem, h⟩ := mem_filter.mp hx
    exact mem_range.mpr ((codes x mem).trans_le
      (Nat.pow_le_pow_right (by decide) (by omega)))
  have low : small.card ≤ 2^(L/4+1) := by
    simpa only [card_range] using card_le_card sub
  have part : s.card*L ≤ 4*k + small.card*L := by
    calc
      s.card*L = ∑ _x ∈ s, L := by rw [sum_const, nsmul_eq_mul, Nat.cast_id]
      _ ≤ ∑ x ∈ s, (4*len x + if 4*len x < L then L else 0) := by
        apply sum_le_sum
        intro i _
        split <;> omega
      _ = 4*(∑ x ∈ s, len x) + small.card*L := by
        rw [sum_add_distrib, ← mul_sum, ← sum_filter, sum_const, nsmul_eq_mul, Nat.cast_id]
      _ ≤ 4*k + small.card*L := by omega
  have aux := Nat.mul_le_mul_right L low
  rw [Nat.add_mul, Nat.add_mul, Nat.one_mul]
  omega

-- The square of the alphabet size after removing unused non-input symbols
-- is bounded by a constant multiple of the total unary index charge.
theorem symbols (n k L : ℕ) (price : n*n ≤ 2*k) :
    2*(L*n) ≤ L*L + 2*k := by
  have h : L*n + L*n ≤ L*L + n*n := by
    rcases le_total n L with h | h
    · have p := Nat.mul_le_mul_right (L-n) h
      rw [Nat.mul_sub, Nat.mul_sub, Nat.mul_comm n L] at p
      have aux := Nat.mul_le_mul_left n h
      have upper := Nat.mul_le_mul_left L h
      rw [Nat.mul_comm n L] at aux
      omega
    · have p := Nat.mul_le_mul_right (n-L) h
      rw [Nat.mul_sub, Nat.mul_sub, Nat.mul_comm n L] at p
      have aux := Nat.mul_le_mul_left L h
      have upper := Nat.mul_le_mul_right n h
      omega
  omega

#print axioms columns
#print axioms symbols
end Rate
