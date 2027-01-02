import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PaidCover
open Finset

/-- Perturb two extensions in opposite directions. Their values on
all required rows are unchanged when the perturbation vanishes there. -/
theorem outside (a b t : ℝ) (h : max a b < |t|) :
    a + t < 0 ∨ b - t < 0 := by
  rcases lt_abs.mp h with h | h
  · right
    linarith [le_max_right a b]
  · left
    linarith [le_max_left a b]

/-- The column selects a signed coefficient. Row indicators of the
two orientations are independent of that selection. -/
theorem mismatch (u v B a : ℝ) (hu : u = 0 ∨ u = 1) (hv : v = 0 ∨ v = 1)
    (ha : |a| ≤ B) :
    0 ≤ u ∧ 0 ≤ (1-v)*(B-a) ∧ 0 ≤ 1-u ∧ 0 ≤ v*(B+a) ∧
    u*((1-v)*(B-a))+(1-u)*(v*(B+a)) = B*(u-v)^2-a*(u-v) := by
  obtain ⟨h, h'⟩ := abs_le.mp ha
  rcases hu with rfl | rfl <;> rcases hv with rfl | rfl <;>
    refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> linarith

theorem pay {I : Type*} (s : Finset I) (u v a : I → ℝ) (B b : ℝ)
    (hx : 0 ≤ b + ∑ i ∈ s, a i * u i)
    (hy : b + ∑ i ∈ s, a i * v i ≤ -1) :
    0 ≤ b + ∑ i ∈ s, a i * u i ∧ 0 ≤ -(b + ∑ i ∈ s, a i * v i) - 1 ∧
    (∑ i ∈ s, (B*(u i-v i)^2-a i*(u i-v i))) +
      (b + ∑ i ∈ s, a i*u i) + (-(b + ∑ i ∈ s, a i*v i)-1) =
      B*(∑ i ∈ s, (u i-v i)^2)-1 := by
  refine ⟨hx, by linarith, ?_⟩
  simp_rw [mul_sub, sum_sub_distrib, ← mul_sum]
  ring

/-- In a valid header, a strictly negative layer forces the
target count, agreement across parallel routes, and a small error. -/
theorem guard (L W E z : ℤ) (hL : 0 < L) (hW : 0 ≤ W) (hE : 0 ≤ E)
    (h : L*(z^2-1+E)+W < 0) : z = 0 ∧ E = 0 ∧ W < L := by
  have hl : z^2-1+E < 0 := by
    by_contra! hp
    linarith [mul_nonneg (le_of_lt hL) hp]
  have h0 : z = 0 := by
    rcases lt_trichotomy z 0 with hn | he | hp
    · have ha : z+1 ≤ 0 := hn
      nlinarith
    · exact he
    · have ha : 1 ≤ z := hp
      nlinarith
  subst z
  have h1 : E = 0 := by
    have : E < 1 := by linarith
    exact le_antisymm (Int.le_of_lt_add_one this) hE
  subst E
  exact ⟨rfl, rfl, by linarith⟩

#print axioms outside
#print axioms mismatch
#print axioms pay
#print axioms guard
end PaidCover
