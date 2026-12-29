import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Two certificates for the loss of labeled ties. The geometric dictionary
and the existence of an antipodal collision are inputs, not formalized here.
-/
namespace CommonHost
open Finset

variable {L I : Type*} [Fintype L] [Fintype I]

def price (obs : L → I → ℝ) (c : ℝ) (w : I → ℝ) (x : L) :=
  c + ∑ i, w i * obs x i

def mean (p f : L → ℝ) := ∑ x, p x * f x

structure Law (L : Type*) [Fintype L] where
  mass : L → ℝ
  pos : ∀ x, 0 ≤ mass x
  total : ∑ x, mass x = 1

private theorem price_mean (p : Law L) (obs : L → I → ℝ) (c : ℝ) (w : I → ℝ) :
    mean p.mass (price obs c w) =
    c + ∑ i, w i * mean p.mass (fun x => obs x i) := by
  unfold mean price
  simp only [mul_add, sum_add_distrib, ← sum_mul, p.total, one_mul, mul_sum]
  rw [sum_comm]
  congr 1
  exact sum_congr rfl fun i _ => sum_congr rfl fun x _ => by ring

theorem same_mean (p q : Law L) (obs : L → I → ℝ) (c : ℝ) (w : I → ℝ)
    (equal : ∀ i, mean p.mass (fun x => obs x i) = mean q.mass (fun x => obs x i)) :
    mean p.mass (price obs c w) = mean q.mass (price obs c w) := by
  rw [price_mean, price_mean]
  exact congrArg (c + ·) (sum_congr rfl fun i _ => by rw [equal i])

private theorem mean_lower (p : Law L) (f : L → ℝ) (a : ℝ)
    (h : ∀ x, 0 < p.mass x → a ≤ f x) : a ≤ mean p.mass f := by
  calc
    a = ∑ x, p.mass x * a := by rw [← sum_mul, p.total, one_mul]
    _ ≤ _ := by
      apply sum_le_sum
      intro x _
      rcases (p.pos x).eq_or_lt with he | hp
      · simp [← he]
      exact mul_le_mul_of_nonneg_left (h x hp) hp.le

private theorem mean_upper (p : Law L) (f : L → ℝ) (a : ℝ)
    (h : ∀ x, 0 < p.mass x → f x ≤ a) : mean p.mass f ≤ a := by
  calc
    _ ≤ ∑ x, p.mass x * a := by
      apply sum_le_sum
      intro x _
      rcases (p.pos x).eq_or_lt with he | hp
      · simp [← he]
      exact mul_le_mul_of_nonneg_left (h x hp) hp.le
    _ = a := by rw [← sum_mul, p.total, one_mul]

