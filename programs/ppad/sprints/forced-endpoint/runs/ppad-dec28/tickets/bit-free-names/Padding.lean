import Std

namespace NamePadding

variable {X Y : Type}

def endpoint {A : Type} (S P : A → A) (u : A) : Prop :=
  (P (S u) = u ∧ S (P u) ≠ u) ∨ (P (S u) ≠ u ∧ S (P u) = u)

def lift (f : X → X) (z : Y) (u : X × Y) : X × Y := (f u.1, z)

theorem liftEndpoint (S P : X → X) (z : Y) (x : X) (y : Y) :
    endpoint (lift S z) (lift P z) (x,y) ↔ endpoint S P x ∧ y = z := by
  simp only [endpoint, lift, Prod.mk.injEq]
  by_cases h : z = y
  · subst y
    simp
  · simp [h, Ne.symm h]

/- The core can read any padding coordinates once names are freed.
   Constant outputs in the extra slots alone restrict all mutual edges. -/
theorem tailHead (S P : X × Y → X × Y) (c z : Y)
    (hs : ∀ u, (S u).2 = c) (hp : ∀ u, (P u).2 = z)
    (u v : X × Y) (next : S u = v) (prev : P v = u) :
    u.2 = z ∧ v.2 = c := by
  exact ⟨(congrArg Prod.snd prev).symm.trans (hp v),
    (congrArg Prod.snd next).symm.trans (hs u)⟩

theorem stopFirst (S P : X × Y → X × Y) (c z : Y)
    (hs : ∀ u, (S u).2 = c) (hp : ∀ u, (P u).2 = z) (changed : c ≠ z)
    (s : X × Y) (first : P (S s) = s) :
    endpoint S P (S s) := by
  right
  constructor
  · intro more
    have h := (tailHead S P c z hs hp (S s) (S (S s)) rfl more).1
    exact changed ((hs s).symm.trans h)
  · exact congrArg S first

end NamePadding
#print axioms NamePadding.liftEndpoint
#print axioms NamePadding.tailHead
#print axioms NamePadding.stopFirst
