import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Mixed

/-- The same variable part is present in both reserved expansions
    although their affine offsets need not agree. -/
theorem discount (a b x A B : ℝ) (hab : b ≤ a)
    (ha : 0 ≤ A) (hb : 0 ≤ B)
    (hu : a+x ≤ A) (hl : -(b+x) ≤ B) :
    |x+(a+b)/2| ≤ A+B := by
  exact abs_le.mpr ⟨by linarith, by linarith⟩

/-- Centering the carry terms. The coefficient z has zero mean. -/
theorem center (z u c : ℝ) : z*u = z*(u+c)-c*z := by ring

/-- An individual contribution after centering. -/
theorem paid (x z cost : ℝ) (hz : |z| ≤ 2) (hx : 4*|x| ≤ cost) :
    2*|z*x| ≤ cost := by
  rw [abs_mul]
  linarith [mul_le_mul_of_nonneg_right hz (abs_nonneg x)]

/-- A step of telescoping the signed binary difference. -/
theorem carry (p q a b c r r' : ℝ) (h : 2*r' = r+p-q) :
    p*a+q*b =
      (q+r')*(a+b) - r'*(c+b-a) + r'*c-r*a := by
  have h' := congrArg (fun z : ℝ => z*a) h
  dsimp at h'
  linarith

/-- Strict exclusion averaged over actual column encodings. -/
theorem anchor (T L count α err tot gain : ℝ)
    (ht : 0 < T) (he : 2*|err| ≤ α)
    (h : ((T-count*L)*α + L*tot - gain)/T + err < 0) :
    (T/2-count*L)*α + L*tot < gain := by
  have h' : ((T-count*L)*α + L*tot - gain)/T < α/2 := by
    linarith [neg_le_abs err]
  linarith [(div_lt_iff₀ ht).mp h']

#print axioms discount
#print axioms center
#print axioms paid
#print axioms carry
#print axioms anchor
end Mixed
