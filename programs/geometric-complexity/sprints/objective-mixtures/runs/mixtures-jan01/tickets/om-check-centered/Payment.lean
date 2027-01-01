import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity


/-! Uniform payment over all finite generators and columns. The last lemma
takes the homogeneous cone duality implication as an explicit hypothesis. -/
namespace CenteredReview
open Finset
open scoped Classical

/-- A single positive multiplier also handles the case of no positive deficits.
Apply once to local relaxation errors, again to all chart-generator-column triples. -/
theorem dominates {A : Type*} [Fintype A] (f d : A → ℝ)
    (hd : ∀ i, 0 ≤ d i) (contact : ∀ i, d i = 0 → 0 ≤ f i) :
    ∃ γ : ℝ, 1 ≤ γ ∧ ∀ i, 0 ≤ f i + γ*d i := by
  let h (i : A) := max 0 (-f i/d i)
  have hh (i : A) (_ : i ∈ univ) : 0 ≤ h i := le_max_left _ _
  refine ⟨1 + ∑ i, h i, le_add_of_nonneg_right (sum_nonneg hh), fun i => ?_⟩
  rcases eq_or_lt_of_le (hd i) with e|pos
  · rw [← e,mul_zero,add_zero]
    exact contact i e.symm
  have top : -f i/d i ≤ ∑ j, h j :=
    (le_max_right _ _).trans (single_le_sum hh (mem_univ i))
  linarith [(div_le_iff₀ pos).mp top]

/-- The row set R can be infinite. A chart is fixed once per row even
at a tie. Each element of X denotes an entire (word, vertex) column.
Zero generators and zero inequality slots can pad unequal chart sizes. -/
theorem common {J G X I R : Type*} [Fintype J] [Fintype G] [Fintype X] [Fintype I]
    (chart : R → J) (f d : J → G → X → ℝ)
    (loss deficit : R → X → ℝ) (slack : J → R → I → ℝ)
    (nonneg : ∀ r i, 0 ≤ slack (chart r) r i)
    (hd : ∀ j g x, 0 ≤ d j g x)
    (contact : ∀ j g x, d j g x = 0 → 0 ≤ f j g x)
    (duality : ∀ j x γ, (∀ g, 0 ≤ f j g x + γ*d j g x) →
        ∃ b : I → ℝ, (∀ i, 0 ≤ b i) ∧ ∀ r, chart r = j →
          loss r x + γ*deficit r x = ∑ i, slack j r i * b i) :
    ∃ (γ : ℝ) (row : R → J → I → ℝ) (col : J → X → I → ℝ),
      1 ≤ γ ∧ (∀ r j i, 0 ≤ row r j i) ∧ (∀ j x i, 0 ≤ col j x i) ∧
      ∀ r x, loss r x + γ*deficit r x = ∑ j, ∑ i, row r j i * col j x i := by
  obtain ⟨γ,pos,h⟩ := dominates
    (fun t : J × G × X => f t.1 t.2.1 t.2.2)
    (fun t => d t.1 t.2.1 t.2.2)
    (fun t => hd _ _ _) (fun t => contact _ _ _)
  have coeff (j : J) (x : X) := duality j x γ (fun g => h (j,g,x))
  let col (j : J) (x : X) := (coeff j x).choose
  let row (r : R) (j : J) (i : I) := if chart r = j then slack j r i else 0
  refine ⟨γ,row,col,pos,?_,fun j x => (coeff j x).choose_spec.1,?_⟩
  · intro r j i
    unfold row
    split
    · rename_i e
      rw [← e]
      exact nonneg r i
    · exact le_rfl
  · intro r x
    rw [sum_eq_single (chart r)]
    · simpa [row,col] using (coeff (chart r) x).choose_spec.2 r rfl
    · intro j _ hj
      simp [row,Ne.symm hj]
    · simp

#print axioms dominates
#print axioms common

end CenteredReview
