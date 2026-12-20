import Mathlib.Topology.Instances.Matrix
import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Tactic.Linarith

namespace StationaryNoise
open Filter Topology

/-- The tail pairing matrices cannot be singular at every split and
    converge to the identity. -/
theorem tailLimit {n : ℕ} (A : ℕ → Matrix (Fin n) (Fin n) ℝ)
    (hs : ∀ k, (A k).det = 0) (ht : Tendsto A atTop (𝓝 1)) : False := by
  have hc : Continuous (fun M : Matrix (Fin n) (Fin n) ℝ => M.det) :=
    continuous_id.matrix_det
  have h : Tendsto (fun k => (A k).det) atTop (𝓝 (1:ℝ)) := by
    simpa only [Function.comp_def, Matrix.det_one] using
      (hc.tendsto (1 : Matrix (Fin n) (Fin n) ℝ)).comp ht
  have z : Tendsto (fun k => (A k).det) atTop (𝓝 (0:ℝ)) := by
    simp only [hs]
    exact tendsto_const_nhds
  exact one_ne_zero (tendsto_nhds_unique h z)

/-- Order bounds tested on one arbitrary dual nonnegative functional.
    w is the minimum channel probability for a whole block, b the
    block's actual probability, t its skipped update and z its normalized update. -/
theorem normalize (w b t z u : ℝ) (hw : 0 ≤ w) (hu : 0 ≤ u)
    (hz : 0 ≤ z) (hb : w ≤ b) (hb' : b ≤ 1)
    (hm : u/2 ≤ t) (hm' : t ≤ 3*u/2)
    (hl : w*t ≤ b*z) (hh : b*z ≤ t) :
    w/2*u ≤ z ∧ w/2*z ≤ u := by
  constructor
  · nlinarith only [hl, mul_le_mul_of_nonneg_left hm hw,
                     mul_le_mul_of_nonneg_right hb' hz]
  · nlinarith only [hh, hm', hu, mul_le_mul_of_nonneg_right hb hz]

/-- An eigenvector coordinate with large projection is close to the
    corresponding direction on the unit circle. -/
theorem closeCoord (x y a b e : ℝ)
    (hu : x^2+y^2 ≤ 1) (hd : a^2+b^2 = 1) (hp : 1-e ≤ a*x+b*y) :
    (x-a)^2+(y-b)^2 ≤ 2*e := by
  nlinarith only [hu,hd,hp]

/-- Two distances ≤ 1/(2m) cannot serve a chord of length ≥ 4/m. -/
theorem separate (x y a b c d t : ℝ) (ht : 0 < t)
    (h₁ : (x-a)^2+(y-b)^2 ≤ t^2/4) (h₂ : (x-c)^2+(y-d)^2 ≤ t^2/4)
    (h₃ : (4*t)^2 ≤ (a-c)^2+(b-d)^2) : False := by
  nlinarith only [h₁, h₂, h₃, sq_pos_of_pos ht, sq_nonneg (2*x-a-c),
    sq_nonneg (2*y-b-d)]

#print axioms tailLimit
#print axioms normalize
#print axioms closeCoord
#print axioms separate
end StationaryNoise
