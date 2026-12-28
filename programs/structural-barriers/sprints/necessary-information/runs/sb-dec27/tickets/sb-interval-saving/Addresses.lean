import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

/-! Finite inequalities used in proof.md. Supply the conditional laws,
the conditional-mean identities and the factorization of the unconditioned
two-offset law as in that argument. -/

namespace Addresses
open Finset Real
noncomputable section
variable {Ω : Type*} [Fintype Ω]

def avg (μ f : Ω → ℝ) : ℝ := ∑ x, μ x * f x

theorem root_sum (m : Ω → ℝ) (hm : ∀ i, 0 ≤ m i) (total : ∑ i, m i ≤ 1) :
    (∑ i, √(m i)) ^ 2 ≤ (Fintype.card Ω : ℝ) := by
  have h := sum_mul_sq_le_sq_mul_sq univ (fun i => √(m i)) (fun _ : Ω => (1:ℝ))
  simp only [mul_one, one_pow, sq_sqrt (hm _), sum_const, card_univ, nsmul_eq_mul] at h
  exact h.trans (mul_le_of_le_one_left (by positivity) total)

/-- The second moment budget in (5). diff t is the expected increment
of the squared prediction, identified by one step of conditional expectation. -/
theorem increment_budget (T : ℕ) (energy diff : ℕ → ℝ)
    (initial : 0 ≤ energy 0) (last : energy T ≤ 1)
    (step : ∀ t, t < T → diff t = energy (t+1) - energy t) :
    ∑ t ∈ range T, diff t ≤ 1 := by
  have h : ∑ t ∈ range T, diff t = energy T - energy 0 := by
    rw [← sum_range_sub energy]
    exact sum_congr rfl fun t ht => step t (mem_range.mp ht)
  linarith

lemma pair_change (μ x y : Ω → ℝ) (pos : ∀ i, 0 ≤ μ i) :
    avg μ (fun i => |x i| * |y i|) ≤
    √(avg μ (fun i => x i^2)) * √(avg μ (fun i => y i^2)) := by
  let f := fun i => √(μ i) * |x i|
  let g := fun i => √(μ i) * |y i|
  have eq : avg μ (fun i => |x i| * |y i|) = ∑ i, f i * g i := by
    apply sum_congr rfl
    intro i _
    dsimp [f,g]
    rw [mul_mul_mul_comm (√(μ i)) |x i|, mul_self_sqrt (pos i)]
  rw [eq]
  simpa only [avg,f,g,mul_pow,sq_abs,sq_sqrt (pos _)] using
    Real.sum_mul_le_sqrt_mul_sqrt univ f g

/-- Centering at the three means, pointwise before averaging. -/
lemma center (x y z a b c : ℝ) (hz : |z| ≤ 1) (hb : |b| ≤ 1) (ha : |a| ≤ 1) :
    |x*y*z-a*b*c-((x-a)*b*c + a*(y-b)*c + a*b*(z-c))| ≤
      |x-a| * |y-b| + |x-a| * |z-c| + |y-b| * |z-c| := by
  rw [show x*y*z-a*b*c-((x-a)*b*c + a*(y-b)*c + a*b*(z-c)) =
    (x-a)*(y-b)*z+(x-a)*(z-c)*b+(y-b)*(z-c)*a by ring]
  refine (abs_add_le _ _).trans (add_le_add ((abs_add_le _ _).trans
    (add_le_add ?_ ?_)) ?_)
  · rw [abs_mul, abs_mul]
    exact mul_le_of_le_one_right (by positivity) hz
  · rw [abs_mul, abs_mul]
    exact mul_le_of_le_one_right (by positivity) hb
  · rw [abs_mul, abs_mul]
    exact mul_le_of_le_one_right (by positivity) ha

def energy (μ x : Ω → ℝ) (a : ℝ) := avg μ (fun i => (x i-a)^2)

