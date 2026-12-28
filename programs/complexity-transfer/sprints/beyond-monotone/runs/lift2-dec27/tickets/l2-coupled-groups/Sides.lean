import Mathlib.Data.Nat.Basic

/-! Logic for simultaneous one-sided answers in (18)-(19). -/
namespace Sides

variable {I : Type}

def double (G : I → Prop) : Prop := ∃ i j, G i ∧ G j ∧ i ≠ j
def lower (G D : I → Prop) : Prop := double G ∨ ∃ i, G i ∧ D i
def upper (L D : I → Prop) (H : Prop) : Prop := H ∧ ∀ i, ¬L i ∨ D i

theorem lowerSpec (G f D : I → Prop) (w : I → ℕ) (rank : ℕ)
    (equal : ¬double G → ∀ i, G i → w i = rank)
    (up : ∀ i, f i → rank ≤ w i → D i)
    (down : ∀ i, ¬f i → w i ≤ rank → ¬D i) :
    ((∃ i, G i ∧ f i) → lower G D) ∧
    ((¬double G ∧ ∀ i, G i → ¬f i) → ¬lower G D) := by
  classical
  constructor
  · rintro ⟨i, h, hf⟩
    by_cases d : double G
    · exact Or.inl d
    · exact Or.inr ⟨i, h, up i hf (Nat.le_of_eq (equal d i h).symm)⟩
  · rintro ⟨hd, hn⟩ (d | ⟨i, h, hD⟩)
    · exact hd d
    · exact down i (hn i h) (Nat.le_of_eq (equal hd i h)) hD

theorem upperSpec (L f D : I → Prop) (H : Prop) (w : I → ℕ) (rank : ℕ)
    (empty : double L → ¬H)
    (least : ∀ i, L i → rank ≤ w i)
    (equal : ¬double L → ∀ i, L i → w i = rank)
    (up : ∀ i, f i → rank ≤ w i → D i)
    (down : ∀ i, ¬f i → w i ≤ rank → ¬D i) :
    ((H ∧ ∀ i, L i → f i) → upper L D H) ∧
    ((∃ i, L i ∧ ¬f i) → ¬upper L D H) := by
  classical
  constructor
  · rintro ⟨h, hx⟩
    refine ⟨h, fun i => ?_⟩
    by_cases hl : L i
    · exact Or.inr (up i (hx i hl) (least i hl))
    · exact Or.inl hl
  · rintro ⟨i, hl, hf⟩ ⟨h, ha⟩
    have hd : ¬double L := fun d => empty d h
    exact down i hf (Nat.le_of_eq (equal hd i hl)) ((ha i).resolve_left (not_not.mpr hl))

/-- In the high phase any live upper condition must have the sole
live lower index. This does not combine the two promised answers. -/
theorem high (G L : I → Prop) (w : I → ℕ) (rank : ℕ)
    (on : ∃ i, G i) (compat : ∀ i j, G i → L j → i = j)
    (equal : ¬double G → ∀ i, G i → w i = rank) :
    ∀ j, L j → w j = rank := by
  intro j hj
  have nd : ¬double G := by
    rintro ⟨u, v, hu, hv, hne⟩
    exact hne ((compat u j hu hj).trans (compat v j hv hj).symm)
  obtain ⟨i, hi⟩ := on
  exact equal nd j (compat i j hi hj ▸ hi)

#print axioms lowerSpec
#print axioms upperSpec
#print axioms high
end Sides
