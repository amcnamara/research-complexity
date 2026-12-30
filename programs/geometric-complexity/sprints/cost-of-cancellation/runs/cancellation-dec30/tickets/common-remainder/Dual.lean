import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CommonRemainder
open Finset

variable {Ω I : Type*} [Fintype Ω] [Fintype I]

def pair (a x : Ω → ℝ) : ℝ := ∑ i, a i * x i

/-- A signed measure need only be nonnegative on the actual row functions. -/
theorem conePayment (F : I → Ω → ℝ) (g : I → ℝ) (a x : Ω → ℝ)
    (hg : ∀ j, 0 ≤ g j) (ha : ∀ j, 0 ≤ pair a (F j))
    (hx : ∀ i, x i = ∑ j, F j i * g j) : 0 ≤ pair a x := by
  have eq : pair a x = ∑ j, pair a (F j) * g j := by
    unfold pair
    simp_rw [hx, mul_sum, sum_mul, mul_assoc]
    exact sum_comm
  rw [eq]
  exact sum_nonneg fun j _ => mul_nonneg (ha j) (hg j)

/-- Formula (4), allowing a signed common shift and a different
nonnegative column at each word. No uniqueness of columns is used. -/
theorem twoColumns (F : I → Ω → ℝ) (g k : I → ℝ) (a b μ L T d : Ω → ℝ)
    (hg : ∀ j, 0 ≤ g j) (hk : ∀ j, 0 ≤ k j)
    (ha : ∀ j, 0 ≤ pair a (F j)) (hb : ∀ j, 0 ≤ pair b (F j))
    (mass : ∀ i, μ i = a i + b i)
    (first : ∀ i, L i + d i = ∑ j, F j i * g j)
    (second : ∀ i, T i + d i = ∑ j, F j i * k j) :
    -pair a L - pair b T ≤ pair μ d := by
  have h₁ := conePayment F g a (fun i => L i + d i) hg ha first
  have h₂ := conePayment F k b (fun i => T i + d i) hk hb second
  unfold pair at *
  simp_rw [mul_add, sum_add_distrib] at h₁ h₂
  simp_rw [mass, add_mul, sum_add_distrib]
  linarith

/-- A one-coordinate difference gives the lower estimate (15). -/
theorem blockCost (K b δ gain loss : ℝ) (hδ : δ ≤ 1/128) (hb : 0 ≤ b)
    (hK : 8*b ≤ K) (hg : (1-δ)*b/2 ≤ gain)
    (hl : loss ≤ (1+δ)*b^2) :
    K*b/4 ≤ K*gain-loss := by
  have kp : 0 ≤ K := by linarith
  have low : (127/128)*b/2 ≤ gain := by
    linarith [mul_le_mul_of_nonneg_right hδ hb]
  have high : loss ≤ (129/128)*b^2 := by
    linarith [mul_le_mul_of_nonneg_right hδ (sq_nonneg b)]
  linarith [mul_le_mul_of_nonneg_left low kp, mul_le_mul_of_nonneg_right hK hb,
    sq_nonneg b]

/-- The entropy budget leaves at least one eighth of the law for the test. -/
theorem intersection (u x p : ℝ) (hp : 0 < p)
    (entropy : p/2-p/2048 ≤ u*p+(1-u)*(p/4))
    (biased : x*(p/65)/2 ≤ p/800) : 1/8 ≤ u-x := by
  apply le_of_mul_le_mul_right _ hp
  linarith

/-- Signed changes in (21) can multiply the relative bound by C. -/
theorem recode (K C : ℝ) (hK : 0 ≤ K) (a price probe : I → ℝ)
    (cert : ∀ j, 2*K*|probe j| ≤ price j) (value : ℝ)
    (budget : ∑ j, |a j| * price j ≤ C*value) :
    2*K*|∑ j, a j * probe j| ≤ C*value := by
  calc
    _ ≤ 2*K * ∑ j, |a j * probe j| :=
      mul_le_mul_of_nonneg_left (abs_sum_le_sum_abs _ _) (by linarith)
    _ ≤ ∑ j, |a j| * price j := by
      rw [mul_sum]
      apply sum_le_sum
      intro j _
      rw [abs_mul, mul_left_comm]
      exact mul_le_mul_of_nonneg_left (cert j) (abs_nonneg _)
    _ ≤ _ := budget

#print axioms conePayment
#print axioms twoColumns
#print axioms blockCost
#print axioms intersection
#print axioms recode
end CommonRemainder
