import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith

/-!
A common addition can use a single list of terms in the joined matrix.
The two physical lifts still pay separately. W denotes the price list.
C includes the tag for the negative block or a translated target word.
-/
namespace JoinedAddition

structure Factors (W C I : Type) [Fintype I] (T : W → C → ℝ) where
  left : W → I → ℝ
  right : I → C → ℝ
  left_nn : ∀ w i, 0 ≤ left w i
  right_nn : ∀ i c, 0 ≤ right i c
  eval : ∀ w c, ∑ i, left w i * right i c = T w c

variable {W C Z I J : Type} [Fintype I] [Fintype J]
  {T : W → C → ℝ} {B : W → Z → ℝ}

/-- One term per old index and one per common index on every crossed column.
    Neither index is copied for the possible choices of the other column. -/
def join (f : Factors W C I T) (g : Factors W Z J B) :
    Factors W (C × Z) (I ⊕ J) (fun w p => T w p.1 + B w p.2) where
  left w := Sum.elim (f.left w) (g.left w)
  right i p := Sum.elim (fun a => f.right a p.1) (fun b => g.right b p.2) i
  left_nn := by
    intro w i
    cases i with
    | inl a => exact f.left_nn w a
    | inr b => exact g.left_nn w b
  right_nn := by
    intro i p
    cases i with
    | inl a => exact f.right_nn a p.1
    | inr b => exact g.right_nn b p.2
  eval := by
    intro w p
    rw [Fintype.sum_sum_type]
    exact congrArg₂ (· + ·) (f.eval w p.1) (g.eval w p.2)

theorem common_width (f : Factors W C I T) (g : Factors W Z J B) :
    Nonempty (Factors W (C × Z) (I ⊕ J) (fun w p => T w p.1 + B w p.2)) ∧
      Fintype.card (I ⊕ J) = Fintype.card I + Fintype.card J := by
  exact ⟨⟨join f g⟩, Fintype.card_sum⟩

/-- The joint estimate is paid on the original sequence even if the
    common addition takes the resulting pair past a finite test cap. -/
theorem past_cap (old cost limit target : ℝ)
    (h : limit < old + 2 * cost) (ht : target ≤ limit) :
    target - 2 * cost < old := by linarith

#print axioms common_width
#print axioms past_cap
end JoinedAddition
