import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Independent certificate for the long-strip leaf. Coordinates and
lengths below are scaled by 3 / modulus. The anchor is at zero. -/
namespace StripPotential
open Finset

def clip (x : ℝ) := min 1 (max 0 x)

theorem bounds (x : ℝ) : 0 ≤ clip x ∧ clip x ≤ 1 :=
  ⟨le_min zero_le_one (le_max_left _ _), min_le_left _ _⟩

theorem slope {x y : ℝ} (h : y ≤ x) (i : ℝ) :
    0 ≤ clip (x-i) - clip (y-i) ∧ clip (x-i) - clip (y-i) ≤ x-y := by
  refine ⟨sub_nonneg.mpr (min_le_min le_rfl (max_le_max le_rfl (by linarith))), ?_⟩
  by_cases top : 1 ≤ y-i
  · have a := (bounds (x-i)).2
    have b : 1 ≤ clip (y-i) := le_min le_rfl (le_trans top (le_max_right _ _))
    linarith
  by_cases bot : x-i ≤ 0
  · have a : clip (x-i) ≤ 0 :=
      le_trans (min_le_right _ _) (max_le le_rfl bot)
    have b := (bounds (y-i)).1
    linarith
  have a : clip (x-i) ≤ x-i :=
    le_trans (min_le_right _ _) (max_le (le_of_not_ge bot) le_rfl)
  have b : y-i ≤ clip (y-i) := le_min (le_of_not_ge top) (le_max_right _ _)
  linarith

/-- y is the backward coordinate immediately after this interval.
hit = 1 when the marked point is covered. A right endpoint at the
anchor itself is excluded, hence equality of x and d does not wrap. -/
theorem residual (i x d y hit : ℝ) (hi : 0 ≤ i) (hi' : i ≤ 2)
    (hx : 0 ≤ x) (hd : 0 ≤ d)
    (edge : (d ≤ x ∧ y = x-d ∧ hit = 0) ∨ (x < d ∧ y = x-d+3 ∧ hit = 1)) :
    0 ≤ clip (x-i) - clip (y-i) + hit ∧
    clip (x-i) - clip (y-i) + hit ≤ d := by
  rcases edge with ⟨_, rfl, rfl⟩ | ⟨below, rfl, rfl⟩
  · have a := slope (x := x) (y := x-d) (by linarith) i
    constructor <;> linarith
  · have a := slope hx i
    have b := slope (x := 3) (y := x-d+3) (by linarith) i
    have h0 : clip (0-i) = 0 := by
      unfold clip
      rw [max_eq_left (by linarith), min_eq_right zero_le_one]
    have h3 : clip (3-i) = 1 := by
      exact min_eq_left (le_trans (by linarith : (1 : ℝ) ≤ 3-i) (le_max_right _ _))
    have h1 := (bounds (x-i)).1
    have h2 := (bounds (x-d+3-i)).2
    constructor <;> linarith

theorem starts (x : ℝ) (h : 0 < clip (x-1)) : clip (x-0) = 1 := by
  have lt : 1 < x := by
    by_contra! le
    have : clip (x-1) ≤ 0 := le_trans (min_le_right _ _) (max_le le_rfl (by linarith))
    linarith
  exact min_eq_left (le_trans (by linarith : 1 ≤ x-0) (le_max_right _ _))

theorem ends (x : ℝ) (h : 0 < 1 - clip (x-1)) : 1 - clip (x-2) = 1 := by
  have lt : x < 2 := by
    by_contra! le
    have : 1 ≤ clip (x-1) := le_min le_rfl (le_trans (by linarith : 1 ≤ x-1) (le_max_right _ _))
    linarith
  unfold clip
  rw [max_eq_left (by linarith), min_eq_right zero_le_one, sub_zero]

/-- m i j is the joint mass of indicator tests i and j, including the
diagonal. a is the middle coefficient. f i is either outer coefficient
vector. loss i tests the sum of the middle and selected outer residuals
against i. zz is the sum of products of two middle residuals. -/
theorem mixed {ι : Type} [Fintype ι]
    (a : ι → ℝ) (m f : ι → ι → ℝ) (loss : ι → ℝ)
    (z zz delta q eps : ℝ)
    (ha : ∀ i, 0 ≤ a i) (hm : ∀ i j, 0 ≤ m i j)
    (hf : ∀ i j, 0 ≤ f i j) (diag : ∀ i, 0 < a i → f i i = 1)
    (he : eps ≤ 1/2) (hz : 0 ≤ z) (hzz : 0 ≤ zz)
    (small : ∀ i, loss i ≤ eps * m i i)
    (first : delta = (∑ i, a i * m i i) - z)
    (second : q = (∑ i, a i * ((∑ j, f i j * m i j) - loss i)) + zz) :
    delta / 2 ≤ q := by
  have row : ∀ i, (1/2 : ℝ) * (a i * m i i) ≤
      a i * ((∑ j, f i j * m i j) - loss i) := by
    intro i
    rcases (ha i).eq_or_lt with eq | pos
    · simp [← eq]
    have d := single_le_sum (s := univ) (f := fun j => f i j * m i j)
      (fun j _ => mul_nonneg (hf i j) (hm i j)) (mem_univ i)
    change f i i * m i i ≤ ∑ j, f i j * m i j at d
    rw [diag i pos, one_mul] at d
    rw [mul_left_comm]
    exact mul_le_mul_of_nonneg_left
      (by linarith only [d, small i, mul_le_mul_of_nonneg_right he (hm i i)]) (ha i)
  have total := sum_le_sum (s := univ) (fun i _ => row i)
  rw [← mul_sum] at total
  linarith only [total, first, second, hz, hzz]

end StripPotential

#print axioms StripPotential.bounds
#print axioms StripPotential.slope
#print axioms StripPotential.residual
#print axioms StripPotential.starts
#print axioms StripPotential.ends
#print axioms StripPotential.mixed
