import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.Ring.Nat

/-! The proof in projection.md groups the shortened records by their tie
positions. In one group, signs before the respective stopping times are
prefix-free. Bits after the stopping time can be arbitrary. -/

namespace FiberCapacity

/-- Integral Kraft bound with a different residual budget at every word. -/
theorem packed {ι : Type} (budget : ℕ) (s : Finset ι)
    (bit : ι → ℕ → Bool) (depth residue : ι → ℕ)
    (sep : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → ∃ k < depth i, bit i k ≠ bit j k)
    (cost : ∀ i ∈ s, depth i + residue i ≤ budget) :
    (∑ i ∈ s, 2 ^ residue i) ≤ 2 ^ budget := by
  classical
  induction budget using Nat.strong_induction_on generalizing s bit depth with
  | h n ih =>
    by_cases leaf : ∃ i ∈ s, depth i = 0
    · obtain ⟨i, hi, zero⟩ := leaf
      have single : s = {i} := by
        apply Finset.eq_singleton_iff_unique_mem.mpr
        refine ⟨hi, ?_⟩
        intro j hj
        by_contra ne
        obtain ⟨k, hk, _⟩ := sep i hi j hj (Ne.symm ne)
        omega
      have bound := cost i hi
      rw [single, Finset.sum_singleton]
      exact Nat.pow_le_pow_right (by decide) (by omega)
    have positive : ∀ i ∈ s, 0 < depth i := by
      intro i hi
      exact Nat.pos_of_ne_zero (fun hz => leaf ⟨i, hi, hz⟩)
    rcases n with _ | m
    · have empty : s = ∅ := by
        apply Finset.ext
        intro i
        simp
        intro hi
        have := positive i hi
        have := cost i hi
        omega
      simp [empty]
    · have half (part : Finset ι) (sub : part ⊆ s)
          (same : ∀ i ∈ part, ∀ j ∈ part, bit i 0 = bit j 0) :
          (∑ i ∈ part, 2 ^ residue i) ≤ 2 ^ m := by
        apply ih m (Nat.lt_succ_self m) part (fun i k => bit i (k + 1))
          (fun i => depth i - 1)
        · intro i hi j hj hne
          obtain ⟨k, hk, diff⟩ := sep i (sub hi) j (sub hj) hne
          cases k with
          | zero => exact False.elim (diff (same i hi j hj))
          | succ k => exact ⟨k, by omega, diff⟩
        · intro i hi
          have := positive i (sub hi)
          have := cost i (sub hi)
          omega
      rw [← Finset.sum_filter_add_sum_filter_not s (fun i => bit i 0 = true),
        pow_succ, Nat.mul_two]
      apply Nat.add_le_add
      · apply half _ (Finset.filter_subset _ _)
        intro i hi j hj
        exact (Finset.mem_filter.mp hi).2.trans (Finset.mem_filter.mp hj).2.symm
      · apply half _ (Finset.filter_subset _ _)
        intro i hi j hj
        have a := (Finset.mem_filter.mp hi).2
        have b := (Finset.mem_filter.mp hj).2
        exact (Bool.eq_false_iff.mpr a).trans (Bool.eq_false_iff.mpr b).symm

/-- One extra nonempty fiber beyond a saturated power of two costs one
more maximum, even if its residual complexity is only two. -/
theorem star_bound (k budget : ℕ)
    (bound : 2^k * 2^5 + 2^2 ≤ 2^budget) : k + 6 ≤ budget := by
  by_contra bad
  have upper : (2:ℕ)^budget ≤ 2^(k+5) :=
    Nat.pow_le_pow_right (by decide) (by omega)
  rw [pow_add] at upper
  omega

#print axioms packed
#print axioms star_bound
end FiberCapacity
