import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic

/-!
Mass of the signed cubes in one free-coordinate slice.
Coordinates in the two counting spaces absorb the square roots of
the uniform probability weights. I indexes paired tensor basis vectors,
B indexes the expansion of a contrast into point indicators (pad by zero).
The tensor decomposition and the label probability are separate hypotheses
of the application in descent.md.
-/
namespace SignedLift
open Finset
variable {X Y I B : Type*} [Fintype X] [Fintype Y] [Fintype I] [Fintype B]
  [DecidableEq I]

def coef (e : I → X → ℝ) (f : X → ℝ) (i : I) : ℝ :=
  ∑ x, f x * e i x

def Frame (e : I → X → ℝ) : Prop :=
  ∀ i j, ∑ x, e i x * e j x = if i = j then 1 else 0

theorem bessel (e : I → X → ℝ) (f : X → ℝ) (he : Frame e) :
    ∑ i, coef e f i ^ 2 ≤ ∑ x, f x ^ 2 := by
  let p : X → ℝ := fun x => ∑ i, coef e f i * e i x
  have component (i : I) : coef e p i = coef e f i := by
    change (∑ x, (∑ j, coef e f j * e j x) * e i x) = _
    simp only [Finset.sum_mul]
    rw [sum_comm]
    unfold Frame at he
    simp_rw [mul_assoc, ← Finset.mul_sum, he]
    simp
  have dot (g : X → ℝ) :
      (∑ x, g x * p x) = ∑ i, coef e f i * coef e g i := by
    simp only [p, Finset.mul_sum]
    rw [sum_comm]
    refine sum_congr rfl ?_
    intro i _
    change _ = coef e f i * (∑ x, g x * e i x)
    rw [Finset.mul_sum]
    exact sum_congr rfl fun x _ => by ring
  have hsq := Finset.sum_nonneg (s := univ) (fun x _ => sq_nonneg (f x - p x))
  simp_rw [sub_sq, mul_assoc, pow_two (p _)] at hsq
  rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, dot, dot] at hsq
  simp_rw [component, ← pow_two] at hsq
  linarith

theorem slice (e : I → X → ℝ) (g : I → Y → ℝ) (u : X → ℝ) (v : Y → ℝ)
    (weights : I → B → ℝ) (he : Frame e) (hg : Frame g)
    (hu : ∑ x, u x ^ 2 ≤ 1) (hv : ∑ y, v y ^ 2 ≤ 1)
    (hw : ∀ i, ∑ b, |weights i b| ≤ 1) :
    ∑ i, ∑ b, |coef e u i * coef g v i * weights i b| ≤ 1 := by
  have U := (bessel e u he).trans hu
  have V := (bessel g v hg).trans hv
  calc
    _ ≤ ∑ i, (coef e u i ^ 2 + coef g v i ^ 2) / 2 := by
      refine sum_le_sum ?_
      intro i _
      simp_rw [abs_mul, ← Finset.mul_sum]
      refine (mul_le_of_le_one_right (by positivity) (hw i)).trans ?_
      nlinarith [sq_nonneg (|coef e u i| - |coef g v i|),
        sq_abs (coef e u i), sq_abs (coef g v i)]
    _ ≤ 1 := by rw [← sum_div, sum_add_distrib]; linarith

#print axioms bessel
#print axioms slice
end SignedLift
