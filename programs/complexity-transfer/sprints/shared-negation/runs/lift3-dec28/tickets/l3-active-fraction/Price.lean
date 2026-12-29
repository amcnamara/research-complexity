import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ActiveBank

/-- The veto available at the following point pays for the net hit. -/
theorem payLink (a b u v t : ℝ) (upper : a ≤ u) (lower : v ≤ t)
    (pair : v ≤ u) : (a-b)-2*(u-v) ≤ t-b := by
  linarith

/-- If an upper is already on, it must become a veto at the next
    point of a path on which a slot hits at most once. -/
theorem fresh (a b u v : ℕ) (au : a ≤ u) (bv : b ≤ v)
    (unique : b < a → ¬v < u) : a ≤ v := by
  omega

/-- On a chain this is the dual potential after subtracting the price.
    The next intercept is P*y - (P+s)*x. No sign of the intercept is needed. -/
theorem chargeStep (P s x y b t d : ℝ) (hp : 0 ≤ P) (pay : d ≤ t-b) :
    P*d-s*b-(P*y-(P+s)*x) ≤ P*(t-y)-(P+s)*(b-x) := by
  nlinarith [mul_le_mul_of_nonneg_left pay hp]

noncomputable def excess (P : ℝ) (s β b d : ℕ → ℝ) : ℕ → ℝ
  | 0 => 0
  | n+1 => (1+s n/P)*excess P s β b d n + P*d n - s n*b n - β n

theorem totalExcess (P : ℝ) (hp : 0 < P) (s β b d z : ℕ → ℝ)
    (slope : ∀ i, 0 ≤ s i) (init : z 0 ≤ b 0)
    (pay : ∀ i, d i ≤ b (i+1) - b i)
    (price : ∀ i, β i = P * z (i+1) - (P+s i)*z i) (n : ℕ) :
    excess P s β b d n ≤ P*(b n - z n) := by
  induction n with
  | zero =>
    rw [excess]
    exact mul_nonneg hp.le (sub_nonneg.mpr init)
  | succ n ih =>
    have he : (1+s n/P)*P = P+s n := by
      rw [add_mul, one_mul, div_mul_cancel₀ _ hp.ne']
    have hm := mul_le_mul_of_nonneg_left ih (add_nonneg zero_le_one
      (div_nonneg (slope n) hp.le))
    rw [← mul_assoc, he] at hm
    rw [excess, price n]
    linarith [chargeStep P (s n) (z n) (z (n+1)) (b n) (b (n+1)) (d n) hp.le (pay n)]

theorem crossBand (H x y u v : ℕ) (less : x < y) (within : u ≤ H)
    (pos : 0 < u) : x*H+(u-1) < y*H+(v-1) := by
  have step := Nat.mul_le_mul_right H less
  change (x+1)*H ≤ y*H at step
  rw [Nat.add_mul, one_mul] at step
  omega

theorem sameBand (x y : ℕ) (pos : 0 < x) (lt : x < y) :
    x-1 < y-1 := by omega

#print axioms payLink
#print axioms fresh
#print axioms chargeStep
#print axioms totalExcess
#print axioms crossBand
#print axioms sameBand
end ActiveBank
