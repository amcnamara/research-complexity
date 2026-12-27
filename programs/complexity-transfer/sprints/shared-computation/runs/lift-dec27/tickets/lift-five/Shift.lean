import Std

namespace Shift
variable {I C P J : Type}
abbrev BitVec (I : Type) := I → Bool
abbrev Word (C : Type) := C → BitVec (Fin 3) → Bool
def plus (x y : BitVec I) : BitVec I := fun i => x i ^^ y i
def tuple (s : C → Fin 3 → I) (a : BitVec I) (c : C) : BitVec (Fin 3) :=
  fun j => a (s c j)
def act (s : C → Fin 3 → I) (z : BitVec I) (w : Word C) : Word C :=
  fun c t => w c (plus t (tuple s z c))

variable (s : C → Fin 3 → I)

theorem compose (z d : BitVec I) (w : Word C) :
    act s d (act s z w) = act s (plus z d) w := by
  funext c t
  apply congrArg (w c)
  funext j
  simp only [plus,tuple]
  cases t j <;> cases d (s c j) <;> cases z (s c j) <;> decide

theorem undo (z : BitVec I) (w : Word C) :
    act s z (act s z w) = w := by
  funext c t
  apply congrArg (w c)
  funext j
  simp only [plus,tuple]
  cases t j <;> cases z (s c j) <;> decide

/-- Given one common list of shifts hitting all chosen classes, the AND
    of the corresponding copies accepts every row and rejects every fixed
    dictionary image. Profiles may represent the same unedited column. -/
theorem normalize (row : BitVec I → Word C) (f : Word C → Prop)
    (edited : P → BitVec I → Word C) (base : P → Word C)
    (d : J → BitVec I)
    (pos : ∀ a, f (row a))
    (inv : ∀ a z, act s z (row a) = row (plus a z))
    (neg : ∀ p z, ¬ f (edited p z))
    (hit : ∀ p z, ∃ j, act s (plus z (d j)) (edited p (plus z (d j))) = base p) :
    (∀ a j, f (act s (d j) (row a))) ∧
    ∀ p z, ¬ ∀ j, f (act s (d j) (act s z (base p))) := by
  refine ⟨fun a j => (inv a (d j)).symm ▸ pos (plus a (d j)),?_⟩
  intro p z hall
  obtain ⟨j,h⟩ := hit p z
  have hi := hall j
  rw [compose,← h,undo] at hi
  exact neg _ _ hi

/-- On a nonempty rectangle carrying one fixed XOR tuple label, the
    physical address tuple is already fixed on the row side. -/
theorem physical (A : BitVec I → Prop) (B : P → BitVec I → Prop)
    (c : C) (u : BitVec (Fin 3)) (p : P) (z : BitVec I) (hz : B p z)
    (mono : ∀ a q x, A a → B q x → tuple s (plus a x) c = u) :
    ∀ a, A a → tuple s a c = plus u (tuple s z c) := by
  intro a ha
  rw [← mono a p z ha hz]
  funext j
  simp only [plus,tuple]
  cases a (s c j) <;> cases z (s c j) <;> decide

#print axioms compose
#print axioms undo
#print axioms normalize
#print axioms physical
end Shift
