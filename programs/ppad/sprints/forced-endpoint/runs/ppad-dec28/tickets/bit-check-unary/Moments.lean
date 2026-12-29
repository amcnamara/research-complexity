import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
noncomputable section

namespace UnaryCheck

variable {X I : Type} [Fintype X] [Fintype I]

-- The bound only needs approximation on the support. The constant
-- offset b can be arbitrary, since the signed test w has total zero.
theorem offset (w f : X → ℝ) (a : I → ℝ) (atom : I → X → ℝ) (b η B : ℝ)
    (zw : ∑ x, w x = 0)
    (err : ∀ x, w x ≠ 0 → |f x - (b + ∑ i, a i * atom i x)| ≤ η)
    (test : ∀ i, |∑ x, w x * atom i x| ≤ B) :
    |∑ x, w x * f x| ≤ (∑ x, |w x|) * η + (∑ i, |a i|) * B := by
  let g (x : X) := b + ∑ i, a i * atom i x
  have split : (∑ x, w x * f x) =
      (∑ x, w x * (f x - g x)) + ∑ x, w x * g x := by
    rw [← sum_add_distrib]
    exact sum_congr rfl fun x _ => by ring
  have affine : (∑ x, w x * g x) = ∑ i, a i * ∑ x, w x * atom i x := by
    simp only [g, mul_add, sum_add_distrib, ← sum_mul, zw, zero_mul, zero_add]
    simp only [mul_sum]
    rw [sum_comm]
    exact sum_congr rfl fun i _ => sum_congr rfl fun x _ => by ring
  rw [split, affine, sum_mul, sum_mul]
  refine (abs_add_le _ _).trans (add_le_add ?_ ?_)
  · refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun x _ => ?_)
    by_cases h : w x = 0
    · simp [h]
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left (err x h) (abs_nonneg _)
  · refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ => ?_)
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left (test i) (abs_nonneg _)

-- The same finite quadratic identity is used for the sampling variance
-- and for the row norms after suffix orthogonalization.
def energy (a : I → ℝ) (u : I → X → ℝ) : ℝ :=
  ∑ x, (∑ i, a i * u i x)^2

theorem expand (a : I → ℝ) (u : I → X → ℝ) :
    energy a u = ∑ i, ∑ j, a i * a j * ∑ x, u i x * u j x := by
  simp only [energy, pow_two, sum_mul_sum]
  rw [sum_comm]
  refine sum_congr rfl fun i _ => ?_
  rw [sum_comm]
  refine sum_congr rfl fun j _ => ?_
  rw [mul_sum]
  exact sum_congr rfl fun x _ => by ring

-- The ordered off-diagonal sum of products of centered values is
-- nonpositive. A pair of distinct sampled slots is uniform over this sum.
theorem covariance [DecidableEq X] (u : X → ℝ) (hz : ∑ x, u x = 0) :
    ∑ x, ∑ y ∈ univ.erase x, u x * u y ≤ 0 := by
  apply sum_nonpos
  intro x _
  have h := add_sum_erase univ (fun y => u x * u y) (mem_univ x)
  have he : (∑ y, u x * u y) = 0 := by rw [← mul_sum,hz,mul_zero]
  rw [he] at h
  exact (le_add_of_nonneg_left (mul_self_nonneg (u x))).trans h.le

-- Columns index equally likely outcomes, rows the centered signs in
-- distinct slots. The bound uses only the sign of each covariance.
theorem variance (u : I → X → ℝ) (m : ℝ)
    (diagonal : ∀ i, ∑ x, u i x * u i x ≤ m)
    (cross : ∀ i j, i ≠ j → ∑ x, u i x * u j x ≤ 0) :
    (∑ x, (∑ i, u i x)^2) ≤ (Fintype.card I : ℝ) * m := by
  classical
  have he := expand (fun _ => 1) u
  simp only [energy, one_mul] at he
  rw [he]
  calc
    _ ≤ ∑ _i : I, m := by
      apply sum_le_sum
      intro i _
      rw [← add_sum_erase _ _ (mem_univ i)]
      refine (add_le_of_nonpos_right ?_).trans (diagonal i)
      exact sum_nonpos fun j hj => cross i j (mem_erase.mp hj).1.symm
    _ = _ := by simp

