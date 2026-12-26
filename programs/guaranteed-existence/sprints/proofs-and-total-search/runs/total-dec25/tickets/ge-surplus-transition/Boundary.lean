import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

/-! Moving endpoint and scalar inequalities for the surplus transition. -/
noncomputable section
namespace Transition
open MeasureTheory Real

def J (g : ℝ → ℝ) (b : ℝ) := ∫ s in (0:ℝ)..b, g s

lemma J' (g : ℝ → ℝ) (hg : Continuous g) (b : ℝ) : HasDerivAt (J g) (g b) b :=
  intervalIntegral.integral_hasDerivAt_right (hg.intervalIntegrable 0 b)
    (hg.stronglyMeasurableAtFilter _ _) hg.continuousAt

def Q (g : ℝ → ℝ) (a c z : ℝ) := ∫ s in (0:ℝ)..(a+c*z), (z-s)*g s

lemma first (g : ℝ → ℝ) (hg : Continuous g) (a c z : ℝ) :
    HasDerivAt (Q g a c)
      (J g (a+c*z) + (z-(a+c*z))*g (a+c*z)*c) z := by
  have h : Continuous (fun s => s*g s) := continuous_id.mul hg
  have expand : Q g a c =
      fun x => x*J g (a+c*x) - J (fun s => s*g s) (a+c*x) := by
    funext x
    unfold Q J
    simp_rw [sub_mul]
    rw [intervalIntegral.integral_sub
          ((continuous_const.mul hg).intervalIntegrable 0 (a+c*x))
          (h.intervalIntegrable 0 (a+c*x)), intervalIntegral.integral_const_mul]
  have hd : HasDerivAt (fun x => a+c*x) c z := by
    simpa using (((hasDerivAt_id' z).const_mul c).const_add a)
  rw [expand]
  convert (((hasDerivAt_id' z).mul ((J' g hg _).comp z hd)).sub
    ((J' _ h _).comp z hd)) using 1
  simp only [Function.comp_apply]
  ring

/-- Equation (4) before polarization. All unpinned factors, including
the power from the density, can enter g. Only its boundary jet is needed. -/
theorem boundary (g : ℝ → ℝ) (hg : Continuous g) (a c z w : ℝ)
    (hw : HasDerivAt g w (a+c*z)) :
    deriv (deriv (Q g a c)) z =
      2*c*g (a+c*z) + c^2*((z-(a+c*z))*w - g (a+c*z)) := by
  have h : deriv (Q g a c) =
      fun x => J g (a+c*x) + (x-(a+c*x))*g (a+c*x)*c :=
    funext fun x => (first g hg a c x).deriv
  have hd : HasDerivAt (fun x => a+c*x) c z := by
    simpa using (((hasDerivAt_id' z).const_mul c).const_add a)
  have h' := ((J' g hg _).comp z hd).add
    ((((hasDerivAt_id' z).sub hd).mul (hw.comp z hd)).mul_const c)
  simp only [Function.comp_def] at h'
  rw [h, h'.deriv]
  ring

#print axioms boundary

/-- The row estimate at r=n/(n+d) including the exact quadratic penalty
for moving the endpoint, as in (5) and (14). -/
theorem row (n d x r : ℝ) (hn : 0 < n) (hd : 0 ≤ d) :
    n*(1-x^2) + (n*(1-r)^2 + d*r^2)*(1+x)^2 =
      n+d - (n*x-d)^2/(n+d) + (n+d)*(r-n/(n+d))^2*(1+x)^2 := by
  have h : 0 < n+d := by positivity
  field_simp
  ring

theorem half (n d x : ℝ) (hn : 0 ≤ n) (hd : n ≤ d) (lo : -1 ≤ x) (hi : x ≤ 1) :
    n*(1-x^2) + (n+d)/4*(1+x)^2 ≤ n+d := by
  have h : 0 ≤ (d-n)*(3+x)/4 + n*(1-x)/2 := by
    have : 0 ≤ d-n := by linarith
    have : 0 ≤ 3+x := by linarith
    have : 0 ≤ 1-x := by linarith
    positivity
  nlinarith only [mul_nonneg (sub_nonneg.mpr hi) h]

#print axioms row
#print axioms half

/-- Quadratic control in (10) after division by n. -/
theorem circle (a y : ℝ) (ha : 0 ≤ a) (h : a ≤ 1/300) (hy : 0 ≤ y) :
    a*y + (-(y^2)+(4*a/3)^2*(1+y)^2)/2 ≤ 3*a^2/2-2*a*y^2 := by
  have h₁ : a+(4*a/3)^2 ≤ (101/100)*a := by nlinarith
  have h₂ : 98/100 ≤ 1-(4*a/3)^2-4*a := by nlinarith
  have h₃ : 101/100*a*y ≤ 3/5*a^2+49/100*y^2 := by
    nlinarith only [sq_nonneg (101*a-98*y), sq_nonneg a]
  nlinarith only [mul_le_mul_of_nonneg_right h₁ hy,
    mul_le_mul_of_nonneg_right h₂ (sq_nonneg y), h₃, sq_nonneg a]

/-- Payment for the defect by the variance and paired-column penalties. -/
theorem defect (A T b d y χ : ℝ)
    (hd : 0 ≤ d) (hb : 95/100*d ≤ b) (hA : A = 1-y^2)
    (hT : 0 < T) (hT' : T ≤ A+1/1000) (hy : 0 ≤ y) (hy' : y ≤ 1)
    (hc : 0 ≤ χ) (hc' : χ ≤ 1) :
    d*(4*y^2+2*χ)/10 ≤ 2*d*y^2+b*A*χ/(4*T) := by
  have hbp : 0 ≤ b := by linarith
  have hAp : 0 ≤ A := by nlinarith
  by_cases h : y ≤ 1/2
  · have hA' : 3/4 ≤ A := by nlinarith
    have h₁ : d/5 ≤ b*A/(4*T) := by
      rw [le_div_iff₀ (by positivity)]
      nlinarith only [mul_le_mul_of_nonneg_right hb hAp,
        mul_le_mul_of_nonneg_left hT' hd, mul_le_mul_of_nonneg_left hA' hd, hd]
    have h₂ := mul_le_mul_of_nonneg_right h₁ hc
    simp only [div_mul_eq_mul_div] at h₂
    nlinarith only [h₂, mul_nonneg hd (sq_nonneg y)]
  · have h₁ : 4*y^2+2*χ ≤ 20*y^2 := by nlinarith
    have h₂ : 0 ≤ b*A*χ/(4*T) := by positivity
    nlinarith only [h₂, mul_le_mul_of_nonneg_left h₁ hd]

/-- The scalar factor in the small-Y branch of (11), squared and
taken to the reciprocal block count. -/
theorem decay (Y d p : ℝ) (hp : 0 < p) (h : 80*p ≤ d) (hy : 0 ≤ Y) :
    16*Y * exp (-(d*Y)/(5*p)) ≤ exp (-1) := by
  have h₁ : 16*Y ≤ d*Y/(5*p) := by
    rw [le_div_iff₀ (by positivity)]
    nlinarith only [mul_le_mul_of_nonneg_right h hy]
  have h₂ := Real.add_one_le_exp (d*Y/(5*p)-1)
  have h₃ : 16*Y ≤ exp (d*Y/(5*p)-1) := by linarith
  refine (mul_le_mul_of_nonneg_right h₃ (Real.exp_pos _).le).trans ?_
  rw [← Real.exp_add]
  exact le_of_eq (congrArg Real.exp (by ring))

#print axioms circle
#print axioms defect
#print axioms decay

end Transition
