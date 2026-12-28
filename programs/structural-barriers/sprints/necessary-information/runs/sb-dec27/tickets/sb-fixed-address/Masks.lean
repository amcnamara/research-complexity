import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Algebra for construction.md. The laws, clipping estimate, chain
rule and concentration bounds are supplied by the written argument. -/

namespace PublicMasks
open Finset
noncomputable section

variable {Ω : Type*} [Fintype Ω]

def avg (μ f : Ω → ℝ) : ℝ := ∑ i, μ i * f i

/-- (7) after the increment estimate on the central event.
    h denotes the reciprocal square root of the number of blocks. -/
theorem covariance_floor (h u change B : ℝ) (hp : 0 < h) (hu : u < 0.77)
    (step : h/4 ≤ change) (cov : B = (1-u)*(3/16)*change) :
    h/100 < B := by
  have h1 : 0.23 ≤ 1-u := by linarith
  have h2 := mul_le_mul h1 step (by positivity) (by linarith)
  linarith

/-- A literal finite weighted calculation of all the list means in (9)
and their joint mass, with z denoting d' and a the chosen coefficient. -/
theorem calibrated (μ G φ : Ω → ℝ) (s z t y a b : ℝ)
    (norm : ∑ i, μ i = 1) (gate : avg μ G = y)
    (cov : avg μ (fun i => G i * (φ i - avg μ φ)) = b)
    (first : s*t = z) (vert : s^2*y = z) (shift : a*b = z-y*t) :
    let T := fun i => t + a*(φ i - avg μ φ)
    s*avg μ T = z ∧ s^2*avg μ G = z ∧ avg μ (fun i => G i*T i) = z ∧
    avg μ (fun i => s^2 * G i*T i) = s^2*z := by
  let T := fun i => t + a*(φ i - avg μ φ)
  have et : avg μ T = t := by
    have eq : avg μ T = t*(∑ i, μ i) + a*(avg μ φ - (∑ i, μ i) * avg μ φ) := by
      change (∑ i, μ i * T i) = _
      conv_rhs => lhs; rw [mul_sum]
      conv_rhs => rhs; rhs; lhs; unfold avg
      conv_rhs => rhs; rhs; rhs; rw [sum_mul]
      rw [← sum_sub_distrib, mul_sum, ← sum_add_distrib]
      exact sum_congr rfl fun i _ => by dsimp [T]; ring
    rw [eq,norm]
    ring
  have joint : avg μ (fun i => G i*T i) = z := by
    have ident : avg μ (fun i => G i*T i) =
        avg μ G * t + a * avg μ (fun i => G i * (φ i - avg μ φ)) := by
      change (∑ i, μ i * (G i * T i)) =
        (∑ i, μ i*G i)*t + a * ∑ i, μ i * (G i * (φ i - avg μ φ))
      rw [sum_mul,mul_sum,← sum_add_distrib]
      exact sum_congr rfl fun i _ => by dsimp [T]; ring
    rw [ident,gate,cov,shift]
    ring
  change s*avg μ T = z ∧ _ ∧ _ ∧ _
  refine ⟨by rw [et,first], by rw [gate,vert], joint, ?_⟩
  conv_rhs => rhs; rw [← joint]
  change (∑ i, μ i * (s^2 * G i * T i)) = s^2 * ∑ i, μ i * (G i * T i)
  rw [mul_sum]
  exact sum_congr rfl fun i _ => by ring

