import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith

namespace Generations

/-- A child keeps the inherited digits before k and uses tape i afterwards. -/
def splice (owner : ℕ → ℕ) (i k t : ℕ) := if t < k then owner t else i

theorem ordered (owner : ℕ → ℕ) (i k : ℕ)
    (ord : ∀ s t, s ≤ t → owner s ≤ owner t)
    (fresh : ∀ s, owner s < i) :
    ∀ s t, s ≤ t → splice owner i k s ≤ splice owner i k t := by
  intro s t h
  by_cases ht : t < k
  · simpa [splice, ht, lt_of_le_of_lt h ht] using ord s t h
  by_cases hs : s < k
  · simpa [splice, hs, ht] using (fresh s).le
  simp [splice, hs, ht]

theorem bounded (owner : ℕ → ℕ) (i k g : ℕ) (old : Finset ℕ)
    (cap : old.card ≤ g+1) (used : ∀ s, owner s ∈ old) :
    (insert i old).card ≤ (g+1)+1 ∧ ∀ s, splice owner i k s ∈ insert i old := by
  constructor
  · exact (Finset.card_insert_le i old).trans (Nat.add_le_add_right cap 1)
  intro s
  by_cases h : s < k <;> simp [splice, h, used]

/-- A nonempty inherited address preserves the first symbol. -/
theorem row (owner label : ℕ → ℕ) (i k : ℕ)
    (same : ∀ t, label (owner t) = label i) :
    ∀ t, label (splice owner i k t) = label i := by
  intro t
  by_cases h : t < k <;> simp [splice, h, same]

#print axioms ordered
#print axioms bounded
#print axioms row
end Generations
