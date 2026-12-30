import Parity
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace ImageCheck
open Finset

/- If the box is projected along the apex, the right side is its support
   value. The hypotheses are on the original nonzero score and one tied
   difference. They allow maps with a kernel and arbitrary real scores. -/
theorem boxBeats {I : Type} [Fintype I] (w l g : I → ℝ) (a : ℝ)
    (nonzero : ∃ i, w i ≠ 0) (tied : ∑ i, w i * g i = 0)
    (sep : 1 ≤ |∑ i, l i * g i|) (small : ∀ i, |g i| ≤ 1) :
    a < 3 * ∑ i, |w i - a * l i| := by
  let r := fun i => w i - a * l i
  have eq : ∑ i, r i * g i = -(a * ∑ i, l i * g i) := by
    simp only [r, sub_mul, mul_assoc, sum_sub_distrib, tied, zero_sub, mul_sum]
  have margin : |a| ≤ ∑ i, |r i| := calc
    |a| = |a| * 1 := (mul_one _).symm
    _ ≤ |a| * |∑ i, l i * g i| := mul_le_mul_of_nonneg_left sep (abs_nonneg _)
    _ = |∑ i, r i * g i| := by rw [eq, abs_neg, abs_mul]
    _ ≤ ∑ i, |r i * g i| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ i, |r i| := by
      apply sum_le_sum
      intro i _
      rw [abs_mul]
      exact mul_le_of_le_one_right (abs_nonneg _) (small i)
  change a < 3 * ∑ i, |r i|
  by_cases ha : a = 0
  · subst a
    obtain ⟨j,hj⟩ := nonzero
    exact mul_pos (by norm_num) (sum_pos' (fun i _ => abs_nonneg _)
      ⟨j,mem_univ _,abs_pos.mpr (by simpa [r] using hj)⟩)
  · linarith [le_abs_self a, abs_pos.mpr ha]

def entry (a b x : ℤ) := 6*x*b + 3*a

theorem radius {a b x M : ℤ} (ha : |a| ≤ 2) (hb : |b| ≤ 2)
    (hx : 0 ≤ x) (hi : x ≤ M) : |entry a b x| ≤ 12*M + 6 := by
  apply le_trans (abs_add_le _ _)
  rw [abs_mul, abs_mul, abs_mul, abs_of_nonneg hx]
  norm_num
  nlinarith

/-- Two integer prices on one affine line, including orientation reversal.
    The scale is fixed once for the entire line. -/
theorem probe {I : Type} (w : Fin 6 → Word I) (inj : Function.Injective w) :
    let u := alt (w 2) (w 3) (w 0) (w 1)
    let v := alt (w 4) (w 5) (w 0) (w 1)
    ∃ i j t s, (1 : ℤ) ≤ t ∧ (s = (1 : ℤ) ∨ s = -1) ∧
      ∀ x M : ℤ, 0 ≤ x → x ≤ M →
      let p := s * entry (u j) (v j) x
      let q := -s * entry (u i) (v i) x
      |p| ≤ 12*M + 6 ∧ |q| ≤ 12*M + 6 ∧
      p * u i + q * u j = t * (6*x) ∧ p * v i + q * v j = t * (-3) := by
  intro u v
  obtain ⟨i,j,oddDet⟩ := minor w inj
  let d := u i * v j - u j * v i
  change d % 2 = 1 at oddDet
  have sign : ∃ s : ℤ, 1 ≤ s * d ∧ (s = 1 ∨ s = -1) := by
    by_cases hp : 0 < d
    · exact ⟨1,by omega,Or.inl rfl⟩
    · exact ⟨-1,by omega,Or.inr rfl⟩
  obtain ⟨s,pos,unit⟩ := sign
  have hs : |s| = 1 := by rcases unit with rfl|rfl <;> norm_num
  refine ⟨i,j,s*d,s,pos,unit,?_⟩
  intro x M hx hM p q
  refine ⟨?_,?_,?_,?_⟩
  · dsimp only [p]
    rw [abs_mul, hs, one_mul]
    exact radius (altRange _ _ _ _ _) (altRange _ _ _ _ _) hx hM
  · dsimp only [q]
    rw [abs_mul, abs_neg, hs, one_mul]
    exact radius (altRange _ _ _ _ _) (altRange _ _ _ _ _) hx hM
  · dsimp only [p, q, entry, d]
    ring
  · dsimp only [p, q, entry, d]
    ring

/-- A short-case probe kills a common (1,1,1) difference. -/
theorem shortProbe (r t : ℝ) (x : ℤ) :
    (6*x : ℝ)*(1-r) + (-3)*(-r) + (-6*x+3)*(-r) = 6*x ∧
    (6*x : ℝ)*(-t) + (-3)*(1-t) + (-6*x+3)*(-t) = -3 ∧
    (6*x : ℤ) + (-3) + (-6*x+3) = 0 := by
  constructor
  · ring
  constructor <;> ring

theorem shortRadius {x M : ℤ} (hx : 0 ≤ x) (hi : x ≤ M) :
    |6*x| ≤ 12*M+6 ∧ |(-3 : ℤ)| ≤ 12*M+6 ∧ |-6*x+3| ≤ 12*M+6 := by
  simp only [abs_le]
  omega

/-- Even the most adverse unit errors cannot make a tested triple affine. -/
theorem gap (x s a b c l m r : ℝ) (scale : 1 ≤ s) (convex : 2*b ≤ a+c)
    (left : |l - (3*s*(x-1)^2 + a)| ≤ 1)
    (middle : |m - (3*s*x^2 + b)| ≤ 1)
    (right : |r - (3*s*(x+1)^2 + c)| ≤ 1) :
    2 ≤ l + r - 2*m := by
  rw [abs_le] at left middle right
  linarith only [scale, convex, left.1, middle.2, right.1]

#print axioms gap
#print axioms shortRadius
#print axioms boxBeats
#print axioms radius
#print axioms probe
#print axioms shortProbe
end ImageCheck
