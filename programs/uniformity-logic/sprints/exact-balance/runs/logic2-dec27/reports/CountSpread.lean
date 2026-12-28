import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- Arithmetic for the reference and separation. All arguments are over
   real numbers. Neither powers nor rational scores need explicit evaluation. -/
namespace CountSpread

theorem reference (M S L B : ℝ)
    (pos : 0 ≤ M) (small : S ≤ L) (large : M*L ≤ 2*B)
    (top : B ≤ M*(S+L)) :
    M*(S+L) ≤ 4*B ∧ 4*B ≤ 4*M*(S+L) := by
  constructor
  · linarith [mul_le_mul_of_nonneg_left small pos]
  · linarith

noncomputable def u (x : ℝ) : ℕ → ℝ
  | 0 => x
  | j+1 => 4*u x j*(1-u x j)

noncomputable def f (x : ℝ) : ℕ → ℝ
  | 0 => 1
  | j+1 => f x j*(1-u x j)

theorem ranges (x : ℝ) (lo : 0 ≤ x) (hi : x ≤ 1) (j : ℕ) :
    (0 ≤ u x j ∧ u x j ≤ 1) ∧ (0 ≤ f x j ∧ f x j ≤ 1) := by
  induction j with
  | zero => simp [f, u, lo, hi]
  | succ j ih =>
    obtain ⟨⟨a,b⟩,⟨c,d⟩⟩ := ih
    rw [u, f]
    refine ⟨⟨mul_nonneg (by positivity) (sub_nonneg.mpr b), ?_⟩,
      mul_nonneg c (sub_nonneg.mpr b), ?_⟩
    · nlinarith [sq_nonneg (2*u x j - 1)]
    · nlinarith [mul_nonneg a c]

theorem telescopes (x : ℝ) (j : ℕ) : u x j = 4^j*x*f x j := by
  induction j with
  | zero => simp [u, f]
  | succ j ih =>
    rw [u, f, ih, pow_succ]
    ring

theorem leakage (x : ℝ) (lo : 0 ≤ x) (hi : x ≤ 1) (j : ℕ) :
    3*(1-f x j) ≤ (4^j-1)*x := by
  induction j with
  | zero => simp [f]
  | succ j ih =>
    obtain ⟨⟨a,_⟩,⟨_,d⟩⟩ := ranges x lo hi j
    have hu : u x j ≤ 4^j*x := by
      rw [telescopes]
      exact mul_le_of_le_one_right (by positivity) d
    have hh : f x j*u x j ≤ 4^j*x := (mul_le_of_le_one_left a d).trans hu
    rw [f, pow_succ]
    linarith

theorem high (x : ℝ) (lo : 0 ≤ x) (hi : x ≤ 1)
    (j : ℕ) (big : 16 ≤ 4^j*x) : 16*f x j ≤ 1 := by
  obtain ⟨⟨_,b⟩,⟨c,_⟩⟩ := ranges x lo hi j
  exact (mul_le_mul_of_nonneg_right big c).trans ((telescopes x j).symm.le.trans b)

theorem low (x : ℝ) (lo : 0 ≤ x) (hi : x ≤ 1)
    (j : ℕ) (tiny : 4^j*x ≤ 1/8) : 16*(1-f x j) ≤ 1 := by
  linarith [leakage x lo hi j]

theorem factor (x y e : ℝ) (lx : 0 ≤ x) (ux : x ≤ 1)
    (ly : 0 ≤ y) (uy : y ≤ 1) :
    (x ≤ e ∨ y ≤ e → x*y ≤ e) ∧
    (1-x ≤ e → 1-y ≤ e → 1-x*y ≤ 2*e) := by
  constructor
  · rintro (hx|hy)
    · exact (mul_le_of_le_one_right lx uy).trans hx
    · exact (mul_le_of_le_one_left ly ux).trans hy
  · intro hx hy
    nlinarith [mul_nonneg (sub_nonneg.mpr ux) (sub_nonneg.mpr uy)]

#print axioms reference
#print axioms ranges
#print axioms telescopes
#print axioms leakage
#print axioms high
#print axioms low
#print axioms factor
end CountSpread
