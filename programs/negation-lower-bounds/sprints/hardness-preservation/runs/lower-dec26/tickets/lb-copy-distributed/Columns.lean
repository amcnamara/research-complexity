import Cells

/- Use the pinned CellProbe.count with d the number of USED cells.
The array may have additional columns. Its coverage on all k-sets
implies the hypothesis after restricting to these d columns. -/
namespace Distributed

open CellProbe

variable {a d n k t : ℕ} {X Z V : Type} [Fintype X] [Preorder Z] [Preorder V]

/-- To charge a row, require a zero witness on a used column.
For the other rows allow singleton label types and assume no section
agreement. Their entries at the probes are already determined. -/
theorem countRows (u : X → Fin n → Bool) (unique : Function.Injective u)
    (read : Fin a → Fin d → Fin n) (extra : Columns d k → Fin t → Fin n)
    (cover : ∀ (S : Columns d k) (j : Fin n),
      (∃ l i, i ∈ S.val ∧ read l i = j) ∨ ∃ p, extra S p = j)
    (free : X → Columns d k)
    (g : X → Z → V) (P : Fin a → X → Z → V → Bool)
    (hg : ∀ x, Monotone (g x))
    (hp : ∀ l x z z' v v', z ≤ z' → v ≤ v' → P l x z v ≤ P l x z' v')
    (w : Fin d → Z) (v : X → V)
    (actual : ∀ l x i, P l x (w i) (g x (w i)) = u x (read l i))
    (compatible : ∀ x i, i ∈ (free x).val →
      ∃ y, y ≤ w i ∧ g x y = v x ∧ ∀ l, P l x y (g x y) = u x (read l i))
    (A : Fin a → Type) [∀ l, Fintype (A l)]
    (label : ∀ l, X → A l)
    (same : ∀ l, (∃ x i, u x (read l i) = false) →
      ∀ x x', label l x = label l x' →
        ∀ i, P l x (w i) (v x) = P l x' (w i) (v x')) :
    Fintype.card X ≤ (∏ l, Fintype.card (A l)) * d.choose k * 2^t := by
  classical
  let use (l : Fin a) := ∃ x i, u x (read l i) = false
  have high (l : Fin a) (absent : ¬ use l) (x : X) (i : Fin d) :
      u x (read l i) = true := by
    cases e : u x (read l i)
    · exact (absent ⟨x, i, e⟩).elim
    · rfl
  let Q (l : Fin a) (x : X) (z : Z) (b : V) := if use l then P l x z b else true
  apply CellProbe.count u unique read extra cover free g Q hg _ w v _ _ A label
  · intro l x x' h i
    by_cases hl : use l
    · simpa [Q, hl] using same l hl x x' h i
    · simp [Q, hl]
  · intro l x z z' b b' hz hb
    by_cases hl : use l
    · simpa [Q, hl] using hp l x z z' b b' hz hb
    · simp [Q, hl]
  · intro l x i
    by_cases hl : use l
    · simpa [Q, hl] using actual l x i
    · simp [Q, hl, high l hl x i]
  · intro x i hi
    obtain ⟨y, le, cut, orig⟩ := compatible x i hi
    refine ⟨y, le, cut, ?_⟩
    intro l
    by_cases hl : use l
    · simpa [Q, hl] using orig l
    · simp [Q, hl, high l hl x i]

#print axioms countRows

end Distributed
