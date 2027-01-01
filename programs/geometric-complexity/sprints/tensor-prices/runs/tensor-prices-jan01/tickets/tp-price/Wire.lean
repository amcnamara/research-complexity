import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A two-site noisy label can be removed from a dominated product in any context. -/
namespace NumericalPrice

noncomputable def envelope (t a b c d : ℝ) : ℝ :=
  max a (t * b) * max c (d / t)

theorem bounds {t a b c d x : ℝ} (ht : 0 < t) (hu : t ≤ 1)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (hac : a*c ≤ x) (hbd : b*d ≤ x) (had : a*d ≤ t*x) (hbc : b*c ≤ t*x) :
    a*c ≤ envelope t a b c d ∧ b*d ≤ envelope t a b c d ∧
    a*d ≤ t * envelope t a b c d ∧ envelope t a b c d ≤ x := by
  have h1 : t * b * (d / t) = b * d := by
    rw [mul_comm t, mul_assoc, mul_div_cancel₀ _ ht.ne']
  have h2 : a*(d/t) ≤ x := by
    rw [← mul_div_assoc, div_le_iff₀ ht, mul_comm x]
    exact had
  have h3 : t*b*c ≤ x := by
    have hx := le_trans (mul_nonneg ha hc) hac
    rw [mul_assoc]
    exact (mul_le_of_le_one_left (mul_nonneg hb hc) hu).trans
      (hbc.trans (mul_le_of_le_one_left hx hu))
  have h4 : a*(d/t) ≤ envelope t a b c d :=
    mul_le_mul (le_max_left _ _) (le_max_right _ _) (div_nonneg hd ht.le)
      (ha.trans (le_max_left _ _))
  refine ⟨mul_le_mul (le_max_left _ _) (le_max_left _ _) hc (ha.trans (le_max_left _ _)),
    ?_, ?_, ?_⟩
  · rw [← h1]
    exact mul_le_mul (le_max_right _ _) (le_max_right _ _) (div_nonneg hd ht.le)
      (ha.trans (le_max_left _ _))
  · rw [← mul_div_assoc, div_le_iff₀ ht, mul_comm _ t] at h4
    exact h4
  · unfold envelope
    rw [max_mul_of_nonneg _ _ (hc.trans (le_max_left _ _)),
      mul_max_of_nonneg _ _ ha, mul_max_of_nonneg _ _ (mul_nonneg ht.le hb), h1]
    exact max_le (max_le hac h2) (max_le h3 hbd)

theorem wire {t a b c d x : ℝ} (ht : 0 < t) (hu : t ≤ 1)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (hac : a*c ≤ x) (hbd : b*d ≤ x) (had : a*d ≤ t*x) (hbc : b*c ≤ t*x) :
    envelope t a b c d ≤ x ∧ envelope t b a d c ≤ x ∧
    a*c + b*d ≤ (1+t^2) * ((envelope t a b c d + envelope t b a d c) / 2) := by
  obtain ⟨hA,hB,hC,hE⟩ := bounds ht hu ha hb hc hd hac hbd had hbc
  obtain ⟨hB',hA',hD,hF⟩ := bounds ht hu hb ha hd hc hbd hac hbc had
  refine ⟨hE,hF,?_⟩
  set m := (envelope t a b c d + envelope t b a d c) / 2
  have h1 : a*c ≤ m := by unfold m; linarith only [hA,hA']
  have h2 : b*d ≤ m := by unfold m; linarith only [hB,hB']
  have h3 : a*d + b*c ≤ 2*(t*m) := by unfold m; linarith only [hC,hD]
  have hm := (mul_nonneg ha hc).trans h1
  rcases hm.eq_or_lt with e|p
  · rw [← e] at h1 h2 ⊢
    linarith
  have hs := pow_le_pow_left₀ (add_nonneg (mul_nonneg ha hd) (mul_nonneg hb hc)) h3 2
  apply le_of_mul_le_mul_left _ p
  nlinarith only [hs, sq_nonneg (a*d-b*c), mul_nonneg (sub_nonneg.mpr h1) (sub_nonneg.mpr h2)]

#print axioms wire
end NumericalPrice