/-- Every positive-mass label on the opposite side must tie too. -/
theorem forced_ties (p q : Law L) (f : L → ℝ) (top : ℝ)
    (eq : mean p.mass f = mean q.mass f)
    (ub : ∀ x, f x ≤ top) (win : ∀ x, 0 < p.mass x → f x = top) :
    ∀ x, 0 < q.mass x → f x = top := by
  have lower := mean_lower p f top fun x h => (win x h).ge
  have upper := mean_upper q f top fun x _ => ub x
  have zero : ∑ x, q.mass x * (top - f x) = 0 := by
    simp only [mul_sub, sum_sub_distrib, ← sum_mul, q.total, one_mul]
    change top - mean q.mass f = 0
    linarith
  have nn : ∀ x ∈ univ, 0 ≤ q.mass x * (top - f x) :=
    fun x _ => mul_nonneg (q.pos x) (sub_nonneg.mpr (ub x))
  intro x hx
  have hz := (sum_eq_zero_iff_of_nonneg nn).mp zero x (mem_univ x)
  exact (sub_eq_zero.mp ((mul_eq_zero.mp hz).resolve_left hx.ne')).symm

/-- A balanced pair supported on target levels A and B costs half their gap. -/
theorem half_gap (p q : Law L) (f target : L → ℝ) (A B err : ℝ)
    (eq : mean p.mass f = mean q.mass f)
    (hi : ∀ x, 0 < p.mass x → target x = A)
    (lo : ∀ x, 0 < q.mass x → target x = B)
    (accuracy : ∀ x, |f x - target x| ≤ err) : A - B ≤ 2*err := by
  have lower := mean_lower p f (A-err) fun x h => by
    linarith [(abs_le.mp (accuracy x)).1, hi x h]
  have upper := mean_upper q f (B+err) fun x h => by
    linarith [(abs_le.mp (accuracy x)).2, lo x h]
  linarith

def offer (obs : L → I → ℝ) (c : ℝ) (w : I → ℝ) (g : L → ℝ) (x : L) :=
  price obs c w x + g x

/-- For a fixed auxiliary contribution g (possibly nonlinear), arbitrary
repricing of old coordinates leaves the gap on balanced laws unchanged. -/
theorem offer_gap (p q : Law L) (obs : L → I → ℝ) (c : ℝ) (w : I → ℝ) (g : L → ℝ)
    (equal : ∀ i, mean p.mass (fun x => obs x i) = mean q.mass (fun x => obs x i)) :
    mean p.mass (offer obs c w g) - mean q.mass (offer obs c w g) =
    mean p.mass g - mean q.mass g := by
  have split (l : Law L) : mean l.mass (offer obs c w g) =
      mean l.mass (price obs c w) + mean l.mass g := by
    simp only [mean, offer, mul_add, sum_add_distrib]
  rw [split p, split q, same_mean p q obs c w equal]
  ring

/-- If the two queries share a code, keeping all winners on both sides
forces all sampled opposite labels to win as well. -/
theorem reversed_ties (p q : Law L) (u v : L → ℝ) (a b : ℝ)
    (same : mean p.mass u - mean q.mass u = mean p.mass v - mean q.mass v)
    (hu : ∀ x, u x ≤ a) (hv : ∀ x, v x ≤ b)
    (win : ∀ x, 0 < p.mass x → u x = a)
    (rev : ∀ x, 0 < q.mass x → v x = b) :
    (∀ x, 0 < q.mass x → u x = a) ∧ (∀ x, 0 < p.mass x → v x = b) := by
  have pu := mean_lower p u a fun x h => (win x h).ge
  have qu := mean_upper q u a fun x _ => hu x
  have pv := mean_upper p v b fun x _ => hv x
  have qv := mean_lower q v b fun x h => (rev x h).ge
  exact ⟨forced_ties p q u a (by linarith) hu win,
    forced_ties q p v b (by linarith) hv rev⟩

/-- Two target directions with the maximizing and minimizing levels reversed. -/
theorem reversed_error (p q : Law L) (u v target : L → ℝ) (a b err : ℝ)
    (same : mean p.mass u - mean q.mass u = mean p.mass v - mean q.mass v)
    (hi : ∀ x, 0 < p.mass x → target x = a)
    (lo : ∀ x, 0 < q.mass x → target x = b)
    (hu : ∀ x, |u x - target x| ≤ err)
    (hv : ∀ x, |v x - (-target x)| ≤ err) : a - b ≤ 2*err := by
  have pu := mean_lower p u (a-err) fun x h => by
    linarith [(abs_le.mp (hu x)).1, hi x h]
  have qu := mean_upper q u (b+err) fun x h => by
    linarith [(abs_le.mp (hu x)).2, lo x h]
  have pv := mean_upper p v (-a+err) fun x h => by
    linarith [(abs_le.mp (hv x)).2, hi x h]
  have qv := mean_lower q v (-b-err) fun x h => by
    linarith [(abs_le.mp (hv x)).1, lo x h]
  linarith

/-- Pointwise upper bound for the affine replacement of an omitted product. -/
theorem quarter (x y : ℝ) (hx : x = 0 ∨ x = 1) (hy : y = 0 ∨ y = 1) :
    |x*y - ((x+y)/2 - 1/4)| = 1/4 := by
  rcases hx with rfl | rfl <;> rcases hy with rfl | rfl <;> norm_num

def clip (t : ℝ) := max (-1) (min 1 (2*t))

/-- Every positive-probability sign in the clipped marginal is an optimizer
for the ramp. At a saturated input the ramp still has unit magnitude. -/
theorem ramp (t s : ℝ) (low : -1 ≤ t) (high : t ≤ 1)
    (hs : s = 1 ∨ s = -1) (mass : 0 < 1 + s * clip t) :
    |2*t - clip t| ≤ 1 ∧ (2*t - clip t)*s = |2*t - clip t| ∧
    (t = 1 ∨ t = -1 → |2*t - clip t| = 1) := by
  unfold clip at *
  rcases le_total 1 (2*t) with h | h
  · rw [min_eq_left h, max_eq_right (by norm_num : (-1:ℝ) ≤ 1)] at mass ⊢
    rw [abs_of_nonneg (by linarith : 0 ≤ 2*t - 1)]
    rcases hs with rfl | rfl
    · exact ⟨by linarith, mul_one _, fun ht => by rcases ht with rfl | rfl <;> linarith⟩
    · linarith
  rw [min_eq_right h] at mass ⊢
  rcases le_total (-1) (2*t) with h' | h'
  · rw [max_eq_right h']
    refine ⟨by simp, by simp, ?_⟩
    rintro (rfl | rfl) <;> linarith
  rw [max_eq_left h'] at mass ⊢
  rw [abs_of_nonpos (by linarith : 2*t - (-1) ≤ 0)]
  rcases hs with rfl | rfl
  · linarith
  exact ⟨by linarith, by ring, fun ht => by rcases ht with rfl | rfl <;> linarith⟩

#print axioms same_mean
#print axioms forced_ties
#print axioms half_gap
#print axioms offer_gap
#print axioms reversed_ties
#print axioms reversed_error
#print axioms quarter
#print axioms ramp

end CommonHost
