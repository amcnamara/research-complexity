import Mathlib.Data.Fintype.CardEmbedding
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Matrix.Rank

namespace OldNames

-- q address pairs, n terminal bits, and g bits selected from k*q.
-- An injection from diagonal name assignments to (terminal, unselected).
theorem quota {k q n g : ℕ} (kh : 1 ≤ k) (small : 2*q ≤ 2^k)
    (total : g ≤ k*q)
    (save : (Fin q ↪ Fin (2^k)) → (Fin (n+(k*q-g)) → Bool))
    (distinct : Function.Injective save) : g ≤ n + q := by
  have cap := Fintype.card_le_of_injective save distinct
  simp only [Fintype.card_embedding_eq, Fintype.card_fin, Fintype.card_fun,
    Fintype.card_bool] at cap
  have half : 2^(k-1) * 2 = 2^k := by
    rw [← pow_succ, Nat.sub_add_cancel kh]
  have sz : 2^(k-1) ≤ 2^k + 1 - q := by omega
  have count := (Nat.pow_le_pow_left sz q).trans
    ((Nat.pow_sub_le_descFactorial (2^k) q).trans cap)
  rw [← pow_mul] at count
  have l : (k-1)*q ≤ n+(k*q-g) := by
    by_contra! h
    exact (not_lt_of_ge count) (Nat.pow_lt_pow_right (by decide) h)
  rw [Nat.sub_mul, Nat.one_mul] at l
  omega

open Matrix
-- A rectangle per possible old crossing. Missing on the diagonal and
-- unique elsewhere would give an identity factorisation of this size.
theorem sparse_limit {A E : Type} [Fintype A] [Fintype E] [DecidableEq A]
    (L : Matrix A E ℚ) (R : Matrix E A ℚ)
    (single : ∀ a b, (L*R) a b = if a=b then 0 else 1) :
    Fintype.card A ≤ Fintype.card E + 1 := by
  let X : Matrix A (Option E) ℚ := fun a e => Option.elim e 1 (fun i => -(L a i))
  let Y : Matrix (Option E) A ℚ := fun e a => Option.elim e 1 (fun i => R i a)
  have idm : X * Y = 1 := by
    ext a b
    have h := single a b
    rw [Matrix.mul_apply] at h
    rw [Matrix.mul_apply, Fintype.sum_option]
    simp only [X,Y, Option.elim_none, Option.elim_some, one_mul, neg_mul,
      Finset.sum_neg_distrib, h, Matrix.one_apply]
    split <;> simp
  have u := (Matrix.rank_mul_le_left X Y).trans (Matrix.rank_le_card_width X)
  simpa only [idm, Matrix.rank_one, Fintype.card_option] using u

#print axioms quota
#print axioms sparse_limit
end OldNames
