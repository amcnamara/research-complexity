import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace CenteredChain

-- A relation on dyadic intervals, corresponding to the cap coordinates in (54).
-- No monotonicity of the family I is assumed.
def Bound (I : ℤ → Prop) (lo : ℤ) : ℕ → ℤ → Prop
  | 0, s => s = lo
  | n+1, s =>
    (I (lo+2^n-1) ∧ Bound I lo n s) ∨
    (¬ I (lo+2^n-1) ∧ Bound I (lo+2^n) n s)

theorem unique (I : ℤ → Prop) (lo : ℤ) (n : ℕ) :
    ∃! s, Bound I lo n s := by
  induction n generalizing lo with
  | zero => exact ⟨lo, rfl, fun _ hs => hs⟩
  | succ n ih =>
    by_cases h : I (lo+2^n-1)
    · simpa only [Bound, h, not_true_eq_false, false_and, true_and, or_false] using ih lo
    · simpa only [Bound, h, not_false_eq_true, false_and, true_and, false_or] using
        ih (lo+2^n)

theorem adjacent (I : ℤ → Prop) (lo : ℤ) (n : ℕ) (s : ℤ)
    (hs : Bound I lo n s) :
    lo ≤ s ∧ s < lo + 2^n ∧
    (s < lo + 2^n - 1 → I s) ∧ (lo < s → ¬ I (s-1)) := by
  induction n generalizing lo with
  | zero =>
    change s = lo at hs
    subst s
    simp
  | succ n ih =>
    have hpos : (0:ℤ) < 2^n := by positivity
    rw [pow_succ]
    rw [Bound] at hs
    rcases hs with ⟨accept, h⟩ | ⟨reject, h⟩
    · obtain ⟨hl, hu, ha, hr⟩ := ih lo h
      refine ⟨hl, by omega, ?_, hr⟩
      intro _
      by_cases eq : s = lo + 2^n - 1
      · rwa [eq]
      · exact ha (by omega)
    · obtain ⟨hl, hu, ha, hr⟩ := ih (lo+2^n) h
      refine ⟨by omega, by omega, fun _ => ha (by omega), ?_⟩
      intro _
      by_cases eq : s = lo + 2^n
      · rwa [eq]
      · exact hr (by omega)

-- Scales are numbered from zero.  Last scale a N vanishes.
-- Need and cut are the negative word digit and radial bound.
-- The representation assumption bounds the omitted residual from below.
theorem contact (N : ℕ) (H C value : ℝ)
    (a p X q r : ℕ → ℝ) (need cut : ℕ → ℤ)
    (hc : 2*H < C) (start : p 0 ≤ X 0) (endScale : a N = 0)
    (nonempty : 0 < N)
    (scales : ∀ i < N, 0 < a i ∧ 0 ≤ a (i+1) ∧ C*a (i+1) ≤ a i)
    (rep : ∀ i < N, ∃ P : ℝ, 0 < P ∧ X (i+1) - H*a (i+1) ≤ P*value)
    (lower : ∀ i < N, -H*a (i+1) ≤ p (i+1))
    (digits : ∀ i < N, (∀ j < i, cut j = need j) →
        need i ≤ cut i ∧ 0 ≤ q i ∧ r i ≤ p i ∧
        X (i+1) = q i*X i - a i*(need i:ℝ) ∧
        p (i+1) ≤ q i*r i - a i*(cut i:ℝ)) :
    0 ≤ value := by
  by_contra! hv
  have neg (i : ℕ) (hi : i < N) : X (i+1) < H*a (i+1) := by
    obtain ⟨P, hp, hb⟩ := rep i hi
    linarith [mul_neg_of_pos_of_neg hp hv]
  have tie (i : ℕ) (hi : i ≤ N) : p i ≤ X i ∧ (∀ j < i, cut j = need j) := by
    induction i with
    | zero => exact ⟨start, fun _ h => False.elim (Nat.not_lt_zero _ h)⟩
    | succ i ih =>
      have lt : i < N := by omega
      obtain ⟨old, prev⟩ := ih (by omega)
      obtain ⟨hd, hq, hr, xx, pp⟩ := digits i lt prev
      have inc : p (i+1) + a i*((cut i : ℝ) - need i) ≤ X (i+1) := by
        nlinarith [mul_le_mul_of_nonneg_left (hr.trans old) hq]
      have eq : cut i = need i := by
        by_contra hn
        have gap : 1 ≤ (cut i:ℝ) - need i := by
          exact_mod_cast (show 1 ≤ cut i - need i by omega)
        obtain ⟨ha, hb, con⟩ := scales i lt
        have sm : 2*H*a (i+1) < a i := by
          rcases eq_or_lt_of_le hb with he|hp
          · rw [← he, mul_zero]
            exact ha
          · exact lt_of_lt_of_le (mul_lt_mul_of_pos_right hc hp) con
        nlinarith [lower i lt, neg i lt, mul_le_mul_of_nonneg_left gap ha.le]
      rw [eq, sub_self, mul_zero, add_zero] at inc
      refine ⟨inc, ?_⟩
      intro j hj
      rcases Nat.eq_or_lt_of_le (Nat.le_of_lt_succ hj) with he|hl
      · rwa [he]
      · exact prev j hl
  obtain ⟨pN, _⟩ := tie N le_rfl
  obtain ⟨j, hj⟩ := Nat.exists_eq_succ_of_ne_zero nonempty.ne'
  have h1 := lower j (by omega)
  have h2 := neg j (by omega)
  change N = j + 1 at hj
  rw [← hj, endScale] at h1 h2
  linarith

#print axioms unique
#print axioms adjacent
#print axioms contact
end CenteredChain
