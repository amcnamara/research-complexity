import Std

/- A short walk, or two short walks meeting at a recorded occurrence.
   The index type consists of occurrences. Two occurrences can denote
   the same vertex. The chart is local to this reading. -/
namespace WalkCheck

structure Reading (I Owner Slot Vertex : Type) where
  x : I → Int
  y : I → Int
  owner : I → Owner
  slot : I → Slot
  name : I → Vertex
  identify : ∀ i j, name i = name j ↔ owner i = owner j ∧ slot i = slot j
  noVertical : ∀ i j, owner i = owner j → y i = y j
  /- Sort paths a → i and b → j in one bounded extension. -/
  parallel : ∀ a b i j, owner a = owner b →
    x i - x a = x j - x b → y i - y a = y j - y b → owner i = owner j

variable {I Owner Slot Vertex : Type} (r : Reading I Owner Slot Vertex)

/-- A *difference* seen at two occurrences of one owner. -/
def returns (d : Int) : Prop :=
  ∃ a b, r.owner a = r.owner b ∧ r.x b - r.x a = d

theorem owner_test (i j : I) :
    r.owner i = r.owner j ↔ r.y i = r.y j ∧ returns r (r.x j - r.x i) := by
  constructor
  · intro h
    exact ⟨r.noVertical i j h, i, j, h, rfl⟩
  · rintro ⟨h, a, b, eq, diff⟩
    have hy := r.noVertical a b eq
    exact r.parallel a b i j eq (by omega) (by omega)

/-- S signed steps suffice. The mask has 2*S+1 entries. -/
def mask (s : Nat) (n : Fin (2*s+1)) : Prop :=
  returns r ((n.val : Int) - s)

theorem address {s : Nat} {d : Int} (lo : -(s : Int) ≤ d) (hi : d ≤ s) :
    (d + s).toNat < 2*s+1 := by omega

theorem decode (s : Nat) (bound : ∀ i j, r.x j - r.x i ≤ s) (i j : I) :
    r.name i = r.name j ↔
      (r.y i = r.y j ∧
        mask r s ⟨(r.x j - r.x i + s).toNat,
          address (by have := bound j i; omega) (bound i j)⟩) ∧
      r.slot i = r.slot j := by
  rw [r.identify, owner_test]
  unfold mask
  have eq : (((r.x j - r.x i + s).toNat : Nat) : Int) - s = r.x j - r.x i := by
    have := bound j i
    omega
  simp only [eq]

/-- Separate readings for separate pairs need agree only on equality of names. -/
theorem pair_test {J : Type} (idx : J → I) (visible : J → Vertex)
    (faithful : ∀ a b, r.name (idx a) = r.name (idx b) ↔ visible a = visible b)
    (i j : J) :
    visible i = visible j ↔
      (r.y (idx i) = r.y (idx j) ∧ returns r (r.x (idx j) - r.x (idx i))) ∧
        r.slot (idx i) = r.slot (idx j) := by
  rw [← faithful i j, r.identify, owner_test]

#print axioms owner_test
#print axioms address
#print axioms decode
#print axioms pair_test
end WalkCheck
