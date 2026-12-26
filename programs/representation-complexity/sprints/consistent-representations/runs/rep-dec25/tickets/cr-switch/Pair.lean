import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A robust obstruction to one complex bilinear amplitude. -/

namespace SwitchPair

/-- A planar Gram determinant vanishes. -/
theorem plane (a b c d e f : ℝ) :
    ((a^2 + b^2)*(c^2 + d^2) - (a*c + b*d)^2)*(e^2 + f^2) =
    (c^2 + d^2)*(a*e + b*f)^2 - 2*(a*c + b*d)*(a*e + b*f)*(c*e + d*f) +
    (a^2 + b^2)*(c*e + d*f)^2 := by
  ring

/-- Polarization gives an upper bound on the absolute inner product. -/
theorem polar (a b c d : ℝ) :
    2*|a*c + b*d| ≤ (a^2 + b^2) + (c^2 + d^2) := by
  rcases le_total 0 (a*c + b*d) with h|h
  · rw [abs_of_nonneg h]
    nlinarith [sq_nonneg (a-c), sq_nonneg (b-d)]
  rw [abs_of_nonpos h]
  nlinarith [sq_nonneg (a+c), sq_nonneg (b+d)]

/-- The coefficient tolerance is one hundredth. A,B,C,D are the four
    squared norms, T,H,J,V are dot products ab,ad,bd,bc. -/
theorem local_gap (A B C D T H J V : ℝ)
    (ha : |A-1| ≤ 1/100) (hb : |B-1| ≤ 1/100)
    (hc : |C-1| ≤ 1/100) (hd : |D-2| ≤ 1/100)
    (ht : |T| ≤ 1/100) (hj : |J| ≤ 1/100) (hh : |H+V| ≤ 1/100)
    (hv : 2*|V| ≤ B+C)
    (gram : (A*B-T^2)*D = B*H^2 - 2*T*H*J + A*J^2) : False := by
  have hA := abs_le.mp ha
  have hB := abs_le.mp hb
  have hC := abs_le.mp hc
  have hD := abs_le.mp hd
  have hT := abs_le.mp ht
  have hJ := abs_le.mp hj
  have hH : |H| ≤ 102/100 := by
    have hV : |V| ≤ 101/100 := by linarith
    rw [abs_le]
    constructor <;> linarith [abs_le.mp hV, abs_le.mp hh]
  have ht2 : T^2 ≤ (1/100:ℝ)^2 := by nlinarith only [hT]
  have hj2 : J^2 ≤ (1/100:ℝ)^2 := by nlinarith only [hJ]
  have hh2 : H^2 ≤ (102/100:ℝ)^2 := by nlinarith only [abs_le.mp hH]
  have prod : |T*H*J| ≤ (1/100)*(102/100)*(1/100) := by
    rw [abs_mul, abs_mul]
    exact mul_le_mul (mul_le_mul ht hH (abs_nonneg _) (by norm_num))
      hj (abs_nonneg _) (by norm_num)
  have lower : (98/100:ℝ) ≤ A*B-T^2 := by
    have hab : (99/100:ℝ)*(99/100) ≤ A*B :=
      mul_le_mul (by linarith) (by linarith) (by norm_num) (by linarith)
    linarith
  have lhs : (98/100:ℝ)*(199/100) ≤ (A*B-T^2)*D :=
    mul_le_mul lower (by linarith) (by norm_num) (by linarith)
  have bh : B*H^2 ≤ (101/100:ℝ)*(102/100)^2 :=
    mul_le_mul (by linarith) hh2 (sq_nonneg _) (by norm_num)
  have aj : A*J^2 ≤ (101/100:ℝ)*(1/100)^2 :=
    mul_le_mul (by linarith) hj2 (sq_nonneg _) (by norm_num)
  linarith only [lhs, gram, bh, aj, (abs_le.mp prod).1]

#print axioms plane
#print axioms polar
#print axioms local_gap

end SwitchPair
