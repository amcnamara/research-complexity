import Std

namespace Region.Heads
variable {I : Type}
abbrev Word (I : Type) := I → Prop
abbrev Rules (I : Type) := I → Word I → Prop

def add (x d : Word I) := fun i => x i ∨ d i

/-- Rules have form "if i is one, some member of p is one". -/
def pass (g : Rules I) (x : Word I) :=
  ∀ i p, g i p → x i → ∃ j, p j ∧ x j

def missed (p x : Word I) := ∀ j, p j → ¬x j

def dangerous (g : Rules I) (x : Word I) (i : I) :=
  ¬x i ∧ ∃ p, g i p ∧ missed p x

def fails (g : Rules I) (y : Word I) (i : I) :=
  y i ∧ ∃ p, g i p ∧ missed p y

theorem smaller (g : Rules I) (x y : Word I) (h : ∀ i, x i → y i)
    (i : I) (bad : dangerous g y i) : dangerous g x i := by
  obtain ⟨no,p,e,u⟩ := bad
  exact ⟨fun a => no (h i a),p,e,fun j b z => u j b (h j z)⟩

/-- Every failed rule on an extension has a newly added negative position.
    Tautologies are removed when interpreting a dangerous position. -/
theorem newly (g : Rules I) (x d : Word I) (ok : pass g x)
    (i : I) (bad : fails g (add x d) i) : d i ∧ dangerous g x i := by
  obtain ⟨on,p,e,u⟩ := bad
  have off : ¬x i := by
    intro a
    obtain ⟨j,b,z⟩ := ok i p e a
    exact u j b (Or.inl z)
  exact ⟨on.resolve_left off,off,p,e,fun j b z => u j b (Or.inl z)⟩

/-- At a noninterfering choice the set of all failed heads identifies
    the entire choice. -/
theorem identify (g : Rules I) (x d : Word I) (ok : pass g x)
    (w : ∀ i, d i → ∃ p, g i p ∧ missed p x ∧ missed p d) :
    fails g (add x d) = d := by
  funext i
  apply propext
  constructor
  · intro z
    exact (newly g x d ok i z).1
  · intro a
    obtain ⟨p,e,u,v⟩ := w i a
    exact ⟨Or.inr a,p,e,fun j b z => z.elim (u j b) (v j b)⟩

/-- The next exposed position is in a fixed positive support and
    is a new member of the unknown successful completion. -/
theorem step (g : Rules I) (x d : Word I) (ok : pass g (add x d))
    (i : I) (p : Word I) (e : g i p) (on : x i) (u : missed p x) :
    ∃ j, p j ∧ d j ∧ ¬x j := by
  obtain ⟨j,b,z⟩ := ok i p e (Or.inl on)
  exact ⟨j,b,z.resolve_left (u j b),u j b⟩

#print axioms smaller
#print axioms newly
#print axioms identify
#print axioms step
end Region.Heads
