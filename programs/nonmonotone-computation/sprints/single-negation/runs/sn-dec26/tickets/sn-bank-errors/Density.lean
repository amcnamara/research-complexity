import Std

/-! All means and bit correlations are scaled by the same denominator d.
The proof is the arithmetic step along a path, using strict density. -/

namespace BankErrors

def Reach (d x b : Int) : Prop := -d < 3*x ∧ 2*b ≤ d+x

theorem start (d : Int) (hd : 0 < d) : Reach d d 0 := by
  unfold Reach
  omega

theorem step (d x y b a c : Int) (hd : 0 < d)
    (prev : Reach d x b) (hb : b ≤ d-x) (bn : 0 ≤ b)
    (h0 : 0 ≤ a) (ha : a ≤ d+y) (hc : c ≤ d-y) (hac : a+c ≤ d)
    (edge : d*d < 3*(x*y + b*a)) :
    Reach d y c := by
  obtain ⟨m, n⟩ := prev
  have lo : -d < 3*y := by
    apply Classical.byContradiction; intro h
    have e₁ := Int.mul_le_mul_of_nonneg_right n h0
    have e₂ := Int.mul_le_mul_of_nonneg_left ha (show 0 ≤ d+x by omega)
    have e₃ := Int.mul_nonneg (show 0 ≤ d+3*x by omega) (show 0 ≤ -d-3*y by omega)
    simp only [Int.add_mul, Int.mul_add, Int.mul_sub, Int.mul_neg, Int.mul_assoc,
      ← Int.mul_left_comm (3 : Int) d y, ← Int.mul_left_comm (3 : Int) x y] at e₁ e₂ e₃
    omega
  refine ⟨lo, ?_⟩
  by_cases big : d ≤ 3*y
  · omega
  apply Classical.byContradiction; intro h
  have incoming : 2*a ≤ d-y := by omega
  by_cases small : 3*x ≤ d
  · have e₁ := Int.mul_le_mul_of_nonneg_right n h0
    have e₂ := Int.mul_le_mul_of_nonneg_left incoming (show 0 ≤ d+x by omega)
    have e₃ := Int.mul_nonneg (show 0 ≤ d-3*x by omega) (show 0 ≤ d+3*y by omega)
    simp only [Int.add_mul, Int.sub_mul, Int.mul_add, Int.mul_sub, Int.mul_assoc,
      ← Int.mul_left_comm (2 : Int) d a, ← Int.mul_left_comm (2 : Int) x a,
      ← Int.mul_left_comm (3 : Int) d y, ← Int.mul_left_comm (3 : Int) x y] at e₁ e₂ e₃
    omega
  · have e₁ := Int.mul_le_mul_of_nonneg_right hb h0
    have e₂ := Int.mul_le_mul_of_nonneg_left incoming (show 0 ≤ d-x by omega)
    have e₃ := Int.mul_nonneg (show 0 ≤ 3*x-d by omega) (show 0 ≤ d-3*y by omega)
    simp only [Int.add_mul, Int.sub_mul, Int.mul_add, Int.mul_sub, Int.mul_assoc,
      ← Int.mul_left_comm (2 : Int) d a, ← Int.mul_left_comm (2 : Int) x a,
      ← Int.mul_left_comm (3 : Int) d y, ← Int.mul_left_comm (3 : Int) x y] at e₁ e₂ e₃
    omega

theorem finish (d b : Int) (hd : 0 < d) : ¬Reach d (-d) b := by
  unfold Reach
  omega

#print axioms start
#print axioms step
#print axioms finish

end BankErrors
