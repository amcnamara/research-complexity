import Mathlib.Data.Real.Basic
import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.FunProp

/- Rational endpoint check for the alternative cap certificate.
   The recurrence, tail bound and root locations are proved in review.md. -/
noncomputable section
namespace JointKernel

def quad (d u : ℝ) :=
  1 - (1-d)*u/3 + (2/45)*(1-d)*(1-4*d)*u^2

def height (C : ℝ → ℝ) (a x : ℝ) := x * (a * C (a*x))^2

/-- The first four terms give strict opposite signs at the two scales. -/
theorem bracket (C : ℝ → ℝ) (d : ℝ) (hd : d ∈ Set.Icc (0:ℝ) (1/64))
    (alt : ∀ u ∈ Set.Icc (0:ℝ) 2,
      1-u/3 ≤ C u ∧ quad d u - u^3/315 ≤ C u ∧ C u ≤ quad d u)
    (endpt : 0 ≤ C 2 ∧ C 2 ≤ 1/2) :
    (C (4/5))^2 < 2*(C (2*(4/5)))^2 ∧ 2*(C (2*1))^2 < (C 1)^2 := by
  obtain ⟨d0,d1⟩ := hd
  have dp : d^2 ≤ d/64 := by nlinarith
  obtain ⟨a,_,b⟩ := alt (4/5) (by norm_num)
  obtain ⟨_,c,_⟩ := alt (2*(4/5)) (by norm_num)
  obtain ⟨_,e,_⟩ := alt 1 (by norm_num)
  unfold quad at b c e
  have upper : C (4/5) < 77/100 := by nlinarith
  have lower : 55/100 < C (2*(4/5)) := by nlinarith
  have large : 223/315 ≤ C 1 := by nlinarith
  constructor
  · nlinarith [sq_lt_sq₀ (a := C (4/5)) (b := 77/100) (by linarith) (by norm_num)
      |>.mpr upper, sq_lt_sq₀ (a := 55/100) (b := C (2*(4/5))) (by norm_num)
      (by linarith) |>.mpr lower]
  · rw [mul_one]
    nlinarith [endpt.1, endpt.2]

/-- Equal height at one and two, strictly above the tail on [3,s]. -/
theorem twoLevels (C : ℝ → ℝ) (d : ℝ) (hd : d ∈ Set.Icc (0:ℝ) (1/64))
    (alt : ∀ u ∈ Set.Icc (0:ℝ) 2,
      1-u/3 ≤ C u ∧ quad d u - u^3/315 ≤ C u ∧ C u ≤ quad d u)
    (endpt : 0 ≤ C 2 ∧ C 2 ≤ 1/2) (hc : Continuous C) :
    ∃ a ∈ Set.Icc (4/5:ℝ) 1, 1/3 < height C a 1 ∧ height C a 1 = height C a 2 := by
  let f (a : ℝ) := (C a)^2 - 2*(C (2*a))^2
  have cont : Continuous f := by unfold f; fun_prop
  obtain ⟨lo,hi⟩ := bracket C d hd alt endpt
  have mem : (0:ℝ) ∈ Set.Icc (f (4/5)) (f 1) :=
    ⟨sub_nonpos.mpr lo.le, sub_nonneg.mpr hi.le⟩
  obtain ⟨a,ha,h⟩ := intermediate_value_Icc (by norm_num : (4/5:ℝ) ≤ 1)
    cont.continuousOn mem
  refine ⟨a,ha,?_,?_⟩
  · have low := (alt a (by constructor <;> linarith [ha.1,ha.2])).1
    have prod : 44/75 ≤ a * C a := by
      nlinarith [ha.1, ha.2, mul_le_mul_of_nonneg_left low
        (show 0 ≤ a by linarith [ha.1])]
    simp only [height, mul_one, one_mul]
    nlinarith
  · simp only [height, mul_one, one_mul, mul_pow, mul_comm a (2:ℝ)]
    have H : (C a)^2 = 2 * (C (2*a))^2 := sub_eq_zero.mp h
    rw [H]
    ring

/-- Strict quasiconcavity up to three plus the uniform tail suffices. -/
theorem signs (R : ℝ → ℝ) (s : ℝ) (eq : R 1 = R 2) (high : 1/3 < R 1)
    (shape : ∀ x y z : ℝ, 0 ≤ x → x < y → y < z → z ≤ 3 →
      min (R x) (R z) < R y)
    (tail : ∀ x : ℝ, 3 ≤ x → x ≤ s → R x ≤ 1/3)
    (x : ℝ) (hx : x ∈ Set.Icc (0:ℝ) s) :
    0 ≤ (x-1)*(x-2)*(1-R x/R 1) := by
  have hp : 0 < R 1 := by linarith
  rcases lt_trichotomy x 1 with hl|hl|hl
  · have w := (min_lt_iff.mp (shape x 1 2 hx.1 hl (by norm_num) (by norm_num))).resolve_right
      (by linarith)
    exact mul_nonneg (mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith))
      (sub_nonneg.mpr ((div_le_one hp).mpr w.le))
  · simp [hl]
  rcases lt_trichotomy x 2 with hu|hu|hu
  · have w := shape 1 x 2 (by norm_num) hl hu (by norm_num)
    rw [← eq, min_self] at w
    exact mul_nonneg_of_nonpos_of_nonpos
      (mul_nonpos_of_nonneg_of_nonpos (by linarith) (by linarith))
      (sub_nonpos.mpr ((one_le_div hp).mpr w.le))
  · simp [hu]
  have w : R x ≤ R 1 := by
    rcases le_total 3 x with h|h
    · exact (tail x h hx.2).trans high.le
    · have q := (min_lt_iff.mp (shape 1 2 x (by norm_num) (by norm_num) hu h)).resolve_left
        (by linarith)
      linarith
  exact mul_nonneg (mul_nonneg (by linarith) (by linarith))
    (sub_nonneg.mpr ((div_le_one hp).mpr w))

#print axioms bracket
#print axioms twoLevels
#print axioms signs
end JointKernel
end
