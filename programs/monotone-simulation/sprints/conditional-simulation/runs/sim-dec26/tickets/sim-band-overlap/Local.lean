import Std

namespace BandCertificates

variable {X : Type} [DecidableEq X]
abbrev Word (X : Type) := X → Bool

def toggle (x : Word X) (j : X) : Word X :=
  fun i => if i = j then !(x i) else x i

def cert (f : Word X → Bool) (x : Word X) (s : X → Prop) : Prop :=
  ∀ y, (∀ i, s i → y i = x i) → f y = f x

/-- A sensitive position belongs to every certificate. -/
theorem essential {f : Word X → Bool} {x : Word X} {s : X → Prop} {j : X}
    (h : f x ≠ f (toggle x j)) (hs : cert f x s) : s j := by
  apply Classical.byContradiction
  intro miss
  apply h
  symm
  apply hs
  intro i hi
  have ne : i ≠ j := by
    intro eq
    exact miss (eq ▸ hi)
  simp [toggle, ne]

/-- The two short certificates give one term forcing a change. -/
theorem term {f : Word X → Bool} {x y : Word X} {s t : X → Prop} {j : X}
    (h : f x ≠ f (toggle x j))
    (hs : cert f x s) (ht : cert f (toggle x j) t)
    (agree : ∀ i, s i ∨ t i → y i = x i) : f y ≠ f (toggle y j) := by
  have a := hs y (fun i hi => agree i (Or.inl hi))
  have b : f (toggle y j) = f (toggle x j) := by
    apply ht
    intro i hi
    simp only [toggle, agree i (Or.inr hi)]
  rw [a, b]
  exact h

/-- In the fiber, earlier values from the alternative certificate force j. -/
theorem forced {f : Word X → Bool} {x y : Word X} {t : X → Prop} {j : X}
    (h : f x ≠ f (toggle x j)) (ht : cert f (toggle x j) t)
    (agree : ∀ i, t i → i ≠ j → y i = x i)
    (same : f y = f x) : y j = x j := by
  apply Classical.byContradiction
  intro ne
  apply h
  rw [← same]
  apply ht
  intro i hi
  by_cases e : i = j
  · subst i
    simp only [toggle, if_pos rfl]
    cases a : x j <;> cases b : y j <;> simp_all
  · simp only [toggle, if_neg e, agree i hi e]

#print axioms essential
#print axioms term
#print axioms forced

end BandCertificates
