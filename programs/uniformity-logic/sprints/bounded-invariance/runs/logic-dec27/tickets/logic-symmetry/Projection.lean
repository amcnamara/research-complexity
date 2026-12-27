import Std

/- Relational image of a table. Existential quantification on tuples
   models OR over the preimage of a slot, including repeated coordinates. -/
namespace NameProjection

variable {R : Type} {D : R → Type} {X Y Z F H : Type}
abbrev Table (D : R → Type) (V : Type) := (r : R) → (D r → V) → Prop

def Image (A : Table D X) (p : X → Y) : Table D Y :=
  fun r y => ∃ x, A r x ∧ p ∘ x = y

def Hom (A : Table D X) (B : Table D Y) (f : X → Y) : Prop :=
  ∀ r x, A r x → B r (f ∘ x)

theorem image_hom (A : Table D X) (B : Table D Z) (p : X → Y) (g : Y → Z) :
    Hom (Image A p) B g ↔ Hom A B (g ∘ p) := by
  constructor
  · intro h r x hx
    exact h r (p ∘ x) ⟨x, hx, rfl⟩
  · rintro h r _ ⟨x, hx, rfl⟩
    exact h r x hx

theorem image_comp (A : Table D X) (p : X → Y) (q : Y → Z) :
    Image (Image A p) q = Image A (q ∘ p) := by
  funext r z
  apply propext
  constructor
  · rintro ⟨_, ⟨x, hx, rfl⟩, rfl⟩
    exact ⟨x, hx, rfl⟩
  · rintro ⟨x, hx, rfl⟩
    exact ⟨p ∘ x, ⟨x, hx, rfl⟩, rfl⟩

/-- F consists of individually identified names. The anonymous H names
    map to two new symbols, disjoint from F. -/
def project (c : H → Bool) : F ⊕ H → F ⊕ Bool
  | .inl i => .inl i
  | .inr i => .inr (c i)

theorem common_coloring (A : Table D (F ⊕ H)) (B : Table D Bool) :
    (∃ f, Hom A B f) ↔
      ∃ (c : H → Bool) (g : F ⊕ Bool → Bool),
        (∀ b, g (.inr b) = b) ∧ Hom (Image A (project c)) B g := by
  constructor
  · rintro ⟨f, hf⟩
    let c := fun h => f (.inr h)
    let g : F ⊕ Bool → Bool := Sum.elim (fun i => f (.inl i)) id
    refine ⟨c, g, fun _ => rfl, (image_hom _ _ _ _).mpr ?_⟩
    have eq : g ∘ project c = f := by
      funext i
      cases i <;> rfl
    rw [eq]
    exact hf
  · rintro ⟨c, g, _, hg⟩
    exact ⟨g ∘ project c, (image_hom _ _ _ _).mp hg⟩

/-- In particular, a permutation of H acts by reindexing the colors. -/
theorem reindex (A : Table D (F ⊕ H)) (π : H → H) (c : H → Bool) :
    Image (Image A (Sum.map id π)) (project c) = Image A (project (c ∘ π)) := by
  rw [image_comp]
  have eq : (project c : F ⊕ H → F ⊕ Bool) ∘ Sum.map id π =
      project (c ∘ π) := by
    funext x
    cases x <;> rfl
  rw [eq]

#print axioms image_hom
#print axioms common_coloring
#print axioms reindex

end NameProjection
