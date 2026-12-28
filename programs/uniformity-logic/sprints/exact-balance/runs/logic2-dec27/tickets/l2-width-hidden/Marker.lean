import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! Finite checks used in the obstruction to positive site readings. -/
namespace HiddenMarker

open Finset

/-- The terms may be weighted events. The two unit hypotheses are respectively
the unconditional one and the one on each of the terms themselves. -/
theorem pointwise {Ω I : Type*} [Fintype Ω] [Fintype I]
    (w total : Ω → ℝ) (term : I → Ω → ℝ)
    (nonneg : ∀ x, 0 ≤ w x)
    (expand : ∀ x, ∑ i, term i x = total x)
    (unit : ∑ x, w x * (total x - 1) = 0)
    (test : ∀ i, ∑ x, term i x * (w x * (total x - 1)) = 0)
    (x : Ω) (hx : 0 < w x) : total x = 1 := by
  let d := fun y => w y * (total y - 1)
  have cross : ∑ y, total y * d y = 0 := by
    calc
      _ = ∑ y, ∑ i, term i y * d y := by
        simp_rw [← Finset.sum_mul, expand]
      _ = ∑ i, ∑ y, term i y * d y := Finset.sum_comm
      _ = 0 := Finset.sum_eq_zero fun i _ => test i
  let v := fun y => (total y - 1) * d y
  have nn : ∀ y, 0 ≤ v y := by
    intro y
    dsimp only [v, d]
    rw [mul_left_comm]
    exact mul_nonneg (nonneg y) (mul_self_nonneg _)
  have zero : ∑ y, v y = 0 := by
    dsimp only [v]
    simp_rw [sub_mul, one_mul, sum_sub_distrib]
    exact sub_eq_zero.mpr (cross.trans unit.symm)
  have bound : v x ≤ ∑ y, v y :=
    single_le_sum (f := v) (fun y _ => nn y) (mem_univ x)
  rw [zero] at bound
  rcases mul_eq_zero.mp (le_antisymm bound (nn x)) with h | h
  · exact sub_eq_zero.mp h
  · exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left hx.ne')

/-- On a fixed graph take the terms that are positive, padded to one finite
index type. Any two consecutive such terms on this graph occur jointly. -/
theorem anchored {I V : Type*} [Fintype I]
    (t : ℕ → I → ℝ) (name : ℕ → I → V)
    (next : V → V) (actual : ℕ → V) (endCol : ℕ)
    (normalized : ∀ a, a ≤ endCol → ∑ i, t a i = 1)
    (anchor : ∀ i, 0 < t 0 i → name 0 i = actual 0)
    (walk : ∀ a, a < endCol → actual (a+1) = next (actual a))
    (compat : ∀ a, a < endCol → ∀ i j, 0 < t a i → 0 < t (a+1) j →
      name (a+1) j = next (name a i)) :
    ∀ a, a ≤ endCol → ∀ i, 0 < t a i → name a i = actual a := by
  intro a
  induction a with
  | zero => exact fun _ => anchor
  | succ a ih =>
    intro ha j hj
    have le : a ≤ endCol := Nat.le_of_succ_le ha
    have pos : ∃ i, 0 < t a i := by
      by_contra h
      have small : ∑ i, t a i ≤ 0 :=
        Finset.sum_nonpos fun i _ => le_of_not_gt (fun hi => h ⟨i, hi⟩)
      rw [normalized a le] at small
      exact (not_le_of_gt zero_lt_one) small
    obtain ⟨i, hi⟩ := pos
    rw [compat a ha i j hi hj, ih le i hi, walk a ha]

/-- x,y are the two successive scaled inverse coordinates at a boundary,
and a,b their integer floors. The ramp direction is part of each premise. -/
theorem carries (x y : ℝ) (a b : ℤ)
    (ax : a ≤ x) (xa : x < a + 1) (by' : b ≤ y) (yb : y < b + 1) :
    ((0 ≤ 2*x-y ∧ 2*x-y ≤ 1/2) → -1 ≤ 2*a-b ∧ 2*a-b ≤ 1) ∧
    ((0 ≤ 3*y-x ∧ 3*y-x ≤ 1/2) → -1 ≤ a-3*b ∧ a-3*b ≤ 2) := by
  constructor
  · rintro ⟨lo, hi⟩
    have p : (-2 : ℤ) < 2*a-b := by
      have : (-2 : ℝ) < 2*(a : ℝ)-b := by linarith
      exact_mod_cast this
    have q : 2*a-b < (2 : ℤ) := by
      have : 2*(a : ℝ)-b < (2 : ℝ) := by linarith
      exact_mod_cast this
    omega
  · rintro ⟨lo, hi⟩
    have p : (-2 : ℤ) < a-3*b := by
      have : (-2 : ℝ) < (a : ℝ)-3*b := by linarith
      exact_mod_cast this
    have q : a-3*b < (3 : ℤ) := by
      have : (a : ℝ)-3*b < (3 : ℝ) := by linarith
      exact_mod_cast this
    omega

#print axioms pointwise
#print axioms anchored
#print axioms carries

end HiddenMarker
