import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

/-!
An independent proof of the coarse strict-drop bound. The tail recurrence
conditions on the first step of a walk with values +1, 0 and -1.
-/
namespace CommonBox.Walk
noncomputable section

def mix (a b x y z : ℝ) := a*x + (1-a-b)*y + b*z

def tail (a b : ℝ) : ℕ → ℤ → ℝ
  | 0, j => if j < 0 then 1 else 0
  | n+1, j => mix a b (tail a b n (j-1)) (tail a b n j) (tail a b n (j+1))

structure Valid (a b : ℝ) : Prop where
  pos : 0 ≤ a
  neg : 0 ≤ b
  rest : 0 ≤ 1-a-b

variable {a b : ℝ}

theorem mixMono (h : Valid a b) {x y z x' y' z' : ℝ}
    (hx : x ≤ x') (hy : y ≤ y') (hz : z ≤ z') :
    mix a b x y z ≤ mix a b x' y' z' :=
  add_le_add (add_le_add (mul_le_mul_of_nonneg_left hx h.pos)
    (mul_le_mul_of_nonneg_left hy h.rest)) (mul_le_mul_of_nonneg_left hz h.neg)

theorem rangeTail (h : Valid a b) (n : ℕ) (j : ℤ) :
    0 ≤ tail a b n j ∧ tail a b n j ≤ 1 := by
  induction n generalizing j with
  | zero => simp only [tail]; split <;> simp
  | succ n ih =>
    rw [tail]
    constructor
    · apply le_trans _ (mixMono h (ih (j-1)).1 (ih j).1 (ih (j+1)).1)
      simp [mix]
    · apply le_trans (mixMono h (ih (j-1)).2 (ih j).2 (ih (j+1)).2)
      unfold mix
      linarith

theorem decreasing (h : Valid a b) (n : ℕ) (i j : ℤ) (hij : i ≤ j) :
    tail a b n j ≤ tail a b n i := by
  induction n generalizing i j with
  | zero =>
    simp only [tail]
    split <;> split <;> first | simp | omega
  | succ n ih =>
    rw [tail, tail]
    exact mixMono h (ih _ _ (by omega)) (ih i j hij) (ih _ _ (by omega))

theorem reflect (a : ℝ) (n : ℕ) (j : ℤ) :
    tail a a n (-j-1) + tail a a n j = 1 := by
  induction n generalizing j with
  | zero =>
    simp only [tail]
    split <;> split <;> simp <;> omega
  | succ n ih =>
    rw [tail, tail]
    rw [show -j-1-1 = -(j+1)-1 by omega, show -j-1+1 = -(j-1)-1 by omega]
    unfold mix
    linear_combination a * ih (j+1) + (1-a-a) * ih j + a * ih (j-1)

/-- Conditioned on a disagreement, the fair walk gives a strict drop
with probability at least one quarter, even with ties. -/
theorem fair (h : Valid a a) (n : ℕ) :
    (1-(1-a-a)^n)/4 ≤ tail a a n 0 := by
  induction n with
  | zero => simp [tail]
  | succ n ih =>
    have half : 1/2 ≤ tail a a n (0-1) := by
      have s := reflect a n 0
      rw [neg_zero] at s
      have monot : tail a a n 0 ≤ tail a a n (0-1) := decreasing h n _ _ (by omega)
      rw [div_le_iff₀ (by norm_num : (0 : ℝ) < 2), mul_two, ← s]
      exact add_le_add le_rfl monot
    rw [tail, pow_succ]
    unfold mix
    have right : 0 ≤ a * tail a a n (0+1) := mul_nonneg h.neg (rangeTail h n _).1
    have step := add_le_add (add_le_add (mul_le_mul_of_nonneg_left half h.pos)
      (mul_le_mul_of_nonneg_left ih h.rest)) right
    exact le_trans (by linarith) step

theorem comparison (h : Valid a b) (e : ℝ) (nonneg : 0 ≤ e)
    (drift : b-a ≤ 2*e) (n : ℕ) (j : ℤ) :
    tail ((a+b)/2) ((a+b)/2) n j ≤ tail a b n j + n*e := by
  let u := (a+b)/2
  have hu : Valid u u := by
    unfold u
    constructor <;> linarith [h.pos, h.neg, h.rest]
  induction n generalizing j with
  | zero => simp [tail]
  | succ n ih =>
    rw [tail, tail]
    refine le_trans (mixMono hu (ih (j-1)) (ih j) (ih (j+1))) ?_
    have d0 := decreasing h n (j-1) (j+1) (by omega)
    have d1 : tail a b n (j-1) - tail a b n (j+1) ≤ 1 := by
      linarith [(rangeTail h n (j-1)).2, (rangeTail h n (j+1)).1]
    have gap := mul_le_mul_of_nonneg_right drift (sub_nonneg.mpr d0)
    have err := mul_le_mul_of_nonneg_left d1 nonneg
    rw [Nat.cast_succ]
    unfold mix u
    linarith only [gap, err]

/-- a,b are probabilities of plus and minus, e bounds the adverse drift
divided by two, and miss bounds the probability of no disagreement. -/
theorem strictDrop (h : Valid a b) (e : ℝ) (nonneg : 0 ≤ e)
    (drift : b-a ≤ 2*e) (n : ℕ)
    (loss : n*e ≤ 1/128) (miss : (1-a-b)^n ≤ 1/4) :
    1/6 < tail a b n 0 := by
  have hu : Valid ((a+b)/2) ((a+b)/2) := by
    constructor <;> linarith [h.pos, h.neg, h.rest]
  have f := fair hu n
  rw [show 1-(a+b)/2-(a+b)/2 = 1-a-b by ring] at f
  linarith [comparison h e nonneg drift n 0]

/-- A direct bound for the all-zero sequence, avoiding exponentials. -/
theorem noStep (q : ℝ) (h1 : q ≤ 1) (n : ℕ) :
    (1-q)^n * (1+n*q) ≤ 1 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, Nat.cast_succ, mul_assoc]
    have step : (1-q)*(1+((n : ℝ)+1)*q) ≤ 1+(n : ℝ)*q := by
      have hn : 0 ≤ (n : ℝ) + 1 := by positivity
      nlinarith [mul_nonneg hn (sq_nonneg q)]
    exact le_trans (mul_le_mul_of_nonneg_left step (pow_nonneg (sub_nonneg.mpr h1) n)) ih

/-- Take n equal to the integer part of W/(128u). a and b are the
probabilities of a positive and a negative one-step comparison. -/
theorem coarse (h : Valid a b) (W D u : ℝ) (n : ℕ)
    (wp : 0 < W) (dp : 0 ≤ D) (du : D ≤ u)
    (floorLo : (n : ℝ)*(128*u) ≤ W)
    (floorHi : W < ((n : ℝ)+1)*(128*u))
    (far : 4*128*u < W * (a+b)) (drift : W*(b-a) ≤ 2*D) :
    1/6 < tail a b n 0 := by
  have q1 : a+b ≤ 1 := by linarith [h.rest]
  have uw : 4*128*u < W := by
    nlinarith [mul_le_mul_of_nonneg_left q1 wp.le]
  have n0 : 0 ≤ (n : ℝ) := by positivity
  have hit : 3 ≤ (n : ℝ)*(a+b) := by
    apply le_of_mul_le_mul_left _ wp
    nlinarith [mul_le_mul_of_nonneg_left far.le n0]
  have none := noStep (a+b) q1 n
  rw [show 1-(a+b) = 1-a-b by ring] at none
  have prob : (1-a-b)^n ≤ 1/4 := by
    nlinarith [mul_le_mul_of_nonneg_left hit (pow_nonneg h.rest n)]
  apply strictDrop h (D/W) (div_nonneg dp wp.le) _ n _ prob
  · rw [← mul_div_assoc, le_div_iff₀ wp]
    linarith
  · rw [← mul_div_assoc, div_le_iff₀ wp]
    nlinarith [mul_le_mul_of_nonneg_left du n0]

#print axioms coarse
#print axioms reflect
#print axioms fair
#print axioms comparison
#print axioms strictDrop

end
end CommonBox.Walk
