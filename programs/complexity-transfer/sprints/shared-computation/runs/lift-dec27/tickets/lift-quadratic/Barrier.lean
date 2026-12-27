import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Two parts of the adaptive-coordinate obstruction.
The concrete block inequality holds even if a column with two equal constants
is admitted at cost one. The score bounds below take the probability estimates
for the retained rigid events as hypotheses. -/
namespace AdaptiveMasks

abbrev Table := Bool × Bool

def decode (x : Bool) (b : Table) : Bool :=
  if b.1 then b.2 else xor x b.2

def oddPair (x y : Bool) : ℕ := if x = y then 0 else 1

def defect (b c : Table) : ℕ :=
  if b.1 || c.1 then 1 else oddPair b.2 c.2

theorem block (x y : Bool) (b c : Table) :
    oddPair (decode x b) (decode y c) ≤ oddPair x y + defect b c := by
  obtain ⟨i, a⟩ := b
  obtain ⟨j, d⟩ := c
  cases i <;> cases a <;> cases j <;> cases d <;> cases x <;> cases y <;> decide

/-- If the other decoded blocks already use all the budget, the deleted
bit has to match its mate in any legal representation of that tail. -/
theorem forced {ι : Type*} (s : Finset ι) (X Y : ι → Bool) (B C : ι → Table)
    (x y : Bool) (b c : Table) {K J : ℕ}
    (rows : (∑ i ∈ s, oddPair (X i) (Y i)) + oddPair x y ≤ K)
    (cols : (∑ i ∈ s, defect (B i) (C i)) + defect b c ≤ J)
    (sat : (∑ i ∈ s, oddPair (decode (X i) (B i)) (decode (Y i) (C i))) = K + J) :
    decode x b = decode y c := by
  have h := Finset.sum_le_sum (s := s) (fun i _ ↦ block (X i) (Y i) (B i) (C i))
  rw [Finset.sum_add_distrib, sat] at h
  by_contra bad
  have more := block x y b c
  rw [oddPair, if_neg bad] at more
  omega

def mass (r x y : ℝ) := (1-r+2*r*x) * (1-r+2*r*y)

theorem fixed {r x y : ℝ} (hr : 0 ≤ r) (hr' : r ≤ 1)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (incompatible : x+y ≤ 1) :
    mass r x y ≤ 1 := by
  have low : 0 ≤ 1-r+r*(x+y) :=
    add_nonneg (sub_nonneg.mpr hr') (mul_nonneg hr (add_nonneg hx hy))
  have high : 1-r+r*(x+y) ≤ 1 := by
    linarith only [mul_le_mul_of_nonneg_left incompatible hr]
  unfold mass
  linarith only [sq_nonneg (r*(x-y)), mul_le_mul_of_nonneg_right high low, high]

/-- Use the squared covariance estimate with reciprocal squared correlation
bound 1+d and joint probability zero. Includes events of probability zero. -/
theorem free {r d x y : ℝ} (hr : 0 ≤ r) (hr' : r ≤ 1)
    (hd : 0 ≤ d) (hx : 0 ≤ x) (hx' : x ≤ 1) (hy : 0 ≤ y) (hy' : y ≤ 1)
    (corr : (1+d)*(x*y)^2 ≤ x*(1-x)*y*(1-y)) :
    mass r x y ≤ 1-r^2 + max 0 (r^2-r*(1-r)*d/2) := by
  have xy := mul_nonneg hx hy
  have gap : d*(x*y) ≤ 1-x-y := by
    rcases xy.eq_or_lt with h|h
    · rcases mul_eq_zero.mp h.symm with e|e
      · simp [e, hy']
      · simp [e, hx']
    apply le_of_mul_le_mul_right _ h
    linarith only [corr]
  have small : x+y ≤ 1 := by linarith only [gap, mul_nonneg hd xy]
  have quart : x*y ≤ 1/4 := by
    linarith only [sq_nonneg (x-y), mul_le_mul_of_nonneg_right small (add_nonneg hx hy), small]
  let m := max 0 (r^2-r*(1-r)*d/2)
  have pos : 0 ≤ m := le_max_left _ _
  have bound : r^2-r*(1-r)*d/2 ≤ m := le_max_right _ _
  have gain := mul_le_mul_of_nonneg_right bound xy
  have cost := mul_le_mul_of_nonneg_left gap (mul_nonneg hr (sub_nonneg.mpr hr'))
  unfold mass
  linarith only [gain, cost, mul_le_mul_of_nonneg_left quart pos]

#print axioms forced
#print axioms fixed
#print axioms free

end AdaptiveMasks
