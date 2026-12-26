import Std

namespace Region.Raw

variable {I X : Type}

/-- A selector chooses one raw Boolean function, with implication
    restricted to the weight slice. -/
def need (r p : I → X → Prop) (x y : X) : Prop :=
  ∀ i, ¬p i x → r i y

def keep (slice g : X → Prop) (r p : I → X → Prop) (x : X) : Prop :=
  g x ∧ ∀ i, (¬∀ y, slice y → g y → r i y) → p i x

theorem exact (slice g : X → Prop) (r p : I → X → Prop) (x : X)
    (passed : ∀ i, r i x ∨ p i x)
    (equiv : ∀ y, slice y → (g y ↔ need r p x y)) (on : slice x) :
    keep slice g r p x := by
  constructor
  · exact (equiv x on).mpr (fun i off => (passed i).resolve_right off)
  · intro i no
    exact Classical.byContradiction (fun off =>
      no (fun y sy gy => (equiv y sy).mp gy i off))

theorem sound (slice g : X → Prop) (r p : I → X → Prop)
    (y : X) (on : slice y) (h : keep slice g r p y) :
    ∀ i, r i y ∨ p i y := by
  intro i
  by_cases a : ∀ z, slice z → g z → r i z
  · exact Or.inl (a y on h.1)
  · exact Or.inr (h.2 i a)

inductive Query (I : Type) where
  | ret (v : Bool)
  | ask (i : I) (next : Bool → Query I)
open Query

def run (x : I → Bool) : Query I → Bool
  | ret v => v
  | ask i f => run x (f (x i))

def record (inside : I → Bool) (x : I → Bool) : Query I → List (I × Bool)
  | ret _ => []
  | ask i f =>
    (if inside i then [(i, x i)] else []) ++ record inside x (f (x i))

/-- Inside the enlargement only path queries there have to be recorded.
    In particular no reconstruction of the tree or of its outside
    answers from the record is required. -/
theorem preserve (inside : I → Bool) (x y : I → Bool)
    (outside : ∀ i, inside i = false → x i = y i)
    (t : Query I) (matchRecord : ∀ a ∈ record inside x t, y a.1 = a.2) :
    run x t = run y t := by
  induction t with
  | ret _ => rfl
  | ask i f ih =>
    rw [record] at matchRecord
    have eq : x i = y i := by
      cases h : inside i
      · exact outside _ h
      · exact (matchRecord (i,x i) (by simp [h])).symm
    rw [run, run, ← eq]
    exact ih _ (fun a m => matchRecord a (List.mem_append_right _ m))

#print axioms exact
#print axioms sound
#print axioms preserve
end Region.Raw
