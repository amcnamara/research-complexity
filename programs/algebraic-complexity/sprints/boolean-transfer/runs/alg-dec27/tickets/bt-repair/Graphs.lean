import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic

/-! The graph intersection used in cutoff.md and the support bound
under arbitrary coordinate sign changes used in bodies.md. -/
namespace ShiftGraphs
open Polynomial

variable {F : Type} [Field F] [Fintype F] [DecidableEq F]

def agree (f g : F[X]) : Finset F :=
  Finset.univ.filter fun x => f.eval x = g.eval x

theorem diagonal (f : F[X]) : (agree f f).card = Fintype.card F := by
  simp [agree]

theorem overlap {D : ℕ} {f g : F[X]} (ne : f ≠ g)
    (hf : f.natDegree ≤ D) (hg : g.natDegree ≤ D) :
    (agree f g).card ≤ D := by
  have sub : agree f g ⊆ (f-g).roots.toFinset := by
    intro x hx
    have eq := (Finset.mem_filter.mp hx).2
    rw [Multiset.mem_toFinset, mem_roots (sub_ne_zero.mpr ne), IsRoot.def, eval_sub]
    exact sub_eq_zero.mpr eq
  exact (Finset.card_le_card sub).trans ((Multiset.toFinset_card_le _).trans
    ((card_roots' (f-g)).trans ((natDegree_sub_le f g).trans (max_le hf hg))))

/-- The sum ranges over exactly the coordinates where the two graph
indicators are both one. The multiplier can change at every point. -/
theorem signed {D : ℕ} {f g : F[X]} (ne : f ≠ g)
    (hf : f.natDegree ≤ D) (hg : g.natDegree ≤ D)
    (s : F → ℝ) (hs : ∀ x, |s x| ≤ 1) :
    |∑ x ∈ agree f g, s x| ≤ D := by
  calc
    _ ≤ ∑ x ∈ agree f g, |s x| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ _x ∈ agree f g, (1 : ℝ) := Finset.sum_le_sum fun x _ => hs x
    _ = ((agree f g).card : ℝ) := by simp
    _ ≤ (D : ℝ) := by exact_mod_cast overlap ne hf hg

#print axioms diagonal
#print axioms overlap
#print axioms signed

end ShiftGraphs
