import Mathlib.MeasureTheory.Measure.Haar.NormedSpace
import Mathlib.Tactic.Linarith

namespace CyclePacket

/-- A packet centered at natural frequency C with three errors x, y, z.
The modulated product uses the difference of three shifted frequencies. -/
theorem separation (N B C x y z : ℝ)
    (hB : 0 < B) (hb : B ≤ N/4) (hc : B ≤ C) (hd : C ≤ N/2)
    (hx : |x| ≤ B/6) (hy : |y| ≤ B/6) (hz : |z| ≤ B/6) :
    B/2 ≤ (C+x)+(C+y)-(C+z) ∧ (C+x)+(C+y)-(C+z) ≤ N-B/2 := by
  rw [abs_le] at hx hy hz
  constructor <;> linarith

/-- Weighted difference of two frequency tents is the constant multiplier 1
over the inner interval (x and b use the same units). -/
theorem pass (b x : ℝ) (hb : 0 < b) (hx : |x| ≤ b) :
    2*max (1-|x|/(2*b)) 0 - max (1-|x|/b) 0 = 1 := by
  have u : 0 ≤ 1-|x|/b := sub_nonneg.mpr ((div_le_one hb).mpr hx)
  have v : 0 ≤ 1-|x|/(2*b) :=
    sub_nonneg.mpr ((div_le_one (by linarith : 0 < 2*b)).mpr (by linarith))
  rw [max_eq_left u, max_eq_left v]
  field_simp
  ring

/-- Any law flat inside each packet contracts to uniform on packet indices
modulo the packet width. No comparison of masses between packets is needed. -/
theorem contract {ι κ : Type} (s : Finset ι) (t : Finset κ)
    (p q : ι → ℝ) (a b : κ → ℝ) (hp : ∑ i ∈ s, p i = 1) (hq : ∑ i ∈ s, q i = 1) :
    ∑ j ∈ t, |a j-b j| ≤ ∑ j ∈ t, ∑ i ∈ s, |p i*a j-q i*b j| := by
  apply Finset.sum_le_sum
  intro j _
  have h := Finset.abs_sum_le_sum_abs (fun i => p i*a j-q i*b j) s
  rw [Finset.sum_sub_distrib, ← Finset.sum_mul, ← Finset.sum_mul, hp, hq, one_mul, one_mul] at h
  exact h

#print axioms separation
#print axioms pass
#print axioms contract

end CyclePacket
