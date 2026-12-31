import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LocalApex
open Finset

noncomputable def dx (m j : ℝ) := 6*j - 3*(m+1)
noncomputable def dy (m j : ℝ) := 6*j^2 - (m+1)*(2*m+1)
noncomputable def base (m i : ℝ) := 6*i^2 - 6*(m+1)*i + (m+1)*(2*m+1) - 3

theorem totals (m : ℕ) :
    (∑ j ∈ range m, (6:ℝ)*((j:ℝ)+1)) = 3*m*(m+1) ∧
    (∑ j ∈ range m, (6:ℝ)*((j:ℝ)+1)^2) = (m:ℝ)*(m+1)*(2*m+1) := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ, sum_range_succ, ih.1, ih.2, Nat.cast_succ]
    constructor <;> ring

theorem centered (m : ℕ) :
    (∑ j ∈ range m, dx m (j+1)) = 0 ∧ (∑ j ∈ range m, dy m (j+1)) = 0 := by
  unfold dx dy
  obtain ⟨x,y⟩ := totals m
  simp only [sum_sub_distrib, x, y, sum_const, card_range, nsmul_eq_mul]
  constructor <;> ring

theorem flag (m i j : ℝ) :
    dy m j - 2*i*dx m j + base m i = 6*(j-i)^2-3 := by
  unfold base dx dy
  ring

theorem outside {i j : ℝ} (apart : i+1 ≤ j ∨ j+1 ≤ i) :
    3 ≤ 6*(j-i)^2-3 := by
  rcases apart with h | h
  · nlinarith [sq_nonneg (j-i-1)]
  · nlinarith [sq_nonneg (i-j-1)]

theorem bounds {m i : ℝ} (hm : 4 ≤ m) (lo : 1 ≤ i) (hi : i ≤ m) :
    0 < base m i ∧ base m i ≤ 6*m^2 ∧ |dx m i| + |dy m i| ≤ 12*m^2 := by
  unfold base dx dy
  have hh : m ≤ m^2 := by nlinarith
  have hp : i^2 ≤ m^2 := by nlinarith
  have h₁ : |6*i-3*(m+1)| ≤ 6*m^2 := by
    rw [abs_le]
    constructor <;> nlinarith
  have h₂ : |6*i^2-(m+1)*(2*m+1)| ≤ 6*m^2 := by
    rw [abs_le]
    constructor <;> nlinarith
  refine ⟨?_, ?_, by linarith⟩
  · nlinarith [sq_nonneg (2*i-(m+1))]
  · nlinarith [mul_nonneg (sub_nonneg.mpr lo) (sub_nonneg.mpr hi)]

/-- Tilt by a multiple of F_3 to annihilate v, while leaving rows in
    its kernel unchanged up to scaling. -/
theorem tilt (ellV beta : ℝ) :
    beta*ellV-ellV*beta = 0 ∧
    ∀ (a t : ℝ), beta*(a+t*ellV)-ellV*(t*beta) = beta*a := by
  constructor
  · ring
  · intros; ring

/-- x and y are the old inputs at the shifted price, u and v their
    individual linear offsets. The physical gap is exactly the old one. -/
theorem translated (x y u v : ℝ) :
    max ((x+u)+v) ((y+v)+u) = max x y + (u+v) ∧
    ((x+u)+v) - ((y+v)+u) = x-y := by
  constructor
  · rw [← max_add_add_right]
    congr 1 <;> ring
  · ring

/-- A shifted comparison with row normalized by its v reading cannot
    have a protected direction when a flag coefficient is nonzero. -/
theorem avoid {a b t l D : ℝ} (old : |a| ≤ D) (target : |b| ≤ 1)
    (big : D+1 < t) (nz : 1 ≤ |l|) : a + t*l ≠ b := by
  intro eq
  have pos : 0 < t := by linarith [abs_nonneg a]
  have h : t ≤ |t*l| := by
    rw [abs_mul, abs_of_pos pos]
    simpa only [mul_one] using mul_le_mul_of_nonneg_left nz pos.le
  rw [show t*l = b-a by linarith] at h
  linarith [abs_sub b a]

/-- Center and surviving ordinary slack divided by the common positive
    row rate. B is A*c and u is T*beta*c. -/
theorem dominance {p m B u center ordinary sc so : ℝ}
    (hp : 1 ≤ p) (hm : 1 ≤ m) (hb : 0 < B) (hu : 2*m*B ≤ u)
    (hc : center ≤ (m*p+1)*B) (ho : 0 ≤ ordinary)
    (ac : sc ≤ p*u) (ao : 3*u ≤ so) :
    center + sc ≤ p*(ordinary + so) := by
  have np : 0 ≤ p := by linarith
  have eq : 1 ≤ m*p := by nlinarith
  have h := mul_le_mul_of_nonneg_right eq hb.le
  have U : 0 ≤ u := by nlinarith
  have pay := mul_le_mul_of_nonneg_left hu np
  linarith [mul_le_mul_of_nonneg_left ao np, mul_nonneg np ho, mul_nonneg np U]

#print axioms totals
#print axioms centered
#print axioms flag
#print axioms outside
#print axioms bounds
#print axioms tilt
#print axioms translated
#print axioms avoid
#print axioms dominance
end LocalApex
