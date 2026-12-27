import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Inside

def central (k a : ℤ) : Prop := -k < 2*a ∧ 2*a < k

/-- Uniqueness in the open symmetric interval. -/
lemma lift_eq {k a b : ℤ} (ha : central k a) (hb : central k b)
    (eq : a % k = b % k) : a = b := by
  have norm (x : ℤ) (h : central k x) : x % k = if x < 0 then x+k else x := by
    unfold central at h
    split
    · rw [← Int.add_emod_self (a := x) (b := k)]
      exact Int.emod_eq_of_lt (by omega) (by omega)
    · exact Int.emod_eq_of_lt (by omega) (by omega)
  rw [norm a ha, norm b hb] at eq
  unfold central at ha hb
  split at eq <;> split at eq <;> omega

def wide (k n x y : ℤ) : Prop :=
  0 < |y| ∧ |x| ≤ |y| ∧ 8*n*|y| ≤ k

def move (j x y : ℤ) := x + 4*j*y

lemma bounds {k n x y j : ℤ} (w : wide k n x y) (lo : 0 ≤ j) (hi : j < n) :
    central k (move j x y) ∧ central k y := by
  rcases w with ⟨p, q, b⟩
  have d : 8*(j+1)*|y| ≤ k :=
    le_trans (mul_le_mul_of_nonneg_right (by omega) p.le) b
  have m : |move j x y| ≤ |x| + 4*j*|y| := by
    unfold move
    exact (abs_add_le x (4*j*y)).trans (by rw [abs_mul, abs_of_nonneg (show 0 ≤ 4*j by omega)])
  have g : 2*|move j x y| < k := by linarith
  have r : 2*|y| < k := by nlinarith
  have central_of (z : ℤ) (h : 2*|z| < k) : central k z :=
    ⟨by linarith [neg_le_abs z], by linarith [le_abs_self z]⟩
  exact ⟨central_of _ g, central_of _ r⟩

/-- Simultaneous disjointness and injectivity of the first n even
    powers of the transposed horizontal shear on the wide cone. -/
theorem pack {k n x y u v j l : ℤ}
    (w : wide k n x y) (w' : wide k n u v)
    (j₀ : 0 ≤ j) (j₁ : j < n) (l₀ : 0 ≤ l) (l₁ : l < n)
    (ex : move j x y % k = move l u v % k) (ey : y % k = v % k) :
    j = l ∧ x = u ∧ y = v := by
  have h := bounds w j₀ j₁
  have h' := bounds w' l₀ l₁
  have e := lift_eq h.1 h'.1 ex
  have same := lift_eq h.2 h'.2 ey
  subst v
  unfold move at e
  have gap : 4 * |j-l| * |y| = |u-x| := by
    have q : 4*(j-l)*y = u-x := by linarith
    rw [← q, abs_mul, abs_mul, abs_of_nonneg (show (0:ℤ) ≤ 4 by omega)]
  have jj : j = l := by
    by_contra ne
    have r : 1 ≤ |j-l| := by
      have : 0 < |j-l| := abs_pos.mpr (sub_ne_zero.mpr ne)
      omega
    have s := mul_le_mul_of_nonneg_right (show 4 ≤ 4*|j-l| by omega) (abs_nonneg y)
    linarith [abs_sub u x, w.1, w.2.1, w'.2.1]
  subst l
  exact ⟨rfl, by linarith, rfl⟩

/-- The transposed vertical shear leaves the complementary narrow cone. -/
theorem separate {k x y u v : ℤ}
    (p : |y| < |x|) (q : 8*|x| ≤ k) (p' : |v| < |u|) (q' : 8*|u| ≤ k)
    (ex : x % k = u % k) (ey : (2*x+y) % k = v % k) : False := by
  have h : central k x ∧ central k (2*x+y) := by
    unfold central
    rcases le_total 0 x with h|h
    · rw [abs_of_nonneg h] at p q
      have a := abs_lt.mp p
      omega
    · rw [abs_of_nonpos h] at p q
      have a := abs_lt.mp p
      omega
  have h' : central k u ∧ central k v := by
    have a := abs_lt.mp p'
    unfold central
    have x₁ := le_abs_self u
    have x₂ := neg_le_abs u
    omega
  have e := lift_eq h.1 h'.1 ex
  have f := lift_eq h.2 h'.2 ey
  subst u
  subst v
  have a := abs_lt.mp p
  have b := abs_lt.mp p'
  rcases le_total 0 x with h|h
  · rw [abs_of_nonneg h] at a b
    omega
  · rw [abs_of_nonpos h] at a b
    omega

#print axioms pack
#print axioms separate
end Inside
