import Mathlib.Data.Set.Basic

namespace Saturation

theorem triple (a b c : Bool) (h : (a ^^ b ^^ c) = false)
    (equal : b = c) : a = false := by
  subst c
  cases a <;> cases b <;> simp_all

theorem translate (a s t : Bool) (zero : s = false) :
    (a ^^ (s && t)) = a := by simp [zero]

variable {X : Type} [PartialOrder X] {H Q : X → X}

/-- A supported release makes even a genuine strict drop invisible
to any observer on the enlarged word. -/
theorem erase (monoH : Monotone H) (idem : ∀ x, H (H x) = H x)
    {x y : X} (drop : y ≤ x) (restore : x ≤ H y) : H x = H y := by
  exact le_antisymm ((monoH restore).trans_eq (idem y)) (monoH drop)

/-- If Q and H are respectively interior and closure operators, a
stationary pair has a Q-fixed lower and an H-fixed upper word. -/
theorem interval (monoQ : Monotone Q) (monoH : Monotone H)
    (idemH : ∀ x, H (H x) = H x)
    (idemQ : ∀ x, Q (Q x) = Q x)
    {z x : X} (stable : Q (H z) = z) (low : z ≤ x) (high : x ≤ H z) :
    Q x = z ∧ H x = H z := by
  have qz : Q z = z := by
    calc Q z = Q (Q (H z)) := congrArg Q stable.symm
         _ = z := (idemQ _).trans stable
  exact ⟨le_antisymm ((monoQ high).trans_eq stable) (qz.symm.trans_le (monoQ low)),
    erase monoH idemH low high⟩

/-- The lower endpoints increase in the iteration. -/
theorem climb (monoQ : Monotone Q) (up : ∀ x, x ≤ H x)
    {x : X} (fixed : Q x = x) : x ≤ Q (H x) :=
  fixed.symm.trans_le (monoQ (up x))

#print axioms triple
#print axioms translate
#print axioms erase
#print axioms interval
#print axioms climb
end Saturation
