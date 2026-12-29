import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset

namespace WeakCuts

theorem opposite (a b c d t : ℕ) (ab : t ≤ a+b) (ac : t ≤ a+c)
    (db : t ≤ d+b) (dc : t ≤ d+c) :
    (t ≤ 2*a ∧ t ≤ 2*d) ∨ (t ≤ 2*b ∧ t ≤ 2*c) := by omega

theorem terminals (m a s : ℕ) (cap : s ≤ m + 6*a) (large : 7*m ≤ 6*s) :
    m ≤ 36*a := by omega

variable {X Y R : Type*}

theorem cs (s : Finset X) (f : X → ℝ) :
    (∑ x ∈ s, f x)^2 ≤ (s.card : ℝ) * ∑ x ∈ s, (f x)^2 := by
  simpa using sum_mul_sq_le_sq_mul_sq s (fun _ => (1 : ℝ)) f

/-- Row orthogonality implies the required rectangle bound. -/
theorem rect [Fintype Y] [DecidableEq X] (g : X → Y → ℝ)
    (N : ℝ) (rows : ∀ x z, ∑ y, g x y * g z y = if x = z then N else 0)
    (u : Finset X) (v : Finset Y) :
    (∑ y ∈ v, ∑ x ∈ u, g x y)^2 ≤ N * ((u.card : ℝ) * v.card) := by
  have aux : ∑ y, (∑ x ∈ u, g x y)^2 = (u.card : ℝ) * N := by
    simp_rw [sq, sum_mul, mul_sum]
    rw [sum_comm]
    refine Eq.trans (b := ∑ _x ∈ u, N) (sum_congr rfl ?_) ?_
    · intro x hx
      rw [sum_comm]
      simp [rows, hx]
    · simp
  calc
    _ ≤ (v.card : ℝ) * ∑ y ∈ v, (∑ x ∈ u, g x y)^2 := cs _ _
    _ ≤ (v.card : ℝ) * ∑ y, (∑ x ∈ u, g x y)^2 :=
      mul_le_mul_of_nonneg_left (sum_le_sum_of_subset_of_nonneg (subset_univ v)
        (fun _ _ _ => sq_nonneg _)) (Nat.cast_nonneg _)
    _ = _ := by rw [aux]; ring

/-- Positive skew forces a small rectangle. Counts are unnormalized. -/
theorem skew (s n θ N : ℝ) (hs : 0 ≤ s) (hn : 0 ≤ n)
    (ht : 0 < θ) (h : n < (1-θ)*s) (disc : (s-n)^2 ≤ N*(s+n)) :
    θ^2 * (s+n) ≤ 4*N := by
  have pos : 0 < s+n := by nlinarith [mul_nonneg ht.le hs]
  have d : θ*(s+n) ≤ 2*(s-n) := by
    have ns : n ≤ s := by nlinarith
    nlinarith [mul_le_mul_of_nonneg_left ns ht.le]
  have a := pow_le_pow_left₀ (mul_nonneg ht.le pos.le) d 2
  apply le_of_mul_le_mul_right _ pos
  nlinarith

/-- Cauchy inside one rectangle followed by an arithmetic mean.
    The factors f,g are the square roots of the two predictive masses. -/
theorem localBound (u : Finset X) (v : Finset Y) (f : X → ℝ) (g : Y → ℝ)
    (B : ℝ) (hb : 0 ≤ B) (area : (u.card : ℝ) * v.card ≤ B^2) :
    2 * ((∑ x ∈ u, f x) * ∑ y ∈ v, g y) ≤
      B * ((∑ x ∈ u, (f x)^2) + ∑ y ∈ v, (g y)^2) := by
  let a := ∑ x ∈ u, (f x)^2
  let b := ∑ y ∈ v, (g y)^2
  have ha : 0 ≤ a := sum_nonneg (fun _ _ => sq_nonneg _)
  have hb' : 0 ≤ b := sum_nonneg (fun _ _ => sq_nonneg _)
  have h : ((∑ x ∈ u, f x) * ∑ y ∈ v, g y)^2 ≤ B^2 * (a*b) := by
    rw [mul_pow]
    refine le_trans (mul_le_mul (cs u f) (cs v g) (sq_nonneg _)
      (mul_nonneg (Nat.cast_nonneg _) ha)) ?_
    rw [mul_mul_mul_comm]
    exact mul_le_mul_of_nonneg_right area (mul_nonneg ha hb')
  change _ ≤ B * (a + b)
  nlinarith only [h, sq_nonneg (B*(a-b)), mul_nonneg hb (add_nonneg ha hb')]

/-- Number of short pairs on all skew rectangles from per-record
    area bounds and the two normalizations. -/
theorem short (rs : Finset R) (u : R → Finset X) (v : R → Finset Y)
    (f : R → X → ℝ) (g : R → Y → ℝ) (count : R → ℝ) (M B N : ℝ)
    (hm : 0 ≤ M) (hb : 0 ≤ B)
    (area : ∀ i ∈ rs, ((u i).card : ℝ) * (v i).card ≤ B^2)
    (cheap : ∀ i ∈ rs, count i ≤ M * ((∑ x ∈ u i, f i x) * ∑ y ∈ v i, g i y))
    (hx : ∑ i ∈ rs, ∑ x ∈ u i, (f i x)^2 ≤ N)
    (hy : ∑ i ∈ rs, ∑ y ∈ v i, (g i y)^2 ≤ N) :
    ∑ i ∈ rs, count i ≤ M * B * N := by
  have h : ∑ i ∈ rs, 2 * count i ≤
      ∑ i ∈ rs, M * B * ((∑ x ∈ u i, (f i x)^2) + ∑ y ∈ v i, (g i y)^2) := by
    refine sum_le_sum ?_
    intro i hi
    have hi' := localBound _ _ (f i) (g i) B hb (area i hi)
    nlinarith only [cheap i hi, mul_le_mul_of_nonneg_left hi' hm]
  rw [← mul_sum, ← mul_sum, sum_add_distrib] at h
  nlinarith only [h, mul_le_mul_of_nonneg_left (add_le_add hx hy) (mul_nonneg hm hb)]

/-- Half the negative law tests a sweep. Interpolate its additive cost
    with a loss measured relative to the positive hit event. -/
theorem sweepTransfer (u vs vp r e σ : ℝ)
    (nonneg : 0 ≤ vs) (hr : 0 ≤ r) (cap : r ≤ 1)
    (sweep : u - vs ≤ σ) (localLoss : u - vp ≤ r*u + e) :
    u - vs - vp ≤ e + r*σ := by
  linarith only [localLoss, mul_le_mul_of_nonneg_left sweep hr,
    mul_le_mul_of_nonneg_right cap nonneg]

#print axioms sweepTransfer
#print axioms localBound
#print axioms short
#print axioms opposite
#print axioms terminals
#print axioms rect
#print axioms skew

end WeakCuts
