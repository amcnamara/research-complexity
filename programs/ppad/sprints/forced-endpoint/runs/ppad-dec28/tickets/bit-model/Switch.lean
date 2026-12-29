import Std

/- Conditional isolated edges. The three Bool values of a block are the truth
   values of the literals. The structural result holds for any such functions.
   Locality two uses the extra fact that each is a single signed coordinate. -/
namespace ForcedBit.Switch

abbrev Triple := Bool × Bool × Bool
abbrev Flags := Bool × Bool × Bool × Bool

def holds (a : Triple) : Bool := a.1 || a.2.1 || a.2.2

def update (t : Bool) (a : Triple) (z : Flags) : Flags :=
  (t && !z.2.2.2, z.1 && !a.1, z.2.1 && !a.2.1, z.2.2.1 && !a.2.2)

def canonical (t : Bool) (a : Triple) : Flags :=
  let u := t && !a.1
  let v := u && !a.2.1
  (t, u, v, v && !a.2.2)

theorem feedback (t : Bool) (a : Triple) (z : Flags) :
    update t a z = z ↔ z = canonical t a ∧ (t = true → holds a = true) := by
  obtain ⟨p, q, r⟩ := a
  obtain ⟨w, x, y, z⟩ := z
  cases t <;> cases p <;> cases q <;> cases r <;>
    cases w <;> cases x <;> cases y <;> cases z <;> decide

structure Vertex (I J : Type) where
  red : Bool
  tag : Bool
  phase : Bool
  data : I → Bool
  aux : J → Flags

variable {I J : Type} (b : Bool) (A : (I → Bool) → J → Triple)

def origin (I J : Type) : Vertex I J :=
  ⟨false, false, false, fun _ => false, fun _ => (false, false, false, false)⟩

def tail (x : I → Bool) : Vertex I J :=
  ⟨!b, true, false, x, fun j => canonical true (A x j)⟩

def succ (u : Vertex I J) : Vertex I J :=
  ⟨b ^^ u.tag, u.tag, true, u.data, u.aux⟩

def pred (v : Vertex I J) : Vertex I J :=
  ⟨v.tag && !b, v.tag, false, fun i => v.tag && v.data i,
    fun j => update v.tag (A v.data j) (v.aux j)⟩

theorem normalized :
    pred b A (origin I J) = origin I J ∧
    succ b (origin I J) ≠ origin I J ∧
    pred b A (succ b (origin I J)) = origin I J := by
  exact ⟨rfl, fun h => Bool.noConfusion (congrArg Vertex.phase h), rfl⟩

theorem active (u : Vertex I J) :
    pred b A (succ b u) = u ↔
    u = origin I J ∨ ∃ x, (∀ j, holds (A x j) = true) ∧ u = tail b A x := by
  constructor
  · intro h
    have aux := fun j => (feedback u.tag (A u.data j) (u.aux j)).mp
      (congrFun (congrArg Vertex.aux h) j)
    have equality : u.aux = fun j => canonical u.tag (A u.data j) :=
      funext fun j => (aux j).1
    obtain ⟨c, t, y, x, z⟩ := u
    cases t
    · left
      simp [pred, succ, Vertex.mk.injEq] at h
      simp [canonical] at equality
      simp [origin, h.1, h.2.1, h.2.2.1.symm, equality]
    · right
      refine ⟨x, fun j => (aux j).2 rfl, ?_⟩
      simp [pred, succ, Vertex.mk.injEq] at h
      simp at equality
      simp [tail, h.1, h.2.1, equality]
  · rintro (rfl | ⟨x, ok, rfl⟩)
    · exact (normalized b A).2.2
    · simp only [pred, succ, tail, Bool.true_and, Vertex.mk.injEq, true_and]
      funext j
      exact (feedback _ _ _).mpr ⟨rfl, fun _ => ok j⟩

#print axioms feedback
#print axioms normalized
#print axioms active
end ForcedBit.Switch
