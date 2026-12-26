import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The collisions and scalar recursive steps of linear.md and six.md. -/
namespace FlatRecursion
open Finset
variable {ι : Type*}

/-- The diagonal loss accounts for excess times the sum of the full and
capped masses. h equals 2 divided by the flat size. -/
theorem diagonalLoss (I : Finset ι) (A E : ι → ℝ) {e h b : ℝ}
    (he : ∑ i ∈ I, E i = e) (hh : h ≤ 1)
    (hE : ∀ i ∈ I, 0 ≤ E i)
    (cut : ∀ i ∈ I, 2*A i ≤ h*(1-E i)+b) :
    (∑ i ∈ I, ((A i + E i)^2-(A i)^2)) ≤ h*e+(1-h)*e^2+b*e := by
  have est : ∀ i ∈ I, (A i + E i)^2-(A i)^2 ≤ (h+(1-h)*e+b)*E i := by
    intro i hi
    have le : E i ≤ e := he ▸ single_le_sum (f := E) hE hi
    have lin := mul_le_mul_of_nonneg_left le (sub_nonneg.mpr hh)
    have val : 2*A i + E i ≤ h+(1-h)*e+b := by linarith [cut i hi]
    nlinarith only [mul_le_mul_of_nonneg_right val (hE i hi)]
  exact (sum_le_sum est).trans (by rw [← mul_sum, he]; exact le_of_eq (by ring))

/-- a = c_(s-1), b = c_s, h = 2^(1-s). -/
theorem coefficient {x a b h : ℝ} (hx : h*x = 1)
    (ha : 3*a = x-4) (hb : 3*b = 2*x-4) : (1-h)*(b-a) = 1+a := by
  have sub : 3*(b-a) = x := by linarith
  have prod := congrArg (fun y : ℝ => h*y) sub
  dsimp at prod
  linarith

theorem raiseDimension {e h a b d r L s : ℝ}
    (hab : a ≤ b) (hc : (1-h)*(b-a) = 1+a)
    (hd : d ≤ h*e+(1-h)*e^2)
    (hr : r ≤ e*(1-e)+a*(2*e-e^2)+(b-a)*d+L*s) :
    r-b*e ≤ L*s := by
  have c := congrArg (fun y : ℝ => y*(e-e^2)) hc
  dsimp at c
  linarith only [hr, c, mul_le_mul_of_nonneg_left hd (sub_nonneg.mpr hab)]

theorem collisionBound (I : Finset ι) (F : ι → ℝ) {a e r : ℝ}
    (sum : ∑ i ∈ I, F i = 1) (nn : ∀ i ∈ I, 0 ≤ F i)
    (hx : ∀ i ∈ I, F i ≤ 1/8+(7/8)*e)
    (ha : 4/3 ≤ a) (he : 0 ≤ e) (hr : 0 ≤ r) (ht : r+a*e ≤ 1-e) :
    (∑ i ∈ I, (F i)^2) ≤ 1/2 := by
  have small : e ≤ 3/7 := by linarith [mul_le_mul_of_nonneg_right ha he]
  have term : ∀ i ∈ I, F i ^ 2 ≤ (1/2)*F i := by
    intro i hi
    have hi' : F i ≤ 1/2 := by linarith [hx i hi]
    rw [sq]
    exact mul_le_mul_of_nonneg_right hi' (nn i hi)
  exact (sum_le_sum term).trans (by rw [← mul_sum, sum, mul_one])

/-- The two off-diagonal sums are p and q. The diagonal sums are a and b.
The coefficient L multiplies only the negative diagonal. -/
theorem sixSquared {a b p q u v L : ℝ}
    (hu : u^2 = a+2*p) (hv : v^2 = b+2*q)
    (hpq : p ≤ q) (hq : 0 ≤ q) (hlab : a ≤ L*b) (hl : 1 ≤ L) :
    u^2 ≤ L*v^2 := by
  rw [hu, hv]
  nlinarith only [hpq, hlab, mul_le_mul_of_nonneg_right hl hq]

theorem ratioClosure {L : ℝ} (hl : 1 ≤ L) (hs : L^2 ≤ L) : L = 1 := by
  nlinarith [sq_nonneg (L-1)]

#print axioms diagonalLoss
#print axioms coefficient
#print axioms raiseDimension
#print axioms collisionBound
#print axioms sixSquared
#print axioms ratioClosure

end FlatRecursion
