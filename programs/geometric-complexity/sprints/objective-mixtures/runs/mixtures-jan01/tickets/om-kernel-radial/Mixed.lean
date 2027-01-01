import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace CenteredMixed

-- The suffix may have zero scales. The lower bound on p is required
-- only while the current and preceding caps have avoided the low endpoint.
theorem sign (N : ℕ) (H C value : ℝ)
    (a p X q : ℕ → ℝ) (need cut : ℕ → ℤ) (low : ℤ)
    (hc : 2*H ≤ C) (start : p 0 = X 0) (terminal : a N = 0)
    (nonempty : 0 < N)
    (scales : ∀ i < N, 0 ≤ a i ∧ 0 ≤ a (i+1) ∧ C*a (i+1) ≤ a i)
    (rep : ∀ i < N, ∃ P : ℝ, 0 < P ∧ X (i+1) - H*a (i+1) ≤ P*value)
    (lower : ∀ i < N, (∀ j ≤ i, low < cut j) → -H*a (i+1) ≤ p (i+1))
    (digits : ∀ i < N, (∀ j < i, cut j = need j) →
        low < need i ∧ need i ≤ cut i ∧
        X (i+1) = q i*X i - a i*(need i:ℝ) ∧
        p (i+1) = q i*p i - a i*(cut i:ℝ)) :
    0 ≤ value := by
  by_contra! hv
  have neg (i : ℕ) (hi : i < N) : X (i+1) < H*a (i+1) := by
    obtain ⟨P, hp, hb⟩ := rep i hi
    linarith [mul_neg_of_pos_of_neg hp hv]
  have tie (i : ℕ) (hi : i ≤ N) :
      p i = X i ∧ (∀ j < i, cut j = need j) ∧ (∀ j < i, low < cut j) := by
    induction i with
    | zero => exact ⟨start, by simp, by simp⟩
    | succ i ih =>
      have lt : i < N := by omega
      obtain ⟨old, prev, bounds⟩ := ih (by omega)
      obtain ⟨hl, hd, xx, pp⟩ := digits i lt prev
      have live (j : ℕ) (hj : j ≤ i) : low < cut j := by
        rcases Nat.eq_or_lt_of_le hj with he|hj'
        · rw [he]
          omega
        · exact bounds j hj'
      have eq : cut i = need i := by
        by_contra hn
        have gap : 1 ≤ (cut i:ℝ) - need i := by
          exact_mod_cast (show 1 ≤ cut i - need i by omega)
        obtain ⟨ha, hb, con⟩ := scales i lt
        rw [old] at pp
        nlinarith [mul_le_mul_of_nonneg_right hc hb, lower i lt live, neg i lt,
          mul_le_mul_of_nonneg_left gap ha]
      refine ⟨by rw [pp, old, eq, xx], ?_, fun j hj => live j (by omega)⟩
      intro j hj
      rcases Nat.eq_or_lt_of_le (Nat.le_of_lt_succ hj) with he|h
      · rwa [he]
      · exact prev j h
  obtain ⟨last, _, bounds⟩ := tie N le_rfl
  obtain ⟨j, hj⟩ := Nat.exists_eq_succ_of_ne_zero nonempty.ne'
  have final := lower j (by omega) (fun l h => bounds l (by omega))
  have hneg := neg j (by omega)
  change N = j+1 at hj
  rw [hj] at last terminal
  rw [terminal] at final hneg
  linarith

#print axioms sign
end CenteredMixed
