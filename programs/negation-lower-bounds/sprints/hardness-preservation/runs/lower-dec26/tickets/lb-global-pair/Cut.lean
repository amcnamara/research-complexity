import Mathlib.Tactic.Linarith
import Mathlib.Data.Real.Basic

namespace OrbitCut

/-- Test for a present edge. Omitting the edge costs the indicator
    'hit' of whether that edge contributes to the red absence count. -/
def keep (baseline cap redDeg miss blue hit : ℤ) : Prop :=
  baseline + cap + hit ≤ redDeg + miss + blue

/-- Double counting red degrees and the definition of the absence
    count turn the gate into a comparison of two excesses. -/
theorem count (m cap redDeg miss blue hit red excess delta marked : ℤ)
    (cut : red - blue = redDeg + excess - (m + delta))
    (flags : miss = cap - red + marked) :
    keep m cap redDeg miss blue hit ↔ excess + hit ≤ delta + marked := by
  unfold keep
  constructor <;> intro h <;> linarith

theorem regular (m cap redDeg miss blue red : ℤ)
    (cut : red - blue = redDeg - m)
    (flags : miss = cap - red) :
    keep m cap redDeg miss blue 0 := by
  unfold keep
  linarith

/-- The red vertices and the cover have the same excess. If an
    internal cover edge is marked, it consumes one unit in the gate.
    If unmarked, at least one of the internal edges is not marked. -/
theorem independent (m cap redDeg miss blue red excess delta marked
    inside hit coverDeg : ℤ)
    (cut : red - blue = redDeg + excess - (m + delta))
    (flags : miss = cap - red + marked)
    (cover : inside = coverDeg + excess - (m + delta))
    (small : coverDeg ≤ m)
    (account : marked + 1 ≤ inside + hit) :
    ¬ keep m cap redDeg miss blue hit := by
  rw [count m cap redDeg miss blue hit red excess delta marked cut flags]
  linarith

/-- In doubled units a positive gap suffices even for a fractional
    witness. The two weighted sums need only lower bound gate inputs. -/
theorem fractional (m cap redDeg miss blue hit : ℤ)
    (wr wb : ℝ) (cut : wr - wb = (redDeg : ℝ) - m)
    (cover : (cap : ℝ) - wr ≤ miss) (blueBound : wb ≤ blue)
    (cost : hit = 0 ∨ hit = 1)
    (strict : hit = 1 → (cap : ℝ) - wr < miss) :
    keep m cap redDeg miss blue hit := by
  unfold keep
  rcases cost with h | h
  · rw [h, add_zero]
    have hh : (m : ℝ) + cap ≤ (redDeg : ℝ) + miss + blue := by linarith
    exact_mod_cast hh
  · rw [h]
    have hh : (m : ℝ) + cap < (redDeg : ℝ) + miss + blue := by linarith [strict h]
    have hz : m + cap < redDeg + miss + blue := by exact_mod_cast hh
    exact hz

#print axioms count
#print axioms regular
#print axioms independent
#print axioms fractional
end OrbitCut
