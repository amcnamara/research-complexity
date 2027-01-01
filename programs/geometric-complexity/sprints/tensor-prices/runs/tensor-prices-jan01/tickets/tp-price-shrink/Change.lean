import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Entrywise identities used in the marked facet test. -/
namespace FacetChange
open Finset

variable {I : Type*} [Fintype I]

/-- Centred displacements have exactly the prescribed product term,
    even when the left and right scales differ. -/
theorem centered (u v a b d : ℝ) (x y : I → ℝ)
    (hx : ∑ i, x i = 0) (hy : ∑ i, y i = 0)
    (hxy : ∑ i, x i * y i = (Fintype.card I : ℝ) * d) :
    ∑ i, (u + a*x i) * (v - b*y i) =
      (Fintype.card I : ℝ) * (u*v - a*b*d) := by
  calc
    _ = ∑ i, (u*v + a*v*x i - b*u*y i - a*b*(x i*y i)) :=
      sum_congr rfl (fun i _ => by ring)
    _ = _ := by
      rw [sum_sub_distrib, sum_sub_distrib, sum_add_distrib, sum_const, card_univ,
        nsmul_eq_mul, ← mul_sum, ← mul_sum, ← mul_sum, hx, hy, hxy]
      ring

/-- On old zeros require no displacement. Positive coordinates need bounded variation. -/
theorem preserve {u a x m M : ℝ} (hu : 0 ≤ u) (ha : 0 ≤ a)
    (hs : x = 0 ∨ m ≤ u) (hx : -M ≤ x) (hm : a*M ≤ m) :
    0 ≤ u + a*x := by
  rcases hs with h | h
  · simpa [h] using hu
  · linarith [mul_le_mul_of_nonneg_left hx ha]

/-- A shared collection of nonnegative increases cancels precisely the excess. -/
theorem simultaneous (s d : I → ℝ) (w e k : ℝ)
    (hd : ∑ i, d i = k + w) :
    (∑ i, (s i - e*d i)) + e*w = ∑ i, s i - e*k := by
  rw [sum_sub_distrib, ← mul_sum, hd]
  ring

/-- The positive hull separation slack and both clipping terms. -/
theorem clip (a w y l : I → ℝ) :
    (∑ i, a i*(1-y i)*l i) - 1 =
    ((∑ i, (w i-y i)*l i) - 1) + (∑ i, (a i-w i)*l i) +
     ∑ i, (1-a i)*y i*l i := by
  have he : (∑ i, a i*(1-y i)*l i) =
      (∑ i, (w i-y i)*l i) + (∑ i, (a i-w i)*l i) +
      ∑ i, (1-a i)*y i*l i := by
    rw [← sum_add_distrib, ← sum_add_distrib]
    exact sum_congr rfl (fun i _ => by ring)
  rw [he]
  ring

/-- A rank-t signed residual with bounded factor coordinates admits
    t+1 nonnegative products after the stated constant addition. -/
theorem simplex (u c : I → ℝ) (δ h : ℝ)
    (ht : 0 < (Fintype.card I : ℝ))
    (hu : ∀ i, -δ ≤ u i ∧ u i ≤ δ)
    (hc : ∀ i, -1 ≤ c i ∧ c i ≤ 1)
    (hh : 2*(Fintype.card I : ℝ)*h = 3*(Fintype.card I : ℝ) - ∑ i, c i) :
    (∀ i, 0 ≤ δ + u i ∧ 0 ≤ c i + h) ∧
    0 ≤ (Fintype.card I : ℝ)*δ - ∑ i, u i ∧ 0 ≤ h ∧
    (∑ i, (δ+u i)*(c i+h)) + ((Fintype.card I : ℝ)*δ - ∑ i, u i)*h =
      3*(Fintype.card I : ℝ)*δ + ∑ i, u i*c i := by
  have su : ∑ i, u i ≤ (Fintype.card I : ℝ)*δ := by
    have e := sum_le_sum (s := (univ : Finset I)) (fun i _ => (hu i).2)
    simpa only [sum_const, card_univ, nsmul_eq_mul] using e
  have sc : ∑ i, c i ≤ (Fintype.card I : ℝ) := by
    have e := sum_le_sum (s := (univ : Finset I)) (fun i _ => (hc i).2)
    simpa only [sum_const, card_univ, nsmul_eq_mul, mul_one] using e
  have h1 : 1 ≤ h := by
    apply le_of_mul_le_mul_left _ ht
    linarith
  refine ⟨fun i => ⟨?_, ?_⟩, sub_nonneg.mpr su, by linarith, ?_⟩
  · linarith [(hu i).1]
  · linarith [(hc i).1]
  · have he : (∑ i, (δ+u i)*(c i+h)) =
        (∑ i, (δ*c i + δ*h + h*u i + u i*c i)) :=
        sum_congr rfl (fun i _ => by ring)
    rw [he, sum_add_distrib, sum_add_distrib, sum_add_distrib,
      sum_const, card_univ, nsmul_eq_mul, ← mul_sum, ← mul_sum]
    linarith [congrArg (fun z : ℝ => δ*z) hh]

/-- At a quarter shift the residual is corrected using three quarters. -/
theorem restore (a e y : ℝ) :
    y + (3*e/4 + (a-e-y)) = a-e/4 := by ring

#print axioms centered
#print axioms preserve
#print axioms simultaneous
#print axioms clip
#print axioms simplex
#print axioms restore
end FacetChange
