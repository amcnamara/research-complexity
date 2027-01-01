import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Algebra at one surviving face.  Mask incidence and the probabilistic
   selection of labels are outside these statements. -/
namespace MixedFaces
open Finset

/-- Compare two fillers in the presence of the pin and a further bit. -/
theorem swap (base x y u v : ℝ)
    (old : base + x - y = 0) (new : base + u - v = 0) :
    u - v = x - y := by linarith

/-- An additive table on pairs contributes only single coefficients at
    one cardinality. Oriented entries are summed twice. -/
theorem absorb {ι : Type} [DecidableEq ι] (C : Finset ι) (a : ι → ℝ) :
    (∑ i ∈ C, ∑ j ∈ C, (a i + a j)) - (∑ i ∈ C, (a i + a i)) =
    2 * ((C.card : ℝ) - 1) * ∑ i ∈ C, a i := by
  simp only [sum_add_distrib, sum_const, nsmul_eq_mul, ← mul_sum]
  ring

theorem half (ab ac bc ad bd : ℝ) (cross : ac - bc = ad - bd) :
    (ab+ac-bc)/2 = (ab+ad-bd)/2 := by linarith

/-- Copy plus the opposite literal form a second complementary pair.
    The column may be either member by the diagonal convention. -/
theorem copy (c a b ab l u v x : ℝ)
    (pair : c-a-b+ab = 0) (pin : a+b=c)
    (inserted : u+v=l) (original : x+v=l) :
    ab=0 ∧ u=x := by constructor <;> linarith

theorem complement (c a b prod : ℝ) :
    c - a - (b-prod) = (c-b) - (a-prod) := by ring

/-- Consequence of a fixed common winner in every child, before
    maximizing over the weights. Zero coefficients are allowed. -/
theorem weighted {ι : Type} (I : Finset ι) (w u v : ι → ℝ) (offset : ℝ)
    (hw : ∀ i ∈ I, 0 ≤ w i) (h : ∀ i ∈ I, u i ≤ v i) :
    offset + ∑ i ∈ I, w i * u i ≤ offset + ∑ i ∈ I, w i * v i :=
  add_le_add_left (sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (h i hi) (hw i hi)) _

theorem step (base later scale loss eps : ℝ) (hbase : base=0)
    (hlater : later=scale*loss) :
    (1-eps)*base + eps*later = (eps*scale)*loss := by
  rw [hbase, hlater]
  ring

theorem offset_bound (eta gamma d q p : ℝ) (hd : 0 < d)
    (hg : 8 * gamma^2 < eta)
    (hq : q^2 = gamma^2 * d) (hpos : 0 < q)
    (hp : d ≤ 2*q*p) : 2*q < eta*p/2 := by
  apply lt_of_mul_lt_mul_left _ hpos.le
  have he : 0 < eta := lt_of_le_of_lt (by nlinarith [sq_nonneg gamma]) hg
  nlinarith [mul_lt_mul_of_pos_right hg hd, mul_le_mul_of_nonneg_left hp he.le]

#print axioms swap
#print axioms absorb
#print axioms half
#print axioms copy
#print axioms complement
#print axioms weighted
#print axioms step
#print axioms offset_bound
end MixedFaces