/-- (10) with d=r³, avoiding real powers and logs. -/
theorem gain (r τ σ : ℝ) (hr : 0 < r) (cap : r ≤ 1) (price : 1/2 ≤ r^3)
    (pos : 0 < τ) (small : τ ≤ 1) (unit : τ = 1000*σ) :
    r^5*(1+τ) ≤ (r+τ)^2*(r^3-4*σ) := by
  have s1 : 0 ≤ σ := by linarith
  have inc : r^2*(1+2*τ) ≤ (r+τ)^2 := by
    linarith only [sq_nonneg τ,
      mul_nonneg (mul_nonneg hr.le pos.le) (sub_nonneg.mpr cap)]
  have lo : r^3*(1-8*σ) ≤ r^3-4*σ := by
    linarith only [mul_le_mul_of_nonneg_right price s1]
  have pos2 : 0 ≤ r^3*(1-8*σ) := mul_nonneg (by positivity) (by linarith)
  have both := mul_le_mul inc lo pos2 (sq_nonneg _)
  have fin : 1+τ ≤ (1+2*τ)*(1-8*σ) := by
    linarith only [unit, pos, mul_le_mul_of_nonneg_right small s1]
  linarith only [both, mul_le_mul_of_nonneg_left fin (show 0 ≤ r^5 by positivity)]

/-- Posterior at one coordinate of (11), with conditional expected
    weights a,b at zero and one respectively and fresh probability 1/4.
    h is the reciprocal square root. -/
theorem weak_coordinate (a b h : ℝ) (lo : 0.4 ≤ a) (mono : a ≤ b)
    (small : b-a ≤ h/2) :
    1/4 ≤ b/(3*a+b) ∧ b/(3*a+b) ≤ 1/4+h := by
  have den : 0 < 3*a+b := by linarith
  have hp : 0 ≤ h := by linarith
  constructor
  · rw [le_div_iff₀ den]
    linarith
  · rw [div_le_iff₀ den]
    linarith only [small, hp, mul_le_mul_of_nonneg_right
      (by linarith : 1.6 ≤ 3*a+b) hp]

/-- Core of (15). An occurrence attaining the maximum pays for the
actual charge. Every virtual hit under a common uniform implies an
actual hit, regardless of dependence between the virtual histories. -/
theorem maximum_coupling {ι : Type*} (s : Finset ι) (p : ι → ℝ)
    (k : ℝ → ℝ) (nonneg : ∀ i ∈ s, 0 ≤ k (p i))
    (j : ι) (mem : j ∈ s) (top : ∀ i ∈ s, p i ≤ p j) :
    k (p j) ≤ ∑ i ∈ s, k (p i) ∧
    ∀ x i, i ∈ s → x < p i → x < p j := by
  refine ⟨single_le_sum nonneg mem, ?_⟩
  exact fun _ i hi lt => lt.trans_le (top i hi)

/-- The retained mass identity in (16) for finite dictionaries. -/
theorem rejection (P Q : Ω → ℝ) (M : ℝ) (hp : ∀ i, 0 < P i) (hm : 0 < M) :
    let kept := univ.filter (fun i => Q i ≤ M*P i)
    (∑ i ∈ kept, P i * (Q i / (M*P i))) * M = ∑ i ∈ kept, Q i := by
  dsimp
  rw [sum_mul]
  refine sum_congr rfl fun i _ => ?_
  field_simp [hm.ne', (hp i).ne']
  ring

/-- (19), before absorbing the sublinear overhead. -/
theorem packed (α K : ℝ) (ha : 0 < α) (small : α ≤ 1/10000) (hk : 0 < K) :
    (18*α^2+3*α)/K < 4*α/K := by
  apply (div_lt_div_iff_of_pos_right hk).mpr
  linarith only [ha, mul_le_mul_of_nonneg_left small ha.le]

/-- The ratio at the endpoint ε = 4β/m^5 grows at least linearly in m.
    t/8 uses the elementary bound d₀ ≥ 1/2. -/
theorem ratio (m : ℝ) (hm : 0 < m) :
    ((1/(10^15*m^4))/8) / (4/(10^4*m^5)) = m/(32*10^11) := by
  field_simp
  ring

#print axioms covariance_floor
#print axioms calibrated
#print axioms gain
#print axioms weak_coordinate
#print axioms maximum_coupling
#print axioms rejection
#print axioms packed
#print axioms ratio

end
end PublicMasks
