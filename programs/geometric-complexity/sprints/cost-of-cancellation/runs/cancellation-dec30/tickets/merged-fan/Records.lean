import Mathlib.Data.Real.Basic

namespace MergedFan

variable {ι X : Type}

/-- A true bit selects the first slot. Zero allows either selection. -/
def Fits (a : ι → ℝ) (m : ι → Bool) : Prop :=
  ∀ i, if m i then 0 ≤ a i else a i ≤ 0

def Opposed (a b : ι → ℝ) : Prop :=
  ∃ i, (a i < 0 ∧ 0 < b i) ∨ (b i < 0 ∧ 0 < a i)

theorem compatible (a b : ι → ℝ) (h : ¬ Opposed a b) :
    ∃ m, Fits a m ∧ Fits b m := by
  classical
  refine ⟨fun i => decide (0 ≤ a i ∧ 0 ≤ b i), ?_, ?_⟩
  · intro i
    simp only [decide_eq_true_eq]
    split
    · exact (by assumption : 0 ≤ a i ∧ 0 ≤ b i).1
    · rename_i hn
      by_contra hpos
      have ha := lt_of_not_ge hpos
      have hb : b i < 0 := lt_of_not_ge fun hb => hn ⟨ha.le, hb⟩
      exact h ⟨i, Or.inr ⟨hb, ha⟩⟩
  · intro i
    simp only [decide_eq_true_eq]
    split
    · exact (by assumption : 0 ≤ a i ∧ 0 ≤ b i).2
    · rename_i hn
      by_contra hpos
      have hb := lt_of_not_ge hpos
      have ha : a i < 0 := lt_of_not_ge fun ha => hn ⟨ha, hb.le⟩
      exact h ⟨i, Or.inl ⟨ha, hb⟩⟩

/-- For each compatible mask its selected projected coefficient is the
    unique winner. Uniqueness is needed only in the projected coordinates. -/
theorem distinctWinners (a b : ι → ℝ) (term : (ι → Bool) → X)
    (x y : X) (hx : ∀ m, Fits a m → term m = x)
    (hy : ∀ m, Fits b m → term m = y) (hne : x ≠ y) : Opposed a b := by
  by_contra h
  obtain ⟨m, hm, hm'⟩ := compatible a b h
  exact hne ((hx m hm).symm.trans (hy m hm'))

/-- On each relative-open patch, every substituted comparison vanishing at
    its representative vanishes on the whole common wall. Under that
    hypothesis distinct ternary signs force a strict opposition. -/
theorem distinctPatches (a b : ι → ℝ)
    (hzero : ∀ m, Fits a m → Fits b m → ∀ i, a i = 0 ↔ b i = 0)
    (hne : ¬ ∀ i, (a i = 0 ↔ b i = 0) ∧ (0 < a i ↔ 0 < b i)) :
    Opposed a b := by
  by_contra h
  obtain ⟨m, ha, hb⟩ := compatible a b h
  apply hne
  intro i
  have he := hzero m ha hb i
  refine ⟨he, ?_, ?_⟩
  · intro hp
    rcases lt_trichotomy (b i) 0 with hn|heq|hp'
    · exact False.elim (h ⟨i, Or.inr ⟨hn, hp⟩⟩)
    · exact False.elim (hp.ne' (he.mpr heq))
    · exact hp'
  · intro hp
    rcases lt_trichotomy (a i) 0 with hn|heq|hp'
    · exact False.elim (h ⟨i, Or.inl ⟨hn, hp⟩⟩)
    · exact False.elim (hp.ne' (he.mp heq))
    · exact hp'

#print axioms compatible
#print axioms distinctWinners
#print axioms distinctPatches

end MergedFan
