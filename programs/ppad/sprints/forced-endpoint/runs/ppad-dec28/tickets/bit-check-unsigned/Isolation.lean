import Mathlib.Data.Nat.Choose.Factorization
import Mathlib.Data.Nat.ModEq
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

/-! Verification of the finite-set isolation step. Integers encode fixed-width
words. Only the size bound and the width are given to the mask printer. -/

namespace UnsignedReview

private theorem growth (n : ℕ) : 2 ^ n ≤ Nat.centralBinom n := by
  induction n with
  | zero => simp
  | succ n ih =>
    apply Nat.le_of_mul_le_mul_left _ (Nat.succ_pos n)
    rw [Nat.succ_mul_centralBinom_succ, pow_succ', ← mul_assoc]
    exact Nat.mul_le_mul (by omega) ih

/-- Each prime power required by the middle coefficient occurs as one
of the moduli. This avoids reasoning about products of dependent moduli. -/
private theorem size {n b : ℕ} (hn : 0 < n) (hb : 0 < b)
    (h : ∀ d : ℕ, 0 < d → d ≤ 2 * n → d ∣ b) : 2 ^ n ≤ b := by
  apply (growth n).trans
  apply Nat.le_of_dvd hb
  apply (Nat.factorization_prime_le_iff_dvd (Nat.centralBinom_ne_zero n) hb.ne').mp
  intro p hp
  apply (hp.pow_dvd_iff_le_factorization hb.ne').mp
  exact h _ (pow_pos hp.pos _) (Nat.pow_factorization_choose_le (by omega))

/-- For every particular target some tested modulus and residue isolate it.
The chosen modulus may depend on both the set and the target. -/
theorem isolate {W : Finset ℕ} {m K y : ℕ} (hm : 0 < m) (hk : 0 < K)
    (count : W.card ≤ K) (width : ∀ u ∈ W, u < 2 ^ m) (hy : y ∈ W) :
    ∃ d : ℕ, 0 < d ∧ d ≤ 4 * m * K ∧
      ∃ r < d, ∀ u ∈ W, (u % d = r ↔ u = y) := by
  let diff := fun u : ℕ => (y - u) + (u - y)
  let b := ∏ u ∈ W.erase y, diff u
  have hb : 0 < b := by
    apply Finset.prod_pos
    intro u hu
    have := (Finset.mem_erase.mp hu).1
    unfold diff
    omega
  have small : b < 2 ^ (m * K) := by
    calc
      b ≤ ∏ _u ∈ W.erase y, 2 ^ m := by
        apply Finset.prod_le_prod (fun _ _ => Nat.zero_le _)
        intro u hu
        have := width u (Finset.mem_erase.mp hu).2
        have := width y hy
        unfold diff
        omega
      _ = 2 ^ (m * (W.erase y).card) := by rw [Finset.prod_const, pow_mul]
      _ < 2 ^ (m * K) := by
        apply Nat.pow_lt_pow_right (by decide)
        apply Nat.mul_lt_mul_of_pos_left _ hm
        rw [Finset.card_erase_of_mem hy]
        omega
  by_contra fail
  have hmk := Nat.mul_pos hm hk
  have large : 2 ^ (2 * (m * K)) ≤ b := by
    apply size (by omega) hb
    intro d hd hd'
    have upper : d ≤ 4 * m * K := by rw [mul_assoc]; omega
    by_contra bad
    refine fail ⟨d, hd, upper, y % d, Nat.mod_lt _ hd, ?_⟩
    intro u hu
    refine ⟨?_, fun eq => by rw [eq]⟩
    intro equal
    by_contra ne
    apply bad
    have hu' := Finset.mem_erase.mpr ⟨ne, hu⟩
    refine dvd_trans ?_ (Finset.dvd_prod_of_mem diff hu')
    unfold diff
    rcases le_total u y with lo | hi
    · rw [Nat.sub_eq_zero_of_le lo, add_zero]
      exact (Nat.modEq_iff_dvd' lo).mp equal
    · rw [Nat.sub_eq_zero_of_le hi, zero_add]
      exact (Nat.modEq_iff_dvd' hi).mp equal.symm
  exact Nat.not_le_of_lt small ((Nat.pow_le_pow_right (by decide) (by omega)).trans large)

#print axioms isolate
end UnsignedReview
