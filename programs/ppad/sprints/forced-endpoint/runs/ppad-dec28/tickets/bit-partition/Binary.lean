import Std

/- Two colour orientations with fixed wiring. The function arguments x and y
   are coefficients in the printed tables, not extra vertex coordinates. -/
namespace BinaryPartition
variable {I : Type}
abbrev Bits (I : Type) := I → Bool
def zeros : Bits I := fun _ => false

structure V (I : Type) where
  c : Bool
  t : Bool
  z : Bits I

def s : V I := ⟨false, false, zeros⟩
def u (a : Bool) : V I := ⟨a, true, zeros⟩
def v (a : Bool) (x : Bits I) : V I := ⟨!a, true, x⟩

def S (a : Bool) (x : Bits I) (b : V I) : V I :=
  ⟨b.t ^^ a, true, fun i => x i && b.t && !b.z i⟩

def P (a : Bool) (y : Bits I) (b : V I) : V I :=
  let h := b.t && (b.c ^^ a)
  ⟨a && h, h, fun i => y i && b.z i⟩

def Clear (x y : Bits I) : Prop := ∀ i, (x i && y i) = false

theorem ends (a : Bool) (x y : Bits I) :
    P a y s = s ∧ S a x s = u a ∧ (u a : V I) ≠ s ∧
    P a y (u a) = s ∧ S a x (u a) = v a x := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · simp [P, s, zeros]
    rfl
  · simp [S, s, zeros, u]
    rfl
  · intro h
    exact Bool.noConfusion (congrArg V.t h)
  · simp [P, u, s, zeros]
    rfl
  · cases a <;> simp [S, u, v, zeros]

theorem localCheck (x y t z : Bool) :
    ((y && (x && t && !z)) = z) ↔ (z = false ∧ (t = true → (x && y) = false)) := by
  cases x <;> cases y <;> cases t <;> cases z <;> decide

theorem tails (a : Bool) (x y : Bits I) (b : V I) :
    P a y (S a x b) = b ↔ b = s ∨ (b = u a ∧ Clear x y) := by
  constructor
  · intro h
    have hc : (a && b.t) = b.c := by
      have e := congrArg V.c h
      cases a <;> simpa [P, S] using e
    have point (i : I) := (localCheck (x i) (y i) b.t (b.z i)).mp
      (congrArg (fun q => q.z i) h)
    have hz : b.z = zeros := funext fun i => (point i).1
    have shape : b = ⟨a && b.t, b.t, zeros⟩ := by rw [hc, ← hz]
    cases ht : b.t with
    | false =>
      left
      exact shape.trans (by rw [ht]; simp [s])
    | true =>
      right
      exact ⟨shape.trans (by rw [ht]; simp [u]), fun i => (point i).2 ht⟩
  · rintro (rfl | ⟨rfl, h⟩)
    · rw [(ends a x y).2.1, (ends a x y).2.2.2.1]
    · have hz : (fun i => y i && x i) = zeros := by
        funext i
        rw [Bool.and_comm]
        exact h i
      rw [(ends a x y).2.2.2.2]
      cases a <;> simp [P, v, u, hz]

#print axioms ends
#print axioms localCheck
#print axioms tails
end BinaryPartition
