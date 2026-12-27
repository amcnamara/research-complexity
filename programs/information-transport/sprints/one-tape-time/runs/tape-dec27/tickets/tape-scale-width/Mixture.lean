import Std

/- Logical steps of the interior-cut protocol and the lower-bound reduction.
   No runtime or communication costs are formalized here. -/
namespace Mixture

variable {I T : Type}
abbrev Word (I : Type) := I → Bool

def Fits (req : T → I → Bool → Prop) (c : T) (x : Word I) : Prop :=
  ∀ i b, req c i b → x i = b

/-- Once provisional bits choose either side coordinatewise,
    checking the single selected term is exact. -/
theorem provisional (req : T → I → Bool → Prop)
    (find : Word I → Option T)
    (unique : ∀ x c, find x = some c ↔ Fits req c x)
    (a b mid : Word I) (mix : ∀ i, mid i = a i ∨ mid i = b i) :
    (∃ c, find mid = some c ∧ Fits req c a ∧ Fits req c b) ↔
      ∃ c, Fits req c a ∧ Fits req c b := by
  constructor
  · rintro ⟨c, _, ha, hb⟩
    exact ⟨c, ha, hb⟩
  · rintro ⟨c, ha, hb⟩
    refine ⟨c, (unique mid c).mpr ?_, ha, hb⟩
    intro i v h
    rcases mix i with left | right
    · exact left.trans (ha i v h)
    · exact right.trans (hb i v h)

variable {X Y Label : Type}

/-- A possibly ambiguous class label need not be a machine state.
    As long as it allows the middle to be replaced, it yields one
    rectangle in the diagonal restriction. -/
theorem diagonal (G : X → Y → X → Bool)
    (tag : Label → X → Y → X → Prop)
    (covered : ∀ x y z, G x y z = false → ∃ l, tag l x y z)
    (swap : ∀ l x y z x' y' z',
      tag l x y z → tag l x' y' z' → G x y' z = false) :
    ∃ (A : Label → X → Prop) (B : Label → Y → Prop),
      ∀ x y, G x y x = false ↔ ∃ l, A l x ∧ B l y := by
  refine ⟨fun l x => ∃ y, tag l x y x, fun l y => ∃ x z, tag l x y z, ?_⟩
  intro x y
  constructor
  · intro zero
    obtain ⟨l, h⟩ := covered x y x zero
    exact ⟨l, ⟨y, h⟩, ⟨x, x, h⟩⟩
  · rintro ⟨l, ⟨y', h⟩, ⟨a, b, k⟩⟩
    exact swap l x y' x a y b h k

#print axioms provisional
#print axioms diagonal
end Mixture
