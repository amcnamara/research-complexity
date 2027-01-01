import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Signed rectangles and the relative gap under square-node interpolation. -/
namespace SwitchSigned
open Finset

theorem rectangle (f g : ℝ) (hf : |f| ≤ 1) (hg : |g| ≤ 1) :
    1-f*g = (1-f)*(1+g)/2 + (1+f)*(1-g)/2 ∧
    0 ≤ (1-f)*(1+g) ∧ 0 ≤ (1+f)*(1-g) := by
  obtain ⟨l,u⟩ := abs_le.mp hf
  obtain ⟨l',u'⟩ := abs_le.mp hg
  exact ⟨by ring, mul_nonneg (by linarith) (by linarith),
    mul_nonneg (by linarith) (by linarith)⟩

theorem residual {n : ℕ} (a d : Fin n → ℝ) (e r : ℝ)
    (h : ∑ j, d j = 1+r) :
    ∑ j, (a j-e*d j) + e*r = ∑ j, a j - e := by
  rw [sum_sub_distrib, ← mul_sum, h]
  ring

theorem decay (q : ℝ) (hq : 0 ≤ q) (hu : q ≤ 1) (m : ℕ) :
    1-(m:ℝ)*(1-q) ≤ q^m ∧ q^m ≤ 1 := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [pow_succ, Nat.cast_succ]
    constructor
    · nlinarith [mul_le_mul_of_nonneg_right ih.1 hq,
        mul_nonneg (Nat.cast_nonneg (α := ℝ) m) (sq_nonneg (1-q))]
    · exact (mul_le_mul_of_nonneg_right ih.2 hq).trans (by simpa using hu)

theorem amplify (q : ℝ) (hq : 0 ≤ q) (m : ℕ) :
    q^m * (1+(m:ℝ)*(1-q)) ≤ 1 := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [pow_succ, Nat.cast_succ]
    have h : q*(1+((m:ℝ)+1)*(1-q)) ≤ 1+(m:ℝ)*(1-q) := by
      nlinarith [mul_nonneg (Nat.cast_nonneg (α := ℝ) m) (sq_nonneg (1-q)),
        sq_nonneg (1-q)]
    rw [mul_assoc]
    exact (mul_le_mul_of_nonneg_left h (pow_nonneg hq _)).trans ih

/-- No relative gap on any one step bounds the drift from zero. -/
theorem walk (q : ℝ) (hq : 0 ≤ q) (hu : q ≤ 1) (f : ℕ → ℝ)
    (hf : 0 ≤ f 0) (m : ℕ)
    (step : ∀ i < m, q*f i ≤ f (i+1) ∧ q*f (i+1) ≤ f i) :
    q^m*|f m-f 0| ≤ m*(1-q)*f 0 := by
  have both : q^m*f 0 ≤ f m ∧ q^m*f m ≤ f 0 := by
    induction m with
    | zero => simp
    | succ m ih =>
      obtain ⟨a,b⟩ := ih fun i hi => step i (by omega)
      obtain ⟨x,y⟩ := step m (by omega)
      constructor
      · rw [pow_succ', mul_assoc]
        exact (mul_le_mul_of_nonneg_left a hq).trans x
      · rw [pow_succ, mul_assoc]
        exact (mul_le_mul_of_nonneg_left y (pow_nonneg hq _)).trans b
  have h := decay q hq hu m
  have l := mul_le_mul_of_nonneg_right h.1 hf
  have u := mul_le_mul_of_nonneg_right h.2 hf
  rw [← abs_of_nonneg (pow_nonneg hq m), ← abs_mul, abs_le]
  constructor
  · have hm := mul_le_mul_of_nonneg_left both.1 (pow_nonneg hq m)
    nlinarith [mul_nonneg (sq_nonneg (q^m-1)) hf]
  · nlinarith [both.2]

/-- Given the product formula estimate and the interpolation identity,
    extract an actual pair of nonzero relative separation. -/
theorem adjacent (D : ℕ) (q z : ℝ) (f L : ℕ → ℝ)
    (hq : 0 ≤ q) (hu : q ≤ 1)
    (scale : (D:ℝ)*(512*(1-q)) = 1)
    (neg : z < 0) (nn : ∀ j ≤ D^2, 0 ≤ f j)
    (eq : z-f 0 = ∑ i ∈ range D, L i * (f ((i+1)^2)-f 0))
    (coeff : ∀ i < D, |L i| * (((i+1)^2 : ℕ):ℝ) ≤ 192*q^((i+1)^2)) :
    ∃ i < D^2, (0 < f i ∧ f (i+1) ≤ q*f i) ∨
      (0 < f (i+1) ∧ f i ≤ q*f (i+1)) := by
  by_contra! bad
  have hf := nn 0 (Nat.zero_le _)
  have step : ∀ j < D^2, q*f j ≤ f (j+1) ∧ q*f (j+1) ≤ f j := by
    intro j hj
    obtain ⟨a,b⟩ := bad j hj
    have p := nn j hj.le
    have r := nn (j+1) hj
    constructor
    · by_cases h : 0 < f j
      · exact (a h).le
      · rw [le_antisymm (not_lt.mp h) p, mul_zero]
        exact r
    · by_cases h : 0 < f (j+1)
      · exact (b h).le
      · rw [le_antisymm (not_lt.mp h) r, mul_zero]
        exact p
  have term : ∀ i ∈ range D,
      -(192*(1-q)*f 0) ≤ L i * (f ((i+1)^2)-f 0) := by
    intro i hi
    have hd := mem_range.mp hi
    let m := (i+1)^2
    have hm : 0 < m := Nat.pow_pos (Nat.succ_pos _)
    have ht : m ≤ D^2 := Nat.pow_le_pow_left hd 2
    have w := walk q hq hu f hf m fun j hj => step j (lt_of_lt_of_le hj ht)
    refine (abs_le.mp ?_).1
    rw [abs_mul]
    apply le_of_mul_le_mul_right _ (show (0:ℝ) < m by exact_mod_cast hm)
    calc
      _ = (|L i| * (m:ℝ)) * |f m-f 0| := by
        unfold m
        ring
      _ ≤ (192*q^m) * |f m-f 0| :=
        mul_le_mul_of_nonneg_right (coeff i hd) (abs_nonneg _)
      _ = 192*(q^m*|f m-f 0|) := by ring
      _ ≤ 192*(m*(1-q)*f 0) := mul_le_mul_of_nonneg_left w (by norm_num)
      _ = _ := by ring
  have sum := sum_le_sum term
  rw [sum_const, card_range, nsmul_eq_mul, ← eq] at sum
  nlinarith [congrArg (fun x : ℝ => x*f 0) scale]

theorem half (q : ℝ) (hq : 0 ≤ q) (n : ℕ)
    (h : (n:ℝ)*(1-q) = 1) : q^n ≤ 1/2 := by
  have a := amplify q hq n
  rw [h] at a
  linarith

#print axioms rectangle
#print axioms residual
#print axioms decay
#print axioms amplify
#print axioms walk
#print axioms adjacent
#print axioms half
end SwitchSigned
