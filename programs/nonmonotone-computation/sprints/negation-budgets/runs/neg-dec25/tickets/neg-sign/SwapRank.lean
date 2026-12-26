import Mathlib.Data.Matrix.Rank
import Mathlib.LinearAlgebra.Matrix.Block
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Data.Real.Basic

namespace SwapRank

/-- On an isolated directed cycle with loops, an arc (middle bit)
meets its tail loop in a row and its head loop in a column. -/
def step (tail arc head : Bool) : Prop := tail ≠ arc ∧ arc ≠ head

theorem propagate {a b c : Bool} (h : step a b c) : a = c := by
  cases a <;> cases b <;> cases c <;> simp_all [step]

/-- The two arcs through the first private label suffice. -/
def consistent (left right : Bool) : Prop :=
  ∃ a u b : Bool, step left a u ∧ step u b right

theorem agree {l r : Bool} (h : consistent l r) : l = r := by
  obtain ⟨_, _, _, hu, hv⟩ := h
  exact (propagate hu).trans (propagate hv)

open Matrix

/-- Enumerate just the toggle words with nonzero amplitude, in decreasing
order of weight on the left. At or below the minimum accepted weight, a
nonzero hybrid must respect both incidences on each private two-arc path.
Any real row dictionary implementing the hybrid matrix pays for every word. -/
theorem charge {n m : ℕ} {K J : Type} [Fintype J]
    (word : Fin n → K → Bool) (distinct : Function.Injective word)
    (left right : Fin n → ℕ) (ordered : Antitone left)
    (total : ∀ i, left i + right i = m)
    (U : Matrix (Fin n) J ℝ) (V : Matrix J (Fin n) ℝ)
    (hit : ∀ i, (U * V) i i ≠ 0)
    (support : ∀ i j, left i + right j ≤ m → (U * V) i j ≠ 0 →
      ∀ k, consistent (word i k) (word j k)) :
    n ≤ Fintype.card J := by
  have h : (U * V).BlockTriangular id := by
    intro i j hji
    change j < i at hji
    by_contra hn
    have hle : left i + right j ≤ m :=
      (Nat.add_le_add_right (ordered hji.le) _).trans_eq (total j)
    have same : word i = word j := funext fun k => agree (support i j hle hn k)
    exact hji.ne (distinct same).symm
  have hu : IsUnit (U * V) := by
    rw [Matrix.isUnit_iff_isUnit_det, Matrix.det_of_upperTriangular h]
    exact isUnit_iff_ne_zero.mpr (Finset.prod_ne_zero_iff.mpr fun i _ => hit i)
  have bound := (Matrix.rank_mul_le_left U V).trans (Matrix.rank_le_card_width U)
  rw [Matrix.rank_of_isUnit _ hu, Fintype.card_fin] at bound
  exact bound

#print axioms propagate
#print axioms agree
#print axioms charge
end SwapRank