-- Apply with q the unnormalized group sum, g the number of slots,
-- t the square root of g, and B = 1 + g * |population mean|.
theorem groupAverage (u : I → X → ℝ) (q : X → ℝ) (B t : ℝ)
    (ht : 0 ≤ t) (hg : t^2 = (Fintype.card I : ℝ))
    (diag : ∀ i, ∑ x, u i x * u i x ≤ (Fintype.card X : ℝ))
    (cross : ∀ i j, i ≠ j → ∑ x, u i x * u j x ≤ 0)
    (bound : ∀ x, |q x| ≤ B + |∑ i, u i x|) :
    t * (∑ x, |q x|) ≤ (Fintype.card X : ℝ) * (t * B + (Fintype.card I : ℝ)) := by
  have h : (∑ x, 2 * t * |q x|) ≤ ∑ x, (2 * t * B + t^2 + (∑ i, u i x)^2) := by
    apply sum_le_sum
    intro x _
    have hs := sq_nonneg (t - |∑ i, u i x|)
    rw [sub_sq, sq_abs] at hs
    linarith [mul_le_mul_of_nonneg_left (bound x) ht]
  rw [← mul_sum, sum_add_distrib, sum_const, card_univ, nsmul_eq_mul,hg] at h
  linarith [variance u (Fintype.card X : ℝ) diag cross]

-- A coefficient bound on all off-diagonal entries gives a two-sided
-- quadratic form bound. The diagonal itself is never charged.
theorem gramControl (a : I → ℝ) (u : I → X → ℝ) (n B : ℝ) (hb : 0 ≤ B)
    (diag : ∀ i, ∑ x, u i x * u i x = n)
    (off : ∀ i j, i ≠ j → |∑ x, u i x * u j x| ≤ B)
    (size : ((Fintype.card I : ℝ) - 1) * B ≤ n/2) :
    |energy a u - n * ∑ i, a i ^ 2| ≤ (n/2) * ∑ i, a i ^ 2 := by
  classical
  let gap (i j : I) := a i * a j * (∑ x, u i x * u j x) -
    (if i = j then n * a i ^ 2 else 0)
  have expr : energy a u - n * (∑ i, a i ^ 2) = ∑ i, ∑ j, gap i j := by
    rw [expand]
    simp [gap, sum_sub_distrib, mul_sum]
  let v (i : I) := B/2 * a i ^ 2
  have control (i j : I) :
      |gap i j| ≤ v i + v j - (if i = j then B * a i ^ 2 else 0) := by
    by_cases e : i = j
    · subst j
      simp [gap,diag,v]
      rw [show a i * a i * n - n * a i ^ 2 = 0 by ring, abs_zero]
      exact le_of_eq (by ring)
    simp only [gap,if_neg e,sub_zero,abs_mul,v]
    refine (mul_le_mul_of_nonneg_left (off i j e)
      (mul_nonneg (abs_nonneg _) (abs_nonneg _))).trans ?_
    have hl := mul_nonneg hb (sq_nonneg (|a i| - |a j|))
    rw [sub_sq, sq_abs, sq_abs] at hl
    linarith
  rw [expr]
  calc
    _ ≤ ∑ i, ∑ j, |gap i j| := by
      refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ => ?_)
      exact abs_sum_le_sum_abs _ _
    _ ≤ ∑ i, ∑ j, (v i + v j - (if i = j then B * a i ^ 2 else 0)) :=
      sum_le_sum fun i _ => sum_le_sum fun j _ => control i j
    _ = ((Fintype.card I : ℝ) - 1) * B * ∑ i, a i ^ 2 := by
      simp [sum_sub_distrib, sum_add_distrib, ← mul_sum, v]
      ring
    _ ≤ _ := mul_le_mul_of_nonneg_right size (sum_nonneg fun i _ => sq_nonneg _)

