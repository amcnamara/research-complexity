import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Uniform decision-tree deficit bound used for composing subcube partitions.
x = initial expected remaining work minus paid and residual work.
The two next deficits have average at most x. Changes have magnitude ≤ L. -/
namespace ControlPartition
noncomputable section

def pot (x : ℝ) := (max x 0)^2

lemma pos (x : ℝ) : 0 ≤ pot x := sq_nonneg _

lemma one (x u L : ℝ) (step : (u - x)^2 ≤ L^2) :
    pot u ≤ pot x + 2 * max x 0 * (u - x) + L^2 := by
  unfold pot
  rcases le_total 0 x with h | h
  · rw [max_eq_left h]
    rcases le_total 0 u with t | t
    · rw [max_eq_left t]; linarith
    · rw [max_eq_right t]; nlinarith [sq_nonneg u]
  · rw [max_eq_right h]
    rcases le_total 0 u with t | t
    · rw [max_eq_left t]
      nlinarith [sq_nonneg x, mul_nonpos_of_nonneg_of_nonpos t h]
    · rw [max_eq_right t]; nlinarith [sq_nonneg L]

lemma toss (x u v L : ℝ) (drift : u+v ≤ 2*x)
    (a : (u-x)^2 ≤ L^2) (b : (v-x)^2 ≤ L^2) :
    (pot u + pot v) / 2 ≤ pot x + L^2 := by
  have h := mul_le_mul_of_nonneg_left drift (show 0 ≤ max x 0 from le_max_right _ _)
  linarith [one x u L a, one x v L b]

/-- Padded binary trees for a stopped process. A leaf event is possible
only if its deficit reaches threshold θ. -/
inductive Trial (θ L : ℝ) : Nat → ℝ → ℝ → Prop
  | no (x) : Trial θ L 0 x 0
  | yes (x) (atLeast : θ ≤ x) : Trial θ L 0 x 1
  | node {n : Nat} {x u v p q : ℝ} (drift : u+v ≤ 2*x)
      (a : (u-x)^2 ≤ L^2) (b : (v-x)^2 ≤ L^2)
      (left : Trial θ L n u p) (right : Trial θ L n v q) :
      Trial θ L (n+1) x ((p+q)/2)

theorem tail {θ L x p : ℝ} {n : Nat} (hθ : 0 ≤ θ)
    (tree : Trial θ L n x p) : θ^2 * p ≤ pot x + (n : ℝ)*L^2 := by
  induction tree with
  | no x => simpa using pos x
  | yes x h =>
    have hx := hθ.trans h
    simp only [pot, max_eq_left hx, Nat.cast_zero, zero_mul, add_zero, mul_one]
    nlinarith
  | @node m w u v a b drift ha hb _ _ left right =>
    push_cast
    linarith [toss w u v L drift ha hb]

theorem stopped {θ L p : ℝ} {n : Nat} (hθ : 0 ≤ θ) (tree : Trial θ L n 0 p) :
    θ^2*p ≤ (n : ℝ)*L^2 := by
  simpa [pot] using tail hθ tree

/-- A group with mean residual work ≥ θ needs at least θ/L unfinished copies. -/
theorem remaining (baseline paid residual θ copies cap : ℝ)
    (early : paid ≤ baseline - 2*θ)
    (normal : baseline - (paid + residual) < θ)
    (perCopy : residual ≤ copies*cap) :
    θ < copies*cap := by linarith

/-- On all good histories every child except possibly the wildcard is charged.
A skip saves only one child, whereas the discarded histories can cost d children. -/
theorem compose (d rate eps miss bad mean : ℝ)
    (dpos : 1 ≤ d) (unit : rate ≤ 1) (err : 0 ≤ eps)
    (m : 0 ≤ miss) (b : 0 ≤ bad)
    (cost : (rate-eps)*(d - miss - d*bad) ≤ d*mean) :
    d*(rate-eps-bad) - miss ≤ d*mean := by
  have le : rate-eps ≤ 1 := by linarith
  have t := mul_le_mul_of_nonneg_right le
    (show 0 ≤ miss + d*bad from add_nonneg m (mul_nonneg (by linarith) b))
  linarith

#print axioms toss
#print axioms stopped
#print axioms remaining
#print axioms compose
end
end ControlPartition
