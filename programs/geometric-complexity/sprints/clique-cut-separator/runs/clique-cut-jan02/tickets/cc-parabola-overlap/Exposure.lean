import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ExposedReadings
open Finset

/-- Value on g of a sum of p positive and n complemented literals. -/
noncomputable def cut (q p n : ℝ) : ℝ :=
  q^2 * (n-1)*(n-2)/2 +
  (2*q-1)*((n-1)*p - (n-2)*n) + (p-n)^2 - p - n

theorem atom (q p n : ℝ) (hq : 4 ≤ q) (hp : 0 ≤ p)
    (hn : n = 0 ∨ n = 1 ∨ 2 ≤ n) :
    0 ≤ cut q p n ∧ (cut q p n = 0 ↔ n = 0 ∧ p = q) := by
  rcases hn with e | e | hn
  · subst n
    have h : cut q p 0 = (p-q)^2 := by unfold cut; ring
    rw [h]
    exact ⟨sq_nonneg _, by simp [sub_eq_zero]⟩
  · subst n
    have h : 0 < cut q p 1 := by
      unfold cut
      nlinarith [sq_nonneg (2*p-3)]
    exact ⟨h.le, by simp [h.ne']⟩
  have hx : 0 ≤ n-2 := by linarith
  have hy : 4 ≤ (q-2)^2 := by nlinarith
  have hb : 0 < 2*(n-2)^2 - 3*(n-2) + 2 := by nlinarith [sq_nonneg (4*(n-2)-3)]
  have hc : 0 ≤ (2*q-1)*(n-1)-2*n-1 := by nlinarith
  have h : 0 < cut q p n := by
    unfold cut
    nlinarith [sq_nonneg p, mul_nonneg hp hc,
      mul_nonneg hx (sq_nonneg (q-4)),
      mul_nonneg (sq_nonneg (n-2)) (sub_nonneg.mpr hy)]
  exact ⟨h.le, by simp [h.ne', show n ≠ 0 by linarith]⟩

theorem rigidity {I : Type*} [Fintype I] (q : ℝ) (p n w : I → ℝ)
    (hq : 4 ≤ q) (hp : ∀ i, 0 ≤ p i)
    (hn : ∀ i, n i = 0 ∨ n i = 1 ∨ 2 ≤ n i) (hw : ∀ i, 0 < w i)
    (hz : ∑ i, w i * cut q (p i) (n i) = 0) (i : I) :
    n i = 0 ∧ p i = q := by
  have hs : ∀ j ∈ (univ : Finset I), 0 ≤ w j * cut q (p j) (n j) :=
    fun j _ => mul_nonneg (hw j).le (atom q _ _ hq (hp j) (hn j)).1
  exact (atom q _ _ hq (hp i) (hn i)).2.mp
    ((mul_eq_zero.mp ((sum_eq_zero_iff_of_nonneg hs).mp hz i (mem_univ i))).resolve_left
      (hw i).ne')

#print axioms atom
#print axioms rigidity
end ExposedReadings
