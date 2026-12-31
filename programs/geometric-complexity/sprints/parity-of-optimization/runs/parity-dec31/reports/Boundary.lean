import Mathlib.Data.Rat.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/- Arithmetic of the boundary test on named tied vertices.
   No graph for the target function is assumed or constructed here. -/
namespace Boundary
open Finset

def mark (d h q : ℚ) := q + (2*d-1)*h

/-- The deletion inequality has all its pair coefficients bounded above. -/
theorem inside (h e q d m : ℚ) (hp : 0 < h) (ep : 0 ≤ e)
    (dm : d ≤ m) (tol : d*e ≤ h/2)
    (del : 0 ≤ q+(d-1)*(2*h+e)) :
    h/2 ≤ mark d h q ∧ -2*m*h ≤ q := by
  unfold mark
  constructor
  · linarith
  · nlinarith [mul_le_mul_of_nonneg_right dm hp.le]

/-- The insertion inequality has all its pair coefficients bounded below. -/
theorem outside (h e q d : ℚ) (hp : 0 < h) (dp : 1 ≤ d)
    (tol : d*e ≤ h/2) (ins : q+d*(2*h-e) ≤ 0) :
    mark d h q ≤ -(h/2) ∧ q < 0 := by
  unfold mark
  constructor
  · linarith
  · nlinarith [mul_le_mul_of_nonneg_right dp hp.le]

def gap (m a : ℚ) := (4*m+4)*a

/-- Both terms take the displayed base, strictly. -/
theorem present (m h a f : ℚ) (hp : 0 < h) (mp : 2 ≤ m)
    (ok : h/2 ≤ a) (low : -2*m*h ≤ f) :
    0 < gap m a ∧ 0 < gap m a + f := by
  unfold gap
  have hm : 0 < 4*m+4 := by linarith
  have e := mul_le_mul_of_nonneg_left ok hm.le
  constructor <;> nlinarith [mul_pos hm hp]

/-- Neither term takes the displayed base. No lower bound on f is needed. -/
theorem absent (m h a f : ℚ) (hp : 0 < h) (mp : 2 ≤ m)
    (bad : a ≤ -(h/2)) (upper : f ≤ 3*h) :
    gap m a < 0 ∧ gap m a + f < 0 := by
  unfold gap
  have hm : 0 < 4*m+4 := by linarith
  have e := mul_le_mul_of_nonneg_left bad hm.le
  constructor <;> nlinarith [mul_le_mul_of_nonneg_right mp hp.le]

theorem two_marks (a b K : ℚ) (pos : 0 < K) :
    K*(a+b) - max (K*a) (K*b) = K*min a b := by
  rcases le_total a b with h | h
  · rw [min_eq_left h, max_eq_right (mul_le_mul_of_nonneg_left h pos.le)]
    ring
  · rw [min_eq_right h, max_eq_left (mul_le_mul_of_nonneg_left h pos.le)]
    ring

theorem contribution (base other f : ℚ) (pick : Bool)
    (h : if pick then other < base ∧ other < base + f
         else base < other ∧ base + f < other) :
    max (base+f) other - max base other = if pick then f else 0 := by
  cases pick <;> simp at h ⊢
  · rw [max_eq_right h.2.le, max_eq_right h.1.le, sub_self]
  · rw [max_eq_left h.2.le, max_eq_left h.1.le]
    ring

theorem total {I : Type} (items : Finset I) (A B f : I → ℚ) (keep : I → Bool)
    (id : ∀ i ∈ items, A i - B i = if keep i then f i else 0) (s t : ℚ) :
    (s + ∑ i ∈ items, A i) - (t + ∑ i ∈ items, B i) =
      s - t + ∑ i ∈ items, if keep i then f i else 0 := by
  have e := sum_congr (rfl : items = items) id
  rw [sum_sub_distrib] at e
  linarith

#print axioms inside
#print axioms outside
#print axioms present
#print axioms absent
#print axioms two_marks
#print axioms contribution
#print axioms total
end Boundary