variable {J : Type} [Fintype J]

def mix (c : I → J → ℝ) (u : J → X → ℝ) (i : I) (x : X) :=
  ∑ j, c i j * u j x

theorem regroup (a : I → ℝ) (c : I → J → ℝ) (u : J → X → ℝ) :
    energy a (mix c u) = energy (fun j => ∑ i, a i * c i j) u := by
  unfold energy
  refine sum_congr rfl fun x _ => ?_
  simp only [mix, mul_sum, sum_mul, mul_assoc]
  rw [sum_comm]

-- R denotes the residuals on dead names. Orthogonality is required
-- only there. Both lists are evaluated with exactly the same matrix c.
theorem transfer (a : I → ℝ) (c : I → J → ℝ) (live dead : J → X → ℝ)
    (n B : ℝ) (hb : 0 ≤ B)
    (ld : ∀ i, ∑ x, live i x * live i x = n)
    (dd : ∀ i, ∑ x, dead i x * dead i x = n)
    (loff : ∀ i j, i ≠ j → |∑ x, live i x * live j x| ≤ B)
    (doff : ∀ i j, i ≠ j → |∑ x, dead i x * dead j x| ≤ B)
    (size : ((Fintype.card J : ℝ) - 1) * B ≤ n/2)
    (short : ∀ i, ∑ x, mix c dead i x * mix c dead i x ≤ n)
    (orth : ∀ i j, i ≠ j → ∑ x, mix c dead i x * mix c dead j x = 0) :
    energy a (mix c live) ≤ (3*n) * ∑ i, a i ^ 2 := by
  classical
  have h : energy a (mix c dead) ≤ n * (∑ i, a i ^ 2) := by
    rw [expand, mul_sum]
    apply sum_le_sum
    intro i _
    rw [sum_eq_single i]
    · rw [← pow_two, mul_comm n]
      exact mul_le_mul_of_nonneg_left (short i) (sq_nonneg _)
    · intro j _ ne
      rw [orth i j ne.symm,mul_zero]
    · intro hi
      exact False.elim (hi (mem_univ i))
  rw [regroup] at h ⊢
  let z (j : J) := ∑ i, a i * c i j
  have h₁ := (abs_le.mp (gramControl z live n B hb ld loff size)).2
  have h₂ := (abs_le.mp (gramControl z dead n B hb dd doff size)).1
  change energy z dead ≤ _ at h
  change energy z live ≤ _
  linarith

-- Convert the bound on row combinations into the bound on column
-- combinations used before stacking blocks.
theorem transposeBound (u : I → X → ℝ) (K : ℝ) (pos : 0 < K)
    (bound : ∀ a, energy a u ≤ K * ∑ i, a i ^ 2) (v : X → ℝ) :
    (∑ i, (∑ x, u i x * v x)^2) ≤ K * ∑ x, v x ^ 2 := by
  let a (i : I) := ∑ x, u i x * v x
  let t (x : X) := ∑ i, a i * u i x
  have h : ∑ x, t x * v x = ∑ i, a i ^ 2 := by
    simp only [t, sum_mul, mul_assoc]
    rw [sum_comm]
    refine sum_congr rfl fun i _ => ?_
    rw [← mul_sum,pow_two]
  have he := bound a
  change (∑ x, t x ^ 2) ≤ _ at he
  have aux : (∑ x, 2*K * (t x * v x)) ≤ ∑ x, (t x ^ 2 + K^2 * v x ^ 2) := by
    refine sum_le_sum fun x _ => ?_
    linarith [sq_nonneg (t x - K*v x)]
  rw [← mul_sum,h,sum_add_distrib,← mul_sum] at aux
  change (∑ i, a i ^ 2) ≤ _
  apply le_of_mul_le_mul_left _ pos
  linarith

#print axioms offset
#print axioms expand
#print axioms covariance
#print axioms variance

#print axioms groupAverage
#print axioms gramControl
#print axioms transfer
#print axioms transposeBound

end UnaryCheck
