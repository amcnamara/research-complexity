import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace Pieces

/-- Local dual equations cannot coexist with a signed witness. -/
theorem local_dual {ι : Type} (I : Finset ι)
    (a dir slack : ι → ℝ) (h : ∀ i ∈ I, dir i = 1 + slack i)
    (ha : ∑ i ∈ I, a i = 1)
    (hd : ∑ i ∈ I, a i * dir i = 0) (hs : 0 ≤ ∑ i ∈ I, a i * slack i) :
    False := by
  have e : ∑ i ∈ I, a i * dir i =
      (∑ i ∈ I, a i) + ∑ i ∈ I, a i * slack i := by
    rw [← sum_add_distrib]
    exact sum_congr rfl fun i hi => by rw [h i hi, mul_add, mul_one]
  linarith

/-- One successful piece kills the error factor even when several apply. -/
theorem cover {ι : Type} [DecidableEq ι] (I : Finset ι) (d a : ι → ℝ)
    (h : ∃ i ∈ I, d i = a i) :
    ∏ i ∈ I, (a i - d i) = 0 := by
  obtain ⟨i, hi, he⟩ := h
  exact prod_eq_zero hi (sub_eq_zero.mpr he.symm)

noncomputable def debit : List (ℝ × ℝ) → ℝ
  | [] => 0
  | (a, d) :: rest =>
      d * (rest.map Prod.fst).prod + (a-d)*debit rest

theorem telescope (t : List (ℝ × ℝ)) :
    debit t = (t.map Prod.fst).prod - (t.map fun x => x.1-x.2).prod := by
  induction t with
  | nil => simp [debit]
  | cons p t ih =>
    rcases p with ⟨a, d⟩
    simp only [debit, ih, List.map_cons, List.prod_cons]
    ring

/-- Individual signed products can be absorbed using two products
    and their share of the oriented mismatch budget. -/
theorem absorb (x y a b : ℝ) (hx : |x| ≤ a) (hy : |y| ≤ b) :
    0 ≤ (a+x)*(b-y) ∧ 0 ≤ (a-x)*(b+y) ∧
    ((a+x)*(b-y)+(a-x)*(b+y))/2 = a*b-x*y := by
  rw [abs_le] at hx hy
  exact ⟨mul_nonneg (by linarith) (by linarith),
    mul_nonneg (by linarith) (by linarith), by ring⟩

/-- The error is zero on the covered union. -/
theorem exact_shift (h a d e : ℝ) (he : e = 0) (hd : d = a - e) :
    h - d + (a - 1) = h - 1 := by linarith

/-- The monomial lift already blocks a signed extrapolation:
   the tagged part vanishes and the positive part has mass at least one. -/
theorem block {ι : Type} (I : Finset ι) (a pos tag : ι → ℝ)
    (ha : ∑ i ∈ I, a i = 1) (he : ∀ i ∈ I, tag i = 1 + pos i)
    (hp : 0 ≤ ∑ i ∈ I, a i * pos i)
    (ht : ∑ i ∈ I, a i * tag i = 0) : False :=
  local_dual I a tag pos he ha ht hp

#print axioms cover
#print axioms telescope
#print axioms absorb
#print axioms exact_shift
#print axioms block
end Pieces
