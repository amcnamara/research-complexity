import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RadialExchange
open Finset
noncomputable section

def g (x : ℝ) : ℝ := (x-1)*(x-2)/2

theorem pair_difference (x u v : ℝ) :
    g (x+u+v) - g (x+u) - g (x+v) + g x = u*v := by
  unfold g
  ring

/-- With two fixed incoming labels, each single coefficient and the
    aggregate of the double coefficients with a given removal are zero. -/
theorem remove_singles {ι : Type*} (B : Finset ι) (u b : ι → ℝ) (L : ℝ)
    (two : ∑ j ∈ B, u j = 2)
    (changes : ∀ j, b j + u j * L = 0)
    (inside : (∑ j ∈ B, b j) + L = 0) :
    L = 0 ∧ ∀ j, b j = 0 := by
  have z : ∑ j ∈ B, (b j + u j * L) = 0 := sum_eq_zero fun j _ => changes j
  rw [sum_add_distrib, ← sum_mul, two] at z
  have h : L = 0 := by linarith
  exact ⟨h, fun j => by simpa [h] using changes j⟩

/-- Coefficients of any nonnegative mixture that gives a zero entry
    at positive mass must themselves give zero there. -/
theorem contact {ι : Type*} [Fintype ι] (p h : ι → ℝ) (res : ℝ)
    (hp : ∀ i, 0 < p i) (hh : ∀ i, 0 ≤ h i) (hr : 0 ≤ res)
    (entry : (∑ i, p i * h i) + res = 0) :
    ∀ i, h i = 0 := by
  intro i
  have hi : p i * h i ≤ ∑ j, p j * h j :=
    single_le_sum (f := fun j => p j * h j)
      (fun j _ => mul_nonneg (hp j).le (hh j)) (mem_univ i)
  by_contra hne
  have hpos : 0 < h i := lt_of_le_of_ne (hh i) (Ne.symm hne)
  have hp' := mul_pos (hp i) hpos
  linarith

theorem count (r m : ℤ) :
    2*(1+r*m) + (r*(r-1)-2) + (m*(m-1)-2) =
      (r+m)*(r+m-1)-2 := by ring

#print axioms pair_difference
#print axioms remove_singles
#print axioms contact
#print axioms count
end
end RadialExchange
