import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Finite common rank. H i is a count on the native cube viewed as a real.
   For the prefix lemma put H 0 = H L = 0, a 0 = 0 and a L > 0.
   Here a i denotes the cumulative threshold (p_i in the source).
   For the reverse implication the pair indices start at zero. -/
namespace CommonLevelCheck

variable {X : Type} [Fintype X]

def mean (w g : X → ℝ) : ℝ := ∑ x, w x * g x

structure Law (w : X → ℝ) : Prop where
  nonneg : ∀ x, 0 ≤ w x
  total : ∑ x, w x = 1

lemma lowerMean {w g : X → ℝ} {a : ℝ} (hw : Law w)
    (pass : ∀ x, 0 < w x → a ≤ g x) : a ≤ mean w g := by
  calc
    a = (∑ x, w x) * a := by rw [hw.total, one_mul]
    _ ≤ mean w g := by
      rw [Finset.sum_mul]
      apply Finset.sum_le_sum
      intro x _
      rcases (hw.nonneg x).eq_or_lt with h | h
      · rw [← h, zero_mul, zero_mul]
      exact mul_le_mul_of_nonneg_left (pass x h) h.le

lemma upperStrict {w g : X → ℝ} {a : ℝ} (hw : Law w)
    (fail : ∀ x, 0 < w x → g x < a) : mean w g < a := by
  calc
    mean w g < ∑ x, w x * a := by
      apply Finset.sum_lt_sum
      · intro x _
        rcases (hw.nonneg x).eq_or_lt with h | h
        · rw [← h, zero_mul, zero_mul]
        exact (mul_lt_mul_of_pos_left (fail x h) h).le
      · obtain ⟨x, hx, hn⟩ := Finset.exists_ne_zero_of_sum_ne_zero
          (ne_of_eq_of_ne hw.total one_ne_zero)
        have hp := lt_of_le_of_ne (hw.nonneg x) (Ne.symm hn)
        exact ⟨x, hx, mul_lt_mul_of_pos_left (fail x hp) hp⟩
    _ = a := by rw [← Finset.sum_mul, hw.total, one_mul]

def passes (H : ℕ → X → ℝ) (a : ℕ → ℝ) (k : ℕ) (x : X) : Prop :=
  ∀ i ≤ k, a i ≤ H i x

/-- A level-k yes law that passes the prefix forces positive no mass
    outside the same level, even when the individual cuts are unordered. -/
theorem noCommonLevel (H : ℕ → X → ℝ) (a : ℕ → ℝ) (k : ℕ)
    {P Q : X → ℝ} (hP : Law P) (hQ : Law Q)
    (bound : a (k+1) - a k ≤ mean Q (H (k+1)) - mean P (H k))
    (yes : ∀ x, 0 < P x → passes H a k x)
    (no : ∀ x, 0 < Q x → passes H a k x ∧ ¬ passes H a (k+1) x) :
    False := by
  have left : a k ≤ mean P (H k) :=
    lowerMean hP fun x hx => yes x hx k le_rfl
  have right : mean Q (H (k+1)) < a (k+1) := by
    apply upperStrict hQ
    intro x hx
    obtain ⟨done, more⟩ := no x hx
    apply lt_of_not_ge
    intro h
    apply more
    intro i hi
    rcases hi.eq_or_lt with he | hl
    · rw [he]
      exact h
    exact done i (Nat.le_of_lt_succ hl)
  linarith

/-- The value b of the level test is constrained only at the designated rank. -/
theorem clip (k t : ℕ) (b yes : Prop) [Decidable yes] (localHit : t = k → (b ↔ yes)) :
    (k+1 ≤ t ∨ (k ≤ t ∧ b)) ↔ (if yes then k ≤ t else k+1 ≤ t) := by
  by_cases eq : t = k
  · rw [localHit eq]
    split <;> simp_all
  split <;> have aux : k ≤ t ↔ k+1 ≤ t := by omega
  all_goals rw [aux]; tauto

/-- P i gives the probability of passing cut i on yes law i, Q i that of
    passing cut i+1 on no law i. The middle term uses exactly these laws. -/
theorem chain (L : ℕ) (e : ℝ) (P Q : ℕ → ℝ)
    (forward : ∀ i ≤ L, P i ≤ Q i + e)
    (middle : ∀ i < L, Q i ≤ P (i+1) + e) :
    P 0 ≤ Q L + (2 * (L : ℝ) + 1) * e := by
  induction L with
  | zero => simpa using forward 0 le_rfl
  | succ n ih =>
    have tail := ih (fun i hi => forward i (by omega))
      (fun i hi => middle i (by omega))
    have h := middle n (by omega)
    have f := forward (n+1) le_rfl
    rw [Nat.cast_succ]
    linarith

#print axioms noCommonLevel
#print axioms clip
#print axioms chain

end CommonLevelCheck
