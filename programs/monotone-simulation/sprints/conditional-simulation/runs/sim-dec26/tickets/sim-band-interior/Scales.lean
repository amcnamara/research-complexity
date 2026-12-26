import Std

namespace InteriorScales

/- Keep all comparisons integral.  The surplus uses strict inequality. -/
theorem two (h R w D : Nat) (runs : R ≤ h)
    (width : (2*w-1)*D < h) : R + (2*w-1)*D < 2*h := by omega

theorem ample (k h R g D : Nat) (avg : h+R ≤ k*h)
    (width : 2*g*D ≤ h) :
    4*k*(h+R) + 4*k*(R + (4*k*g-1)*D) ≤ 4*k*(4*k*h) := by
  have loss : (4*k*g-1)*D ≤ 2*(k*h) := by
    have l := Nat.mul_le_mul_right D (Nat.sub_le (4*k*g) 1)
    have c := Nat.mul_le_mul_left (2*k) width
    have eq : 4*k*g*D = 2*k*(2*g*D) := by
      calc
        _ = (2*2)*k*g*D := rfl
        _ = _ := by ac_rfl
    rw [eq] at l
    rw [Nat.mul_assoc 2 k h] at c
    exact Nat.le_trans l c
  rw [← Nat.mul_add]
  apply Nat.mul_le_mul_left
  rw [Nat.mul_assoc 4 k h]
  omega

theorem span (s ell A b L : Nat) (nonempty : 1 ≤ A)
    (enough : ell*(2*A + b*L) ≤ s)
    (capacity : s ≤ A*(b+1)) : 2*ell ≤ b+1 := by
  have p := Nat.mul_le_mul_left ell (Nat.le_add_right (2*A) (b*L))
  have eq : ell*(2*A) = A*(2*ell) := by ac_rfl
  rw [eq] at p
  exact Nat.le_of_mul_le_mul_left (Nat.le_trans p (Nat.le_trans enough capacity)) nonempty

#print axioms two
#print axioms ample
#print axioms span

end InteriorScales
