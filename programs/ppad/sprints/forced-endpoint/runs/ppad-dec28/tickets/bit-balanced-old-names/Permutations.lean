import Mathlib.Data.Fintype.CardEmbedding
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic.Ring

namespace BalancedPermutations

-- Enough different full permutations for the terminal comparison.
theorem entropy (k : ℕ) :
    2^(k * 2^k) ≤ Nat.factorial (2^k) * 2^(2 * 2^k) := by
  induction k with
  | zero => decide
  | succ k ih =>
    have grow : Nat.factorial (2^k) * (2^k)^(2^k) ≤
        Nat.factorial (2^k + 2^k) :=
      (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (Nat.le_succ _) _)).trans
        Nat.factorial_mul_pow_le_factorial
    have eq : 2^(k+1) = 2^k + 2^k := by rw [pow_succ, Nat.mul_two]
    rw [eq]
    calc
      _ = 2^(k * 2^k) * (2^k)^(2^k) * 2^(2 * 2^k) := by
        rw [← pow_mul, ← pow_add, ← pow_add]
        congr 1
        ring
      _ ≤ (Nat.factorial (2^k) * 2^(2 * 2^k)) * (2^k)^(2^k) * 2^(2 * 2^k) :=
        Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ ih)
      _ = Nat.factorial (2^k) * (2^k)^(2^k) * 2^(2 * (2^k + 2^k)) := by
        rw [Nat.mul_add, pow_add]
        ac_rfl
      _ ≤ _ := Nat.mul_le_mul_right _ grow

theorem quota (k n g : ℕ) (size : g ≤ k * 2^k)
    (save : (Fin (2^k) ↪ Fin (2^k)) → (Fin (n+(k*2^k-g)) → Bool))
    (inj : Function.Injective save) : g ≤ n + 2*2^k := by
  have count := Fintype.card_le_of_injective save inj
  simp only [Fintype.card_embedding_eq, Fintype.card_fin,
      Fintype.card_fun, Fintype.card_bool] at count
  have id : (2^k : ℕ).descFactorial (2^k) = Nat.factorial (2^k) := by
    simpa using Nat.factorial_mul_descFactorial (le_refl (2^k))
  rw [id] at count
  have h := (entropy k).trans (Nat.mul_le_mul_right _ count)
  rw [← pow_add] at h
  by_contra! bad
  exact (not_lt_of_ge h) (Nat.pow_lt_pow_right (by decide) (by omega))

#print axioms entropy
#print axioms quota
end BalancedPermutations
