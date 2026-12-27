import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Int.Basic

/- Fix the two start predicates and a proposed truth table. I indexes a vertex
   and a quantified occurrence. E indexes unordered pairs. For each i, a witness
   lies on the diagonal or uses one incident edge. Nonincident pairs never
   witness i. The same bit is used by all tests at either end of a pair. -/
namespace Signed
open scoped Classical
noncomputable section

def allowed (b mark : Bool) (w : Prop) : ℤ :=
  if b && !mark then 1 else if ¬w then 1 else 0

def point (b mark : Bool) (d : Prop) : ℤ :=
  (if mark then if b then -1 else 0 else 1) * allowed b mark d

variable {I E : Type} [Fintype I] [Fintype E]

theorem cancel (b : Bool) (d : Prop) (w : E → Prop) :
    (∑ mark : Bool, point b mark d * ∏ e, allowed b mark (w e)) =
      if (b = true ↔ d ∨ ∃ e, w e) then 1 else 0 := by
  rw [Fintype.sum_bool]
  have all : (∏ e, if ¬w e then (1 : ℤ) else 0) =
      if ¬∃ e, w e then 1 else 0 := by
    rw [Fintype.prod_boole]
    simp only [not_exists]
  simp only [ite_not] at all
  cases b <;> by_cases hd : d <;> by_cases hw : ∃ e, w e <;>
    simp [point, allowed, hd, all, hw]

variable [DecidableEq I] [DecidableEq E]

/-- Summing signed local factors and independent binary pair choices gives
    exactly the number of edge tables realizing every proposed existential bit. -/
theorem count (b : I → Bool) (d : I → Prop) (w : I → E → Bool → Prop) :
    (∑ marks : I → Bool,
      (∏ i, point (b i) (marks i) (d i)) *
        ∏ e, ∑ x : Bool, ∏ i, allowed (b i) (marks i) (w i e x)) =
    ∑ g : E → Bool, if (∀ i, b i = true ↔ d i ∨ ∃ e, w i e (g e))
      then (1 : ℤ) else 0 := by
  simp_rw [Fintype.prod_sum (κ := fun _ : E => Bool), Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun g _ => ?_
  calc
    _ = ∑ marks : I → Bool, ∏ i, (point (b i) (marks i) (d i) *
          ∏ e, allowed (b i) (marks i) (w i e (g e))) := by
        refine Finset.sum_congr rfl fun marks _ => ?_
        rw [Finset.prod_mul_distrib, Finset.prod_comm (γ := E) (α := I)]
    _ = ∏ i, ∑ m : Bool, (point (b i) m (d i) *
          ∏ e, allowed (b i) m (w i e (g e))) := by
        rw [Fintype.prod_sum]
    _ = _ := by
        simp_rw [cancel]
        rw [Fintype.prod_boole]

#print axioms cancel
#print axioms count

end
end Signed
