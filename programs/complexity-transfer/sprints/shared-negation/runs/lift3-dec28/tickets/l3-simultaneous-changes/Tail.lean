import Mathlib.Tactic

namespace TruncatedRecovery

abbrev Word := ℕ → Bool
def want (b : Word) (j t : ℕ) := if t ≤ j then b t else b j
def seen (b : Word) (j t : ℕ) := if t = j then !(b j) else want b j t

/-- When both changes lie beyond the payload, domination up to the next
position forces the intended comparison even if neither run can finish. -/
theorem samePayload (b : Word) (i j t : ℕ)
    (dom : ∀ s, s < t → seen b j s ≤ seen b i s) :
    want b i t ≤ want b j t := by
  rcases lt_trichotomy i j with lt | eq | gt
  · by_cases early : t ≤ i
    · simp [want, early, early.trans lt.le]
    have ord := dom i (by omega)
    have cmp : b i ≤ (!(b i)) := by simpa [seen, want, lt.ne, lt.le] using ord
    have bit : b i = false := by
      cases h : b i <;> simp [h] at cmp ⊢
      exact (by decide : ¬ (true ≤ false)) cmp
    rw [show want b i t = false by simp [want, early, bit]]
    exact Bool.false_le _
  · subst j; exact le_rfl
  · by_cases early : t ≤ j
    · simp [want, early, early.trans gt.le]
    have ord := dom j (by omega)
    have cmp : (!(b j)) ≤ b j := by simpa [seen, want, gt.ne, gt.le] using ord
    have bit : b j = true := by
      cases h : b j <;> simp [h] at cmp ⊢
      exact (by decide : ¬ (true ≤ false)) cmp
    rw [show want b j t = true by simp [want, early, bit]]
    exact Bool.le_true _

/-- The first change is in the payload. A late change is truncated,
but the desired sign still appears within the original window. -/
theorem suffixHit (b : Word) (i j h K : ℕ) (lt : i < j) (room : i+h < K)
    (v : Bool) (mixed : ∃ p, i < p ∧ p < i+h ∧ b p = v) :
    ∃ t, i < t ∧ t ≤ i+h ∧ t < K ∧ seen b j t = v := by
  obtain ⟨p, lo, hi, val⟩ := mixed
  by_cases early : p < j
  · exact ⟨p, lo, hi.le, by omega, by simp [seen, want, early.ne, early.le, val]⟩
  by_cases bit : b j = v
  · exact ⟨j+1, by omega, by omega, by omega, by simp [seen, want, bit]⟩
  · refine ⟨j, lt, by omega, by omega, ?_⟩
    cases v <;> simp_all [seen]

#print axioms samePayload
#print axioms suffixHit
end TruncatedRecovery
