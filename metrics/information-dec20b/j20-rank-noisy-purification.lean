import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace NoisyPurification

/-- The two entries of a cat basis vector acquire the same output
    syndrome when XOR by an inner error pattern is corrected.
    A final Hadamard converts the relative sign to a bit flip. -/
theorem sign_to_bit (b p : ℝ) (hb : b^2 = 1) (hp : p^2 = 1) :
    ((1+b*p)/2)^2 + ((1-b*p)/2)^2 = 1 ∧
    ((1+b*p)/2)*((1-b*p)/2) = 0 := by
  have h : b^2*p^2 = 1 := by rw [hb, hp, one_mul]
  constructor <;> nlinarith

/-- Independence of the phase indicator and all earlier sites
    gives this parity multiplier. -/
theorem parity (x : ℝ) :
    (199/200)*x+(1/200)*(-x) = (99/100)*x := by
  ring

theorem rates : ((100:ℝ)/99)^8 ≤ 2 ∧ 4*(1/200:ℝ) ≤ (1/4:ℝ)^2 := by
  constructor <;> norm_num

/-- The distance lower bound survives output decoding. -/
theorem transfer (clean noisy recovered δ a : ℝ) (parent : a ≤ clean)
    (triangle : clean ≤ δ+recovered) (channel : recovered ≤ noisy) :
    a-δ ≤ noisy := by
  linarith

#print axioms sign_to_bit
#print axioms parity
#print axioms rates
#print axioms transfer
end NoisyPurification