/-- (6) for three predictions under any finite conditional law. -/
theorem product_error (μ x y z : Ω → ℝ) (a b c : ℝ)
    (pos : ∀ i, 0 ≤ μ i) (mass : ∑ i, μ i = 1)
    (hx : avg μ x = a) (hy : avg μ y = b) (hz : avg μ z = c)
    (ha : |a| ≤ 1) (hb : |b| ≤ 1) (bound : ∀ i, |z i| ≤ 1) :
    |avg μ (fun i => x i*y i*z i) - a*b*c| ≤
      √(energy μ x a) * √(energy μ y b) + √(energy μ x a) * √(energy μ z c)
        + √(energy μ y b) * √(energy μ z c) := by
  let r := fun i => x i*y i*z i-a*b*c-
    ((x i-a)*b*c + a*(y i-b)*c + a*b*(z i-c))
  have ident : avg μ (fun i => x i*y i*z i) - a*b*c = avg μ r := by
    have rep : avg μ r = avg μ (fun i => x i*y i*z i) - (avg μ x)*b*c -
        a*(avg μ y)*c - a*b*(avg μ z) + 2*a*b*c*(∑ i, μ i) := by
      unfold avg
      simp only [mul_sum,sum_mul,← sum_sub_distrib,← sum_add_distrib]
      exact sum_congr rfl fun _ _ => by dsimp [r]; ring
    rw [rep,hx,hy,hz,mass]
    ring
  rw [ident]
  refine (abs_sum_le_sum_abs _ _).trans (le_trans ?_
    (add_le_add (add_le_add
      (pair_change μ (fun i => x i-a) (fun i => y i-b) pos)
      (pair_change μ (fun i => x i-a) (fun i => z i-c) pos))
      (pair_change μ (fun i => y i-b) (fun i => z i-c) pos)))
  unfold avg
  rw [← sum_add_distrib,← sum_add_distrib]
  apply sum_le_sum
  intro i _
  rw [abs_mul, abs_of_nonneg (pos i), ← mul_add, ← mul_add]
  exact mul_le_mul_of_nonneg_left (center (x i) (y i) (z i) a b c (bound i) hb ha) (pos i)

/-- (7) with the address class represented by a zero-one function.
The product identity is on the full uniform set of base points. -/
theorem address (μ mask x y : Ω → ℝ) (pos : ∀ i, 0 ≤ μ i)
    (hb : ∀ i, mask i ^ 2 = mask i)
    (hx : ∀ i, 0 ≤ x i) (hy : ∀ i, 0 ≤ y i)
    (pair : avg μ (fun i => x i*y i) = avg μ x * avg μ y) :
    avg μ (fun i => mask i * √(x i*y i)) ≤ √(avg μ mask) * ((avg μ x + avg μ y)/2) := by
  let f := fun i => √(μ i) * mask i
  let g := fun i => √(μ i) * √(x i*y i)
  have r : avg μ (fun i => mask i * √(x i*y i)) = ∑ i, f i*g i := by
    exact sum_congr rfl fun i _ => by
      dsimp [f,g]
      rw [mul_mul_mul_comm (√(μ i)) (mask i),mul_self_sqrt (pos i)]
  have first : ∑ i, f i^2 = avg μ mask := by
    simp only [avg,f,mul_pow,sq_sqrt (pos _),hb]
  have second : ∑ i, g i^2 = avg μ x * avg μ y := by
    rw [← pair]
    exact sum_congr rfl fun i _ => by
      dsimp [g]
      rw [mul_pow,sq_sqrt (pos i),sq_sqrt (mul_nonneg (hx i) (hy i))]
  have u : 0 ≤ avg μ x := sum_nonneg fun i _ => mul_nonneg (pos i) (hx i)
  have v : 0 ≤ avg μ y := sum_nonneg fun i _ => mul_nonneg (pos i) (hy i)
  rw [r]
  refine (Real.sum_mul_le_sqrt_mul_sqrt univ f g).trans ?_
  rw [first,second]
  apply mul_le_mul_of_nonneg_left _ (sqrt_nonneg _)
  apply Real.sqrt_le_iff.mpr
  exact ⟨by positivity,by nlinarith [sq_nonneg (avg μ x - avg μ y)]⟩

/-- (10) with x the cube root of the actual probability and b the
padded comparison. Input N = n+1 in the paper's notation. -/
theorem linear_root (x b E : ℝ) (n : ℕ) (hn : n ≤ 8)
    (hb : 1/12 ≤ b) (he : 0 ≤ E) (hp : x^(n+1) ≤ b^(n+1)+E) :
    x ≤ b + 12^8*E := by
  by_cases h : x ≤ b
  · exact h.trans (le_add_of_nonneg_right (by positivity))
  have bx := le_of_not_ge h
  have b0 : 0 ≤ b := by linarith
  have low : (1/12:ℝ)^8 ≤ b^n :=
    (pow_le_pow_of_le_one (by norm_num) (by norm_num) hn).trans
      (pow_le_pow_left₀ (by norm_num) hb n)
  have prod : b^n * x ≤ x^n * x :=
    mul_le_mul_of_nonneg_right (pow_le_pow_left₀ b0 bx n) (b0.trans bx)
  rw [pow_succ,pow_succ] at hp
  have h1 := mul_le_mul_of_nonneg_right low (sub_nonneg.mpr bx)
  linarith only [h1,hp,prod]

#print axioms root_sum
#print axioms increment_budget
#print axioms product_error
#print axioms address
#print axioms linear_root
end
end Addresses
