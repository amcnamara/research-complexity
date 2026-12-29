import Mathlib.Data.Fintype.EquivFin
import Mathlib.Algebra.Group.Hom.Basic

namespace ManyQueries

variable {X Y Z : Type*}

/-- Once the reported generators really cover the output, the rank
    comparison makes every covered read unambiguous. -/
theorem coverage [Fintype X] [Fintype Y] {D : X → Y}
    (h : Fintype.card X ≤ Fintype.card Y) (onto : Function.Surjective D) :
    Function.Bijective D :=
  (Fintype.bijective_iff_surjective_and_card D).2
    ⟨onto, Nat.le_antisymm h (Fintype.card_le_of_surjective D onto)⟩

/-- A consequence for the sign-by-sign oracle, with arbitrary silent bits. -/
theorem coveredRead [Fintype X] [Fintype Y] {D : X → Y}
    (h : Fintype.card X ≤ Fintype.card Y) (onto : Function.Surjective D)
    (value : X → Z) (x : X) (a : Z)
    (flag : ∃ w, D w = D x ∧ value w = a) : value x = a := by
  obtain ⟨w, hw, hw'⟩ := flag
  have eq := (coverage h onto).1 hw
  exact eq ▸ hw'

/-- The first coefficient of each translation is the one incoming read.
    The other three coefficients can be prepared separately. -/
theorem translate [AddCommGroup X] [AddCommGroup Y] [AddCommGroup Z]
    {D : X → Y} (G : Y →+ X) (left : Function.LeftInverse G D)
    (code : X →+ Z) (x : X) (name aux boundary key : Y)
    (equations : D x = name + aux + boundary + key) :
    code x = code (G name) + (code (G aux) + code (G boundary) + code (G key)) := by
  have hx : x = G (name + aux + boundary + key) :=
    (left x).symm.trans (congrArg G equations)
  rw [hx]
  simp only [map_add, add_assoc]

/-- For any projected scalar law, failure to factor through the names
    produces a nonzero value at the zero name. -/
theorem law [AddCommGroup X] [AddCommGroup Y] [AddCommGroup Z]
    (D : X →+ Y) (b : X →+ Z) :
    (∀ x y, D x = D y → b x = b y) ↔ (∀ z, D z = 0 → b z = 0) := by
  constructor
  · intro h z hz
    exact (h z 0 (hz.trans D.map_zero.symm)).trans b.map_zero
  · intro h x y he
    have hd : D (x - y) = 0 := by rw [map_sub, he, sub_self]
    have hz := h (x - y) hd
    rwa [map_sub, sub_eq_zero] at hz

/-- Two lower masks at a common key cannot have opposite required values
    if the flags are monotone and single valued on their union. -/
theorem clash [Preorder X] (answer : X → Bool → Prop)
    (mono : ∀ b, Monotone (fun x => answer x b))
    {x y z : X} (xz : x ≤ z) (yz : y ≤ z)
    (hx : answer x false) (hy : answer y true)
    (single : ∀ b c, answer z b → answer z c → b = c) : False :=
  Bool.false_ne_true (single false true (mono false xz hx) (mono true yz hy))

#print axioms coverage
#print axioms coveredRead
#print axioms translate
#print axioms law
#print axioms clash
end ManyQueries
