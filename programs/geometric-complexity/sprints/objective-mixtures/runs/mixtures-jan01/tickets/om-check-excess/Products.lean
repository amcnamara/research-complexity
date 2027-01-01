import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! Checks used when forming differences and converting the lift bound. -/
namespace ExcessReview
open Finset

/-- One matched rectangle. This is applied to the original factors, before
taking any linear combinations with coefficients of either sign. -/
theorem separate {I J K : Type*} [Fintype K] (f : I → K → ℝ) (g : J → K → ℝ)
    (hf : ∀ i k, 0 ≤ f i k) (hg : ∀ j k, 0 ≤ g j k)
    (zero : ∀ i j, ∑ k, f i k * g j k = 0) (k : K) :
    (∀ i, f i k = 0) ∨ (∀ j, g j k = 0) := by
  by_cases h : ∀ i, f i k = 0
  · exact Or.inl h
  obtain ⟨i, hi⟩ := not_forall.mp h
  right
  intro j
  have nn (l : K) (_ : l ∈ univ) := mul_nonneg (hf i l) (hg j l)
  have e := (sum_eq_zero_iff_of_nonneg nn).mp (zero i j) k (mem_univ k)
  exact (mul_eq_zero.mp e).resolve_left hi

/-- A sign in a column is affine in the two bits left unfixed.
An edge contributes just the two cross terms, including for copies. -/
theorem edge (a b c d e f : ℝ) :
    let g := fun x y : ℝ => (a + b*x + c*y)*(d + e*x + f*y)
    (g 1 1 - g 1 (-1) - g (-1) 1 + g (-1) (-1)) / 8 = (b*f + c*e)/2 := by
  dsimp
  ring

/-- The same incidence estimate applied in the two orientations. -/
theorem separate_costs (s b u v x y : ℕ)
    (row : x ≤ 2*s^2 + 1 + u) (col : y ≤ 2*s^2 + v)
    (inc : ∀ d k : ℕ, (d = x ∨ d = y) → d ≤ 2*s^2 + k →
      (s^2-s)^2 ≤ b*(k + 3*s)) :
    (s^2-s)^2 ≤ b*(u+3*s+1) ∧ (s^2-s)^2 ≤ b*(v+3*s) := by
  constructor
  · rw [show u+3*s+1 = (u+1)+3*s by omega]
    exact inc x (u+1) (Or.inl rfl) (by omega)
  · exact inc y v (Or.inr rfl) col

/-- B stands for the cube root of 1+H, y for log N.
The two upper bounds on r*y use the contact cap and minimality of r. -/
theorem lengths (r y B L N s : ℝ)
    (hB : 1 ≤ B) (hy : 1 ≤ y) (hs : N ≤ 8*s)
    (small : 24*y+1 ≤ N/256) (cap : r*y ≤ 3*y + N/32768)
    (size : r ≤ 5*B) (len : L ≤ 8*r*y+1) :
    L ≤ s/16 ∧ L ≤ 41*B*y := by
  constructor
  · linarith
  · nlinarith [mul_le_mul_of_nonneg_right size (show 0 ≤ y by linarith)]

theorem uniform (a j N s L B y : ℝ) (ha : 0 ≤ a) (hj : 0 ≤ j)
    (hs : 5 ≤ s) (lo : N ≤ 8*s) (hi : 4*s ≤ N)
    (hB : 1 ≤ B) (hy : 1 ≤ y) (hL : L ≤ s/16) (len : L ≤ 41*B*y)
    (inc : let D := 4*s*L + 1
           (s^2 - s - D)^2 ≤ a*(j + 2*D + 3*s)) :
    N^4 ≤ 4*8^4*84 * (a*(j + N*B*y)) := by
  let D := 4*s*L + 1
  let t := s^2 - s - D
  have sp : 0 < s := by linarith
  have np : 0 < N := by linarith
  have by1 : 1 ≤ B*y := one_le_mul_of_one_le_of_one_le hB hy
  have tlo : s^2/2 ≤ t := by
    unfold t D
    nlinarith [mul_le_mul_of_nonneg_left hL sp.le]
  have big : N^2 ≤ 128*t := by
    have NN := mul_self_le_mul_self np.le lo
    rw [div_le_iff₀ (by norm_num : (0:ℝ)<2)] at tlo
    linarith only [NN,tlo]
  have left : N^4 ≤ 4*8^4*t^2 := by
    nlinarith [mul_self_le_mul_self (sq_nonneg N) big]
  have cost : j + 2*D + 3*s ≤ 84 * (j + N*B*y) := by
    have l1 := mul_le_mul_of_nonneg_left len sp.le
    have l2 := mul_le_mul_of_nonneg_right hi (show 0 ≤ B*y by linarith)
    have l3 := mul_le_mul_of_nonneg_left by1 np.le
    unfold D
    linarith
  have h : t^2 ≤ a*(j + 2*D + 3*s) := inc
  linarith [mul_le_mul_of_nonneg_left cost ha]

#print axioms separate
#print axioms edge
#print axioms separate_costs
#print axioms lengths
#print axioms uniform

end ExcessReview
