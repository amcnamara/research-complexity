import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Scalar identities for rare_reads.md. All probabilities, entropic
estimates and the existence of the strip masks are separate hand arguments. -/
namespace RareReads

-- At full horizontal coverage the weight gives precisely the claimed credit.
theorem longPoint (r w v : ℝ) (hw : w = 2 - v) :
    r + (r-1)*(1-v) = 1 + (r-1)*w := by
  rw [hw]
  ring

-- Vertical probability lost by the lottery is exactly one third.
theorem vertical (x a b c v h : ℝ) (ha : a = b+c*v)
    (hc : x*c = h) (hx : x*(1-b) = 1/3+h*v) :
    x*(1-a) = 1/3 := by
  rw [ha]
  have e := congrArg (fun s : ℝ => s*v) hc
  dsimp at e
  nlinarith only [e, hx]

theorem horizontal (x b t v h : ℝ) (hb : b = t-h*v)
    (hx : x*(1-b) = 1/3+h*v) :
    (1-x)*(1-b) = 2/3-t := by
  nlinarith only [hb, hx]

-- The terms from storing the strip names and restricting each vertical cancel.
theorem storage (c a L J b v exposure : ℝ) (ha : a = b+c*v)
    (hj : J = L*v) :
    exposure*J + (L-c*J) + (a*L-exposure*J) = (1+b)*L := by
  rw [hj, ha]
  ring

-- If list inclusion is charged after applying the exclusion, both cases fit.
theorem listDensity (d s : ℝ) (hs : 0 < s) : (d/s)*s = d :=
  div_mul_cancel₀ d hs.ne'

-- The two adverse cases are a miss on the vertical or on a horizontal.
theorem strictSlack (x a b z k : ℝ) (hx : 0 < x) (hy : x < 1)
    (hk : 0 < k) (hz : 0 < z)
    (hv : x*(1-a) = 1/3) (hh : (1-x)*(1-b)*k = 1/3) :
    x*(1-(a+z)) < 1/3 ∧ (1-x)*(1-(b+z))*k < 1/3 := by
  constructor
  · nlinarith only [hv, mul_pos hx hz]
  · have hp := mul_pos (mul_pos (sub_pos.mpr hy) hz) hk
    nlinarith only [hh, hp]

end RareReads
#print axioms RareReads.longPoint
#print axioms RareReads.vertical
#print axioms RareReads.horizontal
#print axioms RareReads.storage
#print axioms RareReads.listDensity
#print axioms RareReads.strictSlack
