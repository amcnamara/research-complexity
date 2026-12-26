import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod

namespace CellProbe

/-- A compatible word y below a common probe w suffices if the
actual answer b is the same at both words. Cut values can change. -/
theorem transfer {Z V : Type} [Preorder Z] [Preorder V]
    (g : Z → V) (P : Z → V → Bool)
    (hg : Monotone g)
    (hp : ∀ z z' v v', z ≤ z' → v ≤ v' → P z v ≤ P z' v')
    (y w : Z) (b : Bool) (le : y ≤ w)
    (atY : P y (g y) = b) (atW : P w (g w) = b) :
    P w (g y) = b := by
  exact le_antisymm ((hp w w _ _ le_rfl (hg le)).trans atW.le)
    (atY.ge.trans (hp y w _ _ le le_rfl))

variable {a d n k t : ℕ} {X Z V : Type} [Fintype X] [Preorder Z] [Preorder V]

abbrev Columns (d k : ℕ) := {s : Finset (Fin d) // s.card = k}

/-- Rows index the selected outputs, d the nonreserved columns,
n the number of local controls, t the number of extra bits stored.
A fixed list of spare positions per k-set can be padded by repetitions.
The section labels need only determine the value at every common probe. -/
theorem count
    (u : X → Fin n → Bool) (unique : Function.Injective u)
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
    (same : ∀ l x x', label l x = label l x' →
      ∀ i, P l x (w i) (v x) = P l x' (w i) (v x')) :
    Fintype.card X ≤ (∏ l, Fintype.card (A l)) * d.choose k * 2^t := by
  have recover (l : Fin a) (x : X) (i : Fin d) (hi : i ∈ (free x).val) :
      P l x (w i) (v x) = u x (read l i) := by
    obtain ⟨y, le, cut, orig⟩ := compatible x i hi
    rw [← cut]
    exact transfer _ _ (hg x) (hp l x) y (w i) _ le (orig l) (actual l x i)
  let code : X → ((∀ l, A l) × Columns d k) × (Fin t → Bool) :=
    fun x => ((fun l => label l x, free x), fun p => u x (extra (free x) p))
  have inj : Function.Injective code := by
    intro x y eq
    obtain ⟨h, spare⟩ := Prod.mk.inj eq
    obtain ⟨labs, sets⟩ := Prod.mk.inj h
    apply unique
    funext j
    rcases cover (free x) j with ⟨l, i, hi, rfl⟩ | ⟨p, rfl⟩
    · have hj : i ∈ (free y).val := by rwa [← sets]
      exact (recover l x i hi).symm.trans
        ((same l x y (congrFun labs l) i).trans (recover l y i hj))
    · have val := congrFun spare p
      rwa [← sets] at val
  simpa [Columns, Fintype.card_fun] using Fintype.card_le_of_injective code inj

#print axioms transfer
#print axioms count

end CellProbe
