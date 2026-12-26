import Std

namespace FaceTrials

/-- Clearing the sample denominator. u is the rank sum and (h,e) the
    list length and permitted number of errors. -/
theorem budget (u h e w : Nat) (length : 0 < h)
    (price : 2*e < h)
    (sample : 300*u ≤ (100*w + 6)*h)
    (slack : 100*((w+1)*(3*e-h)) ≤ 9*h) :
    u / (h-2*e) ≤ w := by
  have hh : (w+1)*(3*e) ≤ (w+1)*(3*e-h) + (w+1)*h := by
    rw [← Nat.left_distrib]
    exact Nat.mul_le_mul_left _ (by omega)
  have hw : (w+1)*(h-2*e) + (w+1)*(2*e) = (w+1)*h := by
    rw [← Nat.left_distrib, Nat.sub_add_cancel (by omega)]
  rw [Nat.le_iff_lt_add_one, Nat.div_lt_iff_lt_mul (by omega)]
  simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_assoc,
    Nat.mul_left_comm w 2 e, Nat.mul_left_comm w 3 e] at hh hw sample slack ⊢
  omega

/-- The positive odd cut, including equality at both error boundaries. -/
theorem odd (u y e b j : Nat) (pos : 0 < b) (label : Bool)
    (no : label = false → y ≤ e) (yes : label = true → e+b ≤ y) :
    ((j+1)*b ≤ u ∨ (j*b ≤ u ∧ (j+1)*b+e ≤ u+y)) ↔
      2*j+1 ≤ 2*(u/b) + label.toNat := by
  have hj := Nat.le_div_iff_mul_le pos (x := j) (y := u)
  have hnext := Nat.le_div_iff_mul_le pos (x := j+1) (y := u)
  rw [Nat.add_mul, Nat.one_mul] at hnext ⊢
  cases label <;> simp_all <;> omega

theorem row (r i f : Nat) (hf : f ≤ 1) :
    (r+i)/3 ≤ (r+1+f+i)/3 ∧ (r+1+f+i)/3 ≤ (r+i)/3+1 := by
  omega

theorem votes (r f : Nat) (hf : f ≤ 1) :
    ((r+1+f)/3 - r/3) + ((r+2+f)/3 - (r+1)/3) +
    ((r+3+f)/3 - (r+2)/3) = 1+f := by
  omega

theorem saving (r i k d : Nat) (hi : i ≤ 2) (hw : r+d ≤ 3*k) :
    (r+i)/3 + d/3 ≤ k := by
  omega

end FaceTrials
#print axioms FaceTrials.budget
#print axioms FaceTrials.odd
#print axioms FaceTrials.row
#print axioms FaceTrials.votes
#print axioms FaceTrials.saving
