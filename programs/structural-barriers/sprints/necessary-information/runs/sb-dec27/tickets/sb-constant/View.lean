import Mathlib.Algebra.Module.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Abel

/-! The column indexed by an unqueried label j has a free diagonal.
For each slot, shifting that slot's diagonal value and its off-label
entries together leaves the restricted linear map unchanged. -/

noncomputable section
open Finset
open scoped BigOperators
namespace Restricted
abbrev ArrayOf (U I X : Type) := I → U → I → X

variable {U I X : Type} [DecidableEq I] [AddCommGroup X]

def diag (j : I) (R : ArrayOf U I X) (u : U) := R j u j

def change (j : I) (G : U → I) (R : ArrayOf U I X) (x : U → X) :
    ArrayOf U I X :=
  fun l u i => if l = j ∧ i ≠ G u then R l u i + (x u - diag j R u) else R l u i

lemma newDiag (j : I) (G : U → I) (miss : ∀ u, j ≠ G u)
    (R : ArrayOf U I X) (x : U → X) : diag j (change j G R x) = x := by
  funext u
  simp [diag, change, miss u, add_comm]

lemma other (j : I) (G : U → I) (R : ArrayOf U I X) (x : U → X)
    (l : I) (ne : l ≠ j) : change j G R x l = R l := by
  funext u i
  simp [change, ne]

lemma twice (j : I) (G : U → I) (miss : ∀ u, j ≠ G u) (R : ArrayOf U I X)
    (x y : U → X) : change j G (change j G R x) y = change j G R y := by
  funext l u i
  by_cases h : l = j ∧ i ≠ G u
  · simp only [change, diag, if_pos h, miss u, ne_eq, not_false_eq_true, and_self,
      ↓reduceIte, true_and]
    abel
  · simp [change, h]

/-- Splitting out the diagonal is a bijection with the zero-diagonal
array times the full tuple of free slot values. -/
def splitDiag (j : I) (G : U → I) (miss : ∀ u, j ≠ G u) :
    ArrayOf U I X ≃ {R : ArrayOf U I X // diag j R = 0} × (U → X) where
  toFun R := (⟨change j G R 0, newDiag j G miss R 0⟩, diag j R)
  invFun p := change j G p.1.val p.2
  left_inv R := by
    change change j G (change j G R 0) (diag j R) = R
    rw [twice j G miss]
    funext l u i
    simp [change]
  right_inv := by
    rintro ⟨⟨R, hR⟩, x⟩
    refine Prod.ext (Subtype.ext ?_) (newDiag j G miss R x)
    change change j G (change j G R x) 0 = R
    rw [twice j G miss]
    funext l u i
    simp [change, hR]

variable {K : Type} [Field K] [Module K X] [Fintype U] [Fintype I]

def domain (K : Type) [Field K] (u : U) (g : I) :=
  {z : U → I → K // (∑ i, if i = g then 0 else z u i) = 0}

def view (u : U) (g : I) (R : ArrayOf U I X) (z : domain K u g) (l : I) : X :=
  ∑ v, ∑ i, z.val v i • R l v i

theorem invisible (j : I) (G : U → I) (R : ArrayOf U I X) (u : U)
    (x y : U → X) (agree : ∀ v, v ≠ u → x v = y v) :
    view (K := K) u (G u) (change j G R x) = view u (G u) (change j G R y) := by
  funext z l
  refine sum_congr rfl fun v _ => ?_
  by_cases hv : v = u
  · subst v
    by_cases hl : l = j
    · subst l
      have same (a : U → X) : (∑ i, z.val u i • change j G R a j u i) =
          ∑ i, z.val u i • R j u i := by
        calc
          _ = ∑ i, (z.val u i • R j u i +
                    (if i = G u then 0 else z.val u i) • (a u - diag j R u)) := by
            refine sum_congr rfl fun i _ => ?_
            by_cases h : i = G u <;> simp [change, h, smul_add]
          _ = _ := by rw [sum_add_distrib, ← sum_smul, z.property, zero_smul, add_zero]
      rw [same, same]
    · rw [other j G R x l hl, other j G R y l hl]
  · simp only [change, agree v hv]

#print axioms splitDiag
#print axioms other
#print axioms invisible
end Restricted
