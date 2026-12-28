import Mathlib.Data.Fintype.BigOperators

/- A fixed pairing works for every cyclic grid simultaneously. -/
namespace DrawPairs

def column (s w Q j t : ℕ) := (s + j*w + t) % Q

/-- Use k blocks in a half row. This identity includes blocks through column zero. -/
theorem translate (s w k j t : ℕ) :
    (column s w (2*(k*w)) j t + k*w) % (2*(k*w)) =
      column s w (2*(k*w)) (j+k) t := by
  unfold column
  rw [Nat.mod_add_mod, Nat.add_mul]
  congr 1
  omega

theorem twice (s w k j t : ℕ) :
    column s w (2*(k*w)) (j+k+k) t = column s w (2*(k*w)) j t := by
  unfold column
  rw [Nat.add_mul, Nat.add_mul]
  have e : s + (j*w + k*w + k*w) + t = s + j*w + t + 2*(k*w) := by omega
  rw [e, Nat.add_mod_right]

variable {w : ℕ}

abbrev Block (w : ℕ) := Fin w → Bool

def opposite (b : Block w) : Block w := fun i => !(b i)

theorem injective : Function.Injective (@opposite w) := by
  intro x y h
  funext i
  have e := congrFun h i
  simpa [opposite] using e

/-- Coordinates index one block per opposite pair across all rows.
The two projections of the paired intersection each determine the word.
Independent local tests on both projections suffice to bound its square. -/
theorem square {I X : Type} [Fintype I] [Fintype X]
    (A B : I → Finset (Block w)) (read : X → I → Block w)
    (identify : Function.Injective read)
    (left : ∀ x i, read x i ∈ A i)
    (right : ∀ x i, opposite (read x i) ∈ B i) :
    Fintype.card X ^ 2 ≤ (∏ i, (A i).card) * (∏ i, (B i).card) := by
  classical
  let mix (p : X × X) : ((i : I) → ↥(A i)) × ((i : I) → ↥(B i)) :=
    (fun i => ⟨read p.1 i, left _ _⟩, fun i => ⟨opposite (read p.2 i), right _ _⟩)
  have inj : Function.Injective mix := by
    intro p q e
    apply Prod.ext
    · apply identify
      funext i
      exact congrArg Subtype.val (congrFun (congrArg Prod.fst e) i)
    · apply identify
      funext i
      apply injective
      exact congrArg Subtype.val (congrFun (congrArg Prod.snd e) i)
  have h := Fintype.card_le_of_injective mix inj
  simpa only [Nat.pow_two, Fintype.card_prod, Fintype.card_pi, Fintype.card_coe] using h

#print axioms translate
#print axioms twice
#print axioms square

end DrawPairs
