import Std

/- A table indexes one edge. The two colour functions may choose opposite
   values on each component. Constants and copies suffice in the layout. -/
namespace ReadEdges

structure Vertex (A I B : Type) where
  colour : Bool
  phase : Bool
  data : A → Bool
  reply : I → Bool
  pad : B → Bool

variable {A I B : Type}
abbrev Table (A : Type) := A → Bool
abbrev Shade (A : Type) := Table A → Bool

def empty (A : Type) : Table A := fun _ => false
def initial : Vertex A I B := ⟨false, false, empty A, empty I, empty B⟩

def tail (bot : Shade A) (x : Table A) : Vertex A I B :=
  ⟨bot x, false, x, empty I, empty B⟩

def dest (name : I → A) (top : Shade A) (x : Table A) : Vertex A I B :=
  ⟨top x, true, x, x ∘ name, empty B⟩

def edge (name : I → A) (top bot : Shade A) (v w : Vertex A I B) :=
  dest name top v.data = w ∧ tail bot w.data = v

def incoming (name : I → A) (top bot : Shade A) (v : Vertex A I B) :=
  ∃ u, edge name top bot u v

def outgoing (name : I → A) (top bot : Shade A) (v : Vertex A I B) :=
  ∃ w, edge name top bot v w

def endpoint (name : I → A) (top bot : Shade A) (v : Vertex A I B) :=
  v ≠ initial ∧ ((incoming name top bot v ∧ ¬outgoing name top bot v) ∨
                 (outgoing name top bot v ∧ ¬incoming name top bot v))

variable (name : I → A) (top bot : Shade A)

theorem edge_iff (v w : Vertex A I B) : edge name top bot v w ↔
    ∃ x, v = tail bot x ∧ w = dest name top x := by
  constructor
  · rintro ⟨rfl, e⟩
    exact ⟨v.data, e.symm, rfl⟩
  · rintro ⟨x, rfl, rfl⟩
    exact ⟨rfl, rfl⟩

theorem source (h : bot (empty A) = false) :
    (tail bot (empty A) : Vertex A I B) = initial ∧
    (dest name top (empty A) : Vertex A I B) ≠ initial ∧
    edge name top bot (initial : Vertex A I B) (dest name top (empty A)) := by
  simp [edge, initial, dest, tail, h]

theorem inc_iff (v : Vertex A I B) :
    incoming name top bot v ↔ v = dest name top v.data := by
  constructor
  · rintro ⟨u,e⟩
    obtain ⟨x,_,rfl⟩ := (edge_iff name top bot u v).mp e
    rfl
  · intro h
    exact ⟨tail bot v.data, h.symm, rfl⟩

theorem out_iff (v : Vertex A I B) :
    outgoing name top bot v ↔ v = tail bot v.data := by
  constructor
  · rintro ⟨w,e⟩
    obtain ⟨x,rfl,_⟩ := (edge_iff name top bot v w).mp e
    rfl
  · intro h
    exact ⟨dest name top v.data, rfl, h.symm⟩

theorem every_endpoint (v : Vertex A I B) :
    endpoint name top bot v ↔
    (v = dest name top v.data ∨ (v = tail bot v.data ∧ v ≠ initial)) := by
  unfold endpoint
  rw [inc_iff, out_iff]
  have a : (dest name top v.data : Vertex A I B) ≠ initial := by simp [dest, initial]
  have b : (dest name top v.data : Vertex A I B) ≠ tail bot v.data := by simp [dest, tail]
  constructor
  · rintro ⟨ne, h | h⟩
    · exact Or.inl h.1
    · exact Or.inr ⟨h.1, ne⟩
  · rintro (e | ⟨e,ne⟩)
    · exact ⟨fun h => a (e.symm.trans h), Or.inl ⟨e, fun h => b (e.symm.trans h)⟩⟩
    · exact ⟨ne, Or.inr ⟨e, fun h => b (h.symm.trans e)⟩⟩

/- Existence and soundness of the supplied witness suffice. A unique
   face or any knowledge of the circuit used to obtain it is unnecessary. -/
theorem exact_return {W : Type} (projects : W → Vertex A I B → Prop)
    (corr : ∀ v, (∃ w, projects w v) ↔ endpoint name top bot v)
    (x : Table A) (y : I → Bool) :
    (∃ w, projects w ⟨top x, true, x, y, empty B⟩) ↔ y = x ∘ name := by
  rw [corr, every_endpoint]
  simp [dest, tail]

#print axioms edge_iff
#print axioms source
#print axioms every_endpoint
#print axioms exact_return
end ReadEdges
