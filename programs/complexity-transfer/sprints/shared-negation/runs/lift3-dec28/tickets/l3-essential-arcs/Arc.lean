import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators

namespace DirectArcs

/-- Reversed indexing allows both pointwise orders to be treated as increasing.
At an effective trial, the unmodified producer on the realized word is
wrong at that trial's coordinate alone, with the prescribed sign. -/
theorem sameTarget {T I : Type} [LinearOrder T] {w : I → Bool}
    (F : T → (I → Bool) → I → Bool)
    (mono : ∀ a b, a ≤ b → ∀ z i, F a z i ≤ F b z i)
    {a b : T} {i j : I} {sign : Bool}
    (left : F a w i = sign) (right : F b w j = sign)
    (diffl : w i ≠ sign) (diffr : w j ≠ sign)
    (restl : ∀ t, t ≠ i → F a w t = w t)
    (restr : ∀ t, t ≠ j → F b w t = w t)
    : i = j := by
  by_contra h
  have zi : w i = !sign := by cases sign <;> simp_all
  have zj : w j = !sign := by cases sign <;> simp_all
  rcases le_total a b with hab | hba
  · have hi := mono a b hab w i
    have hj := mono a b hab w j
    rw [left, restr i h, zi] at hi
    rw [right, restl j (Ne.symm h), zj] at hj
    exact diffl (zi.trans (le_antisymm hj hi))
  · have hi := mono b a hba w i
    have hj := mono b a hba w j
    rw [left, restr i h, zi] at hi
    rw [right, restl j (Ne.symm h), zj] at hj
    exact diffl (zi.trans (le_antisymm hi hj))

/-- For a matching with a common fault direction, the set E of all effective
(point, trial) incidences injects into the word space. -/
theorem changedBudget {T E : Type} [LinearOrder T] [Fintype E] {k : ℕ}
    (F : T → (Fin k → Bool) → Fin k → Bool)
    (mono : ∀ a b, a ≤ b → ∀ z i, F a z i ≤ F b z i)
    (raw : E → T) (target : E → Fin k) (word : E → Fin k → Bool) (sign : Bool)
    (unique : ∀ x y, target x = target y → word x = word y → x = y)
    (bad : ∀ x, F (raw x) (word x) (target x) = sign)
    (diff : ∀ x, word x (target x) ≠ sign)
    (rest : ∀ x t, t ≠ target x → F (raw x) (word x) t = word x t) :
    Fintype.card E ≤ 2 ^ k := by
  have hinj : Function.Injective word := by
    intro x y h
    have bx := bad x
    have dx := diff x
    have rx := rest x
    rw [h] at bx dx rx
    exact unique x y (sameTarget F mono bx (bad y) dx (diff y) rx (rest y)) h
  simpa [Fintype.card_fun] using Fintype.card_le_of_injective word hinj

#print axioms sameTarget
#print axioms changedBudget
end DirectArcs
