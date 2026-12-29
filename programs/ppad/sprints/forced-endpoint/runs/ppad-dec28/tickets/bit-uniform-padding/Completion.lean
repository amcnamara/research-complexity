import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

noncomputable section
namespace PaddingCompletion

def b (x : ℝ) := (1 - (1-x)^3)/2
def slope (x : ℝ) := (3 - 3*x + x^2)/2
def ratio (u v x : ℝ) := u * v * (slope (v*x) * slope (u*b (v*x)))

theorem factor (u v x : ℝ) : b (u*b (v*x)) = x * ratio u v x := by
  have step (y : ℝ) : b y = y * slope y := by unfold b slope; ring
  rw [step (u*b (v*x))]
  unfold ratio
  nth_rw 1 [step (v*x)]
  ring

lemma moves {x y : ℝ} (hx : 0 ≤ x) (h : x ≤ y) (hy : y ≤ 1) :
    0 ≤ b x ∧ b x ≤ b y ∧ b y ≤ 1/2 ∧
    (y-x)/2 ≤ slope x - slope y ∧ 1/2 ≤ slope y := by
  have h₁ : (1-y)^3 ≤ (1-x)^3 := pow_le_pow_left₀ (by linarith) (by linarith) _
  have h₂ : (1-x)^3 ≤ 1^3 := pow_le_pow_left₀ (by linarith) (by linarith) _
  have h₃ := pow_nonneg (sub_nonneg.mpr hy) 3
  have h₄ := mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ 2-x-y by linarith)
  have h₅ := mul_nonneg (sub_nonneg.mpr hy) (show 0 ≤ 2-y by linarith)
  unfold b slope
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> linarith

theorem decrease {u v x y : ℝ} (hu : 3/4 ≤ u) (hu1 : u ≤ 1)
    (hv : 3/4 ≤ v) (hv1 : v ≤ 1) (hx : 0 ≤ x) (h : x ≤ y) (hy : y ≤ 1) :
    (y-x)/10 ≤ ratio u v x - ratio u v y := by
  have u0 : 0 ≤ u := by linarith
  have v0 : 0 ≤ v := by linarith
  have hxy := sub_nonneg.mpr h
  have hvx := mul_nonneg v0 hx
  have hvy : v*y ≤ 1 := by linarith [mul_le_mul_of_nonneg_left hy v0]
  obtain ⟨h₁, h₂, h₃, h₄, h₅⟩ := moves hvx (mul_le_mul_of_nonneg_left h v0) hvy
  have hub : u*b (v*y) ≤ 1 := by linarith [mul_le_mul_of_nonneg_left h₃ u0]
  obtain ⟨_, _, _, h₆, h₇⟩ :=
    moves (mul_nonneg u0 h₁) (mul_le_mul_of_nonneg_left h₂ u0) hub
  have left : 3/8*(y-x) ≤ slope (v*x) - slope (v*y) := by
    linarith [mul_le_mul_of_nonneg_right hv hxy]
  have right : 0 ≤ slope (u*b (v*x)) - slope (u*b (v*y)) := by
    linarith [mul_le_mul_of_nonneg_left h₂ u0]
  have q : 3/16*(y-x) ≤ slope (v*x) * slope (u*b (v*x)) -
      slope (v*y) * slope (u*b (v*y)) := by
    linarith only [mul_nonneg (show 0 ≤ slope (v*x) by linarith) right,
      mul_le_mul left h₇ (by norm_num) (by linarith)]
  have uv : 9/16 ≤ u*v := by linarith [mul_le_mul hu hv (by norm_num) u0]
  unfold ratio
  rw [← mul_sub]
  exact le_trans (show (y-x)/10 ≤ 9/16*(3/16*(y-x)) by linarith)
    (mul_le_mul uv q (by linarith) (mul_nonneg u0 v0))

theorem ends {u v : ℝ} (hu : 3/4 ≤ u) (hu1 : u ≤ 1) (hv : 3/4 ≤ v) (hv1 : v ≤ 1) :
    81/64 ≤ ratio u v 0 ∧ ratio u v 1 ≤ 1/2 := by
  have u0 : 0 ≤ u := by linarith
  constructor
  · unfold ratio slope b
    linarith [mul_le_mul hu hv (by norm_num) u0]
  · rw [← one_mul (ratio u v 1), ← factor, mul_one]
    have hb := (moves (by linarith : 0 ≤ v) le_rfl hv1).2.2.1
    have hub : u*b v ≤ 1 := by linarith [mul_le_mul_of_nonneg_left hb u0]
    unfold b at hub ⊢
    linarith [pow_nonneg (sub_nonneg.mpr hub) 3]

end PaddingCompletion
end
#print axioms PaddingCompletion.factor
#print axioms PaddingCompletion.decrease
#print axioms PaddingCompletion.ends
