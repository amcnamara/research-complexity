import Mathlib.Data.Matrix.Rank

namespace MatchedCut

abbrev Word (n : ℕ) := Fin n → Bool

/-- A bond factorization restricted to a promised identity matrix. -/
theorem identity_cost {F : Type} [Field F] {h D : ℕ}
    (A : Matrix (Word h) (Fin D) F) (B : Matrix (Fin D) (Word h) F)
    (agree : ∀ i j, (A * B) i j = if i = j then 1 else 0) :
    2 ^ h ≤ D := by
  have hM : A * B = 1 := by ext i j; exact (agree i j).trans Matrix.one_apply.symm
  have bound := (Matrix.rank_mul_le_left A B).trans A.rank_le_card_width
  rw [hM, Matrix.rank_one] at bound
  simpa [Word, Fintype.card_fun] using bound

/-- Mark only the leaves carrying independent data bits. -/
inductive Shape where
  | leaf (data : Bool)
  | fork (left right : Shape)

def count : Shape → ℕ
  | .leaf b => if b then 1 else 0
  | .fork l r => count l + count r

inductive EdgeBelow : Shape → Shape → Prop where
  | left (l r : Shape) : EdgeBelow l (.fork l r)
  | right (l r : Shape) : EdgeBelow r (.fork l r)
  | descendL {u l r : Shape} : EdgeBelow u l → EdgeBelow u (.fork l r)
  | descendR {u l r : Shape} : EdgeBelow u r → EdgeBelow u (.fork l r)

/-- Descend through children still containing more than two thirds. -/
theorem balanced (t : Shape) (d : ℕ) (hd : 2 ≤ d) (ht : 2*d < 3 * count t) :
    ∃ u, EdgeBelow u t ∧ d ≤ 3 * count u ∧ 3 * count u ≤ 2*d := by
  induction t with
  | leaf b => cases b <;> simp [count] at ht
              omega
  | fork l r il ir =>
    simp only [count] at ht
    by_cases hl : 2*d < 3*count l
    · obtain ⟨u,e,a,b⟩ := il hl
      exact ⟨u, .descendL e, a, b⟩
    by_cases hr : 2*d < 3*count r
    · obtain ⟨u,e,a,b⟩ := ir hr
      exact ⟨u, .descendR e, a, b⟩
    by_cases hh : d ≤ 3*count l
    · exact ⟨l, .left l r, hh, by omega⟩
    · exact ⟨r, .right l r, by omega, by omega⟩

#print axioms balanced
#print axioms identity_cost
end MatchedCut
