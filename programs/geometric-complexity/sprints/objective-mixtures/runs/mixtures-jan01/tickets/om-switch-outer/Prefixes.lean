import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace SwitchPrefixes

/-- Prefix state for one word at the physical normal. On a negative
    input an admissible new evaluation cannot be strictly positive and
    cannot eliminate the negative residual. -/
theorem still_negative (q r a z b : ℝ)
    (hq : 0 < q) (hr : r < 0) (ha : 0 < a)
    (step : z = q*r - a*b) (small : -a < z) (lex : b = 0 ∨ 1 ≤ b) :
    b = 0 ∧ z < 0 := by
  have neg := mul_neg_of_pos_of_neg hq hr
  rcases lex with h|h
  · rw [h, mul_zero, sub_zero] at step
    exact ⟨h, step.symm ▸ neg⟩
  · exfalso
    nlinarith

/-- Even when later bits may be fractional, a truncated zero residual
    or one strict prefix evaluation prevents a negative starting loss. -/
theorem prefix_sign {h : ℕ} (q a b z : ℕ → ℝ)
    (hq : ∀ i < h, 0 < q i)
    (ha : ∀ i < h, 0 < a i)
    (step : ∀ i < h, z (i+1) = q i*z i - a i*b i)
    (small : ∀ i < h, -a i < z (i+1))
    (lex : ∀ i < h, (∀ j < i, b j = 0) → b i = 0 ∨ 1 ≤ b i)
    (stop : z h = 0 ∨ ∃ i < h, b i ≠ 0) :
    0 ≤ z 0 := by
  by_contra! hneg
  have p : ∀ i ≤ h, (∀ j < i, b j = 0) ∧ z i < 0 := by
    intro i
    induction i with
    | zero => exact fun _ => ⟨fun j hj => False.elim (Nat.not_lt_zero j hj), hneg⟩
    | succ i ih =>
      intro hi
      obtain ⟨pre, neg⟩ := ih (Nat.le_of_succ_le hi)
      obtain ⟨eq, nxt⟩ := still_negative _ _ _ _ _ (hq i hi) neg (ha i hi)
        (step i hi) (small i hi) (lex i hi pre)
      refine ⟨?_, nxt⟩
      intro j hj
      rcases (Nat.le_of_lt_succ hj).eq_or_lt with rfl|hji
      · exact eq
      · exact pre j hji
  obtain ⟨pre,neg⟩ := p h le_rfl
  rcases stop with hzero|⟨i,hi,ne⟩
  · linarith
  · exact ne (pre i hi)

/-- A small norm error on two equal coordinates locks their digits. -/
theorem same_digit (u a s : ℝ) (b c : ℤ) (ha : 2*s < a)
    (hb : |u-a*b| ≤ s) (hc : |u-a*c| ≤ s) : b = c := by
  rw [abs_le] at hb hc
  have ap : 0 < a := by nlinarith
  rcases lt_trichotomy b c with h|h|h
  · have h' : (b : ℝ)+1 ≤ c := by exact_mod_cast (Int.add_one_le_of_lt h)
    nlinarith
  · exact h
  · have h' : (c : ℝ)+1 ≤ b := by exact_mod_cast (Int.add_one_le_of_lt h)
    nlinarith

/-- Distinct inputs separated by more than twice the first-round
    error cannot merge, even if the contraction is weak. -/
theorem split (x y v s q : ℝ) (hq : 1 ≤ q)
    (hs : 0 ≤ s) (h : 2*s < x-y)
    (hx : |q*x-v| ≤ s) (hy : |q*y-v| ≤ s) : False := by
  rw [abs_le] at hx hy
  nlinarith

/-- A positive accumulated integer stays positive in the next digit. -/
theorem positive (u T v : ℝ) (hu : 1 ≤ u) (ht : 1 ≤ T)
    (hv : 1-T ≤ v) : 1 ≤ T*u + v := by
  nlinarith

#print axioms still_negative
#print axioms prefix_sign
#print axioms same_digit
#print axioms split
#print axioms positive
end SwitchPrefixes
