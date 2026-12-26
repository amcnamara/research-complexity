import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

/-! The dyadic gap and the local identity for an exact branching join.
All identities are over the reals, including at weight zero. -/

namespace BranchJoin

variable {ι κ : Type} [Fintype ι] [Fintype κ]

/-- At the first level the second term is zero. At every later level
the multiplier of the recursive list is twice a square. -/
def gap (x u : ℝ) : ℕ → ℝ
  | 0 => 0
  | k + 1 => (x ^ (2^k) - u ^ (2^k))^2 + 2*u^(2^k)*gap x u k

theorem square_step (x u : ℝ) (k : ℕ) :
    gap x u (k+2) = (x^(2^(k+1)) - u^(2^(k+1)))^2 +
       2*(u^(2^k))^2 * gap x u (k+1) := by
  rw [gap, ← pow_mul, ← pow_succ]

theorem dyadic (w x : ι → ℝ) (u : ℝ)
    (mass : ∑ i, w i = 1) (mean : ∑ i, w i * x i = u) (k : ℕ) :
    (∑ i, w i * gap (x i) u k) = (∑ i, w i * (x i)^(2^k)) - u^(2^k) := by
  induction k with
  | zero => simp [gap, mean]
  | succ k ih =>
    have h (i : ι) : w i * gap (x i) u (k+1) =
        w i * (x i)^(2^(k+1)) + w i * u^(2^(k+1)) +
        2*u^(2^k) * (w i * gap (x i) u k - w i * (x i)^(2^k)) := by
      rw [gap, pow_succ 2 k, pow_mul, pow_mul]
      ring
    simp_rw [h]
    rw [Finset.sum_add_distrib, Finset.sum_add_distrib, ← Finset.sum_mul, mass,
      ← Finset.mul_sum, Finset.sum_sub_distrib, ih]
    rw [show u^(2^(k+1)) = (u^(2^k))^2 by rw [pow_succ 2 k, pow_mul]]
    ring

/-- x and y below are the p-th powers of the two scaled child errors.
The mixed term has positive sign because p is even. -/
noncomputable def splitCost (l x y : ℝ) : ℝ :=
  (x-1)^2 / 16 + (y-1)^2 / 16 + l/2 * (x-y)^2

theorem split (l x y : ℝ) :
    (x+y)/8 + l*x*y + splitCost l x y =
      1/8 + (1/16+l/2)*(x^2+y^2) := by
  unfold splitCost
  ring

theorem row (w x y : κ → ℝ) (l d u g : ℝ)
    (h : g = d + (∑ j, w j * ((x j+y j)/8 + l*x j*y j)) - u) :
    g + (∑ j, w j * splitCost l (x j) (y j)) =
      d + (∑ j, w j)/8 + (1/16+l/2) * (∑ j, w j * (x j^2+y j^2)) - u := by
  rw [h, sub_add_eq_add_sub, add_assoc, ← Finset.sum_add_distrib]
  have e (j : κ) :
      w j * ((x j+y j)/8 + l*x j*y j) + w j * splitCost l (x j) (y j) =
        w j * (1/8) + (1/16+l/2) * (w j * (x j^2+y j^2)) := by
    rw [← mul_add, split]
    ring
  simp_rw [e]
  rw [Finset.sum_add_distrib, ← Finset.sum_mul, ← Finset.mul_sum]
  ring

/-- The negative mixed residual is an observation in the convex combination. -/
theorem scaled_error (h A δ z : ℝ) (w x y : κ → ℝ) (ha : 0 < A) (hh : 0 < h)
    (hs : δ + ∑ j, w j = 1)
    (hz : ∑ j, w j * ((1 - h / (8*A) * x j) * (1 - h / (8*A) * y j)) = z) :
    A * ((1-z)/h) =
      A*δ/h + ∑ j, w j * (x j/8 + y j/8 + h/(64*A) * (-(x j * y j))) := by
  have aux (j : κ) :
      w j * (x j/8 + y j/8 + h/(64*A) * (-(x j * y j))) =
        A/h * (w j - w j * ((1 - h / (8*A) * x j) * (1 - h / (8*A) * y j))) := by
    field_simp
    ring
  simp_rw [aux]
  rw [← Finset.mul_sum, Finset.sum_sub_distrib, hz,
    show (∑ j, w j) = 1-δ by linarith only [hs]]
  ring

/-- All local squares after summing the rows. X and Y are the vectors
of p-th powers, the row losses U are the scaled parent p-th powers. -/
theorem join (X : ι → ℝ) (Y : κ → ℝ) (L : ι → ℝ) (R : κ → ℝ)
    (cost U b : ℝ)
    (rows : cost = b + (∑ i, L i * X i^2) + (∑ j, R j * Y j^2) - U) :
    1 - U = ((1 - ∑ i, X i^2) + (1 - ∑ j, Y j^2))/4 +
      (1/2 - b) + (∑ i, (1/4 - L i) * X i^2) + (∑ j, (1/4 - R j) * Y j^2) + cost := by
  simp_rw [sub_mul]
  rw [Finset.sum_sub_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
      ← Finset.mul_sum, rows]
  ring

theorem root (g f z : ℝ) (eqn : g = f*z) :
    g = f/2 * (z^2 + (1 - (1-z)^2)) := by
  rw [eqn]
  ring

#print axioms scaled_error
#print axioms square_step
#print axioms dyadic
#print axioms row
#print axioms join
#print axioms root

end BranchJoin
