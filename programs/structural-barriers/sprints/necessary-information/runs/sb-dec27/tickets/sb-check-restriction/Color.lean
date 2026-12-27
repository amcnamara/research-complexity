import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

open Finset
open scoped BigOperators

/-! Paired coloring against a finite family of tests. The entries of a
test are the differences of its two scores on each pair. A fixed family
can include all possible message menus, including both orientations. -/

noncomputable section
namespace RestrictionCheck
variable {I F : Type} [Fintype F]

def signed (b : Bool) (x : ℝ) := if b then x else -x

def pot (A : F → I → ℝ) (r : ℝ) (s : Finset I) (b : I → Bool) : ℝ :=
  ∑ f, ∏ i ∈ s, (1 + r * signed (b i) (A f i))

private theorem choosePairs (A : F → I → ℝ) (r : ℝ) (s : Finset I) :
    ∃ b, pot A r s b ≤ Fintype.card F := by
  classical
  induction s using Finset.induction_on with
  | empty =>
    exact ⟨fun _ => false, by simp [pot]⟩
  | insert i s hi ih =>
    obtain ⟨b, hb⟩ := ih
    have split : pot A r (insert i s) (Function.update b i true) +
        pot A r (insert i s) (Function.update b i false) = 2 * pot A r s b := by
      unfold pot
      rw [← sum_add_distrib, Finset.mul_sum]
      refine sum_congr rfl fun f _ => ?_
      have keep (d : Bool) : (∏ j ∈ s, (1 + r * signed (Function.update b i d j) (A f j))) =
          ∏ j ∈ s, (1 + r * signed (b j) (A f j)) := by
        refine prod_congr rfl fun j hj => ?_
        rw [Function.update_of_ne (show j ≠ i by rintro rfl; contradiction)]
      rw [prod_insert hi, prod_insert hi, keep, keep, Function.update_self,
        Function.update_self]
      simp only [signed, if_true, Bool.false_eq_true, if_false]
      ring
    by_cases h : pot A r (insert i s) (Function.update b i true) ≤ Fintype.card F
    · exact ⟨_, h⟩
    exact ⟨Function.update b i false, by linarith only [split, hb, h]⟩

private theorem factor {x r : ℝ} (hr : 0 < r) (small : r ≤ 1/2) (hx : |x| ≤ 1) :
    Real.exp (r*x - 2*r^2) ≤ 1 + r*x := by
  let y := r*x
  have hy : |y| ≤ r := by
    rw [show y = r*x from rfl, abs_mul, abs_of_pos hr]
    exact mul_le_of_le_one_right hr.le hx
  have lo : 1/2 ≤ 1+y := by linarith only [(abs_le.mp hy).1, small]
  have pos : 0 < 1+y := by linarith only [lo]
  have sq : y^2 ≤ r^2 := sq_le_sq.mpr (by rwa [abs_of_pos hr])
  have rat : y - 2*r^2 ≤ y/(1+y) := by
    rw [le_div_iff₀ pos]
    nlinarith only [sq, mul_le_mul_of_nonneg_left lo (sq_nonneg r)]
  refine (Real.exp_le_exp.mpr rat).trans ?_
  have aux := Real.add_one_le_exp (-(y/(1+y)))
  rw [Real.exp_neg] at aux
  have aux' : (1+y)⁻¹ ≤ (Real.exp (y/(1+y)))⁻¹ := by
    refine le_trans (le_of_eq ?_) aux
    field_simp
  exact (inv_le_inv₀ pos (Real.exp_pos _)).mp aux'

/-- Splitting the pairs according to b controls all test sums at once.
For two-sided control put each test and its negative in the family. -/
theorem paired [Fintype I] (A : F → I → ℝ) (bound : ∀ f i, |A f i| ≤ 1)
    (ε : ℝ) (pos : 0 < ε) (small : ε ≤ 1)
    (size : (Fintype.card F : ℝ) < Real.exp (ε^2 * Fintype.card I / 8)) :
    ∃ b : I → Bool, ∀ f,
      (∑ i, signed (b i) (A f i)) < ε * Fintype.card I := by
  let r := ε/4
  have hr : 0 < r := by unfold r; linarith only [pos]
  have half : r ≤ 1/2 := by unfold r; linarith only [small]
  obtain ⟨b, hb⟩ := choosePairs A r (univ : Finset I)
  have step (f : F) (i : I) :
      Real.exp (r * signed (b i) (A f i) - 2*r^2) ≤
        1 + r * signed (b i) (A f i) := by
    apply factor hr half
    cases b i <;> simpa [signed] using bound f i
  have nonneg (f : F) (_ : f ∈ (univ : Finset F)) :
      0 ≤ ∏ i, (1 + r * signed (b i) (A f i)) :=
    prod_nonneg fun i _ => (Real.exp_pos _).le.trans (step f i)
  refine ⟨b, fun f => ?_⟩
  have a : Real.exp (∑ i, (r * signed (b i) (A f i) - 2*r^2)) <
      Real.exp (ε^2 * Fintype.card I / 8) := by
    rw [Real.exp_sum]
    refine lt_of_le_of_lt ?_ (lt_of_le_of_lt hb size)
    exact (prod_le_prod (fun _ _ => (Real.exp_pos _).le) (fun i _ => step f i)).trans
      (single_le_sum nonneg (mem_univ f))
  rw [Real.exp_lt_exp, sum_sub_distrib, ← Finset.mul_sum, sum_const,
      card_univ, nsmul_eq_mul] at a
  apply lt_of_mul_lt_mul_left _ hr.le
  dsimp [r] at *
  linarith only [a]

#print axioms paired
end RestrictionCheck
