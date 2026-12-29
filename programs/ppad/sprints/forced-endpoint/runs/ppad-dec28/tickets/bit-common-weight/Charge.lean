import Mathlib.Algebra.Group.AddChar
import Mathlib.Data.Matrix.Rank
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic

namespace Common
open Finset
open scoped Classical

variable {X L K : Type} [Fintype X] [Fintype L] [AddCommGroup L] [Field K]

omit [Fintype L] [AddCommGroup L] in
lemma rankSum (A : L → Matrix X X K) (s : Finset L) :
    (∑ i ∈ s, A i).rank ≤ ∑ i ∈ s, (A i).rank := by
  induction s using Finset.induction_on with
  | empty => simp [Matrix.rank_zero]
  | @insert a s ha ih =>
    rw [sum_insert ha, sum_insert ha]
    let B := ∑ i ∈ s, A i
    refine le_trans ?_ (Nat.add_le_add_left ih (A a).rank)
    have sub : LinearMap.range ((A a + B).mulVecLin) ≤
        LinearMap.range (A a).mulVecLin ⊔ LinearMap.range B.mulVecLin := by
      rintro _ ⟨v, rfl⟩
      rw [Matrix.mulVecLin_add, LinearMap.add_apply]
      exact Submodule.mem_sup.mpr ⟨_, ⟨v, rfl⟩, _, ⟨v, rfl⟩, rfl⟩
    exact (Submodule.finrank_mono sub).trans
      (Submodule.finrank_add_le_finrank_add_finrank _ _)

def block (χ : X → X → AddChar L K) (g : Matrix X X K) (i : L) : Matrix X X K :=
  Matrix.of fun x y => g x y * χ x y i

/-- Extract a matrix supported on the old zero relation, allowing
    arbitrary and nonsymmetric values on its off-diagonal entries. -/
theorem extract (χ : X → X → AddChar L K) (diag : ∀ x, χ x x = 0)
    (odd : (Fintype.card L : K) = 1)
    (g : Matrix X X K) (unit : ∀ x, g x x = 1) :
    ∃ h : Matrix X X K, (∀ x, h x x = 1) ∧ (∀ x y, χ x y ≠ 0 → h x y = 0) ∧
      h.rank ≤ ∑ i, (block χ g i).rank := by
  refine ⟨∑ i, block χ g i, ?_, ?_, rankSum _ _⟩
  · intro x
    simp [Matrix.sum_apply, block, diag, unit, odd]
  · intro x y ne
    simp only [Matrix.sum_apply, block, Matrix.of_apply, ← mul_sum]
    rw [AddChar.sum_eq_ite, if_neg ne, mul_zero]

/-- Each added frequency multiplies the same original weight by a
    unit-diagonal matrix. All old ranks are charged on each slice. -/
theorem extend {E : Type} [Fintype E] (χ : X → X → AddChar L K)
    (p : E → Matrix X X K) (hp : ∀ e x, p e x x = 1)
    (g : Matrix X X K) (unit : ∀ x, g x x = 1)
    (r : ℕ) (bound : ∀ h : Matrix X X K, (∀ x, h x x = 1) →
      r ≤ ∑ i, (block χ h i).rank) :
    Fintype.card E * r ≤ ∑ e, ∑ i,
      (Matrix.of (fun x y => (g x y * p e x y) * χ x y i)).rank := by
  have lo (e : E) := bound (Matrix.of fun x y => g x y * p e x y)
    (fun x => by simp [unit, hp])
  simpa using Finset.sum_le_sum (s := Finset.univ) (fun e _ => lo e)

#print axioms extract
#print axioms extend

end Common
