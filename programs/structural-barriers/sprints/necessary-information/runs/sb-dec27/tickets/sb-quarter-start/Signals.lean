import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Timing and counting lemmas. Tape simulation and the supplied exact
   reader's positive-word structure are external hypotheses. -/
namespace QuarterStart

/-- In a blue run d,e,f are the changes in the three observed zero counts.
    The first rate is variable and the other two equal L. -/
def lengthChange (first L d e f : ℤ) : ℤ :=
  first * d + L * e + L * f

/-- Two successful interpretations force the real delimiters.
    Once the first hit is correct, exact source acceptance pins the mate. -/
theorem rigid {i j L d e f : ℤ} (different : i ≠ j) (pos : 0 < L)
    (u : lengthChange i L d e f = 0)
    (v : lengthChange j L d e f = 0)
    (mate : d = 0 → L * e = 0) :
    d = 0 ∧ e = 0 ∧ f = 0 := by
  unfold lengthChange at u v
  have h : (i-j)*d = 0 := by
    rw [sub_mul]
    linarith
  have hd := (mul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr different)
  have he := (mul_eq_zero.mp (mate hd)).resolve_left (ne_of_gt pos)
  rw [hd, he] at u
  have hf : L * f = 0 := by simpa using u
  exact ⟨hd, he, (mul_eq_zero.mp hf).resolve_left (ne_of_gt pos)⟩

/-- A fixed-slope suffix permits one delay from the earlier address,
    a small offset, and the rate. The actual late address cancels. -/
theorem delays (L p r shift early middle last : ℤ)
    (p0 p1 r1 r2 : ℤ)
    (pdiv : p = L * p0 + p1) (rdiv : r = L * r1 + r2) :
    L * (middle + r1 + shift) - (r - p - 1) =
      L * (middle + shift + p0) + p1 + 1 - r2 ∧
    L * (last - r1 - shift) - (early - r - 1) =
      L * (last - shift) - early + r2 + 1 := by
  rw [pdiv, rdiv]
  constructor <;> ring

/-- Pointwise disjointness suffices for arbitrary uniform finite support. -/
theorem atMostOne {n : ℕ} (wrong : Finset (Fin n))
    (pair : ∀ i ∈ wrong, ∀ j ∈ wrong, i ≠ j → False) :
    wrong.card ≤ 1 := by
  by_contra h
  obtain ⟨i, hi, j, hj, ne⟩ := Finset.one_lt_card.mp (by omega : 1 < wrong.card)
  exact pair i hi j hj ne

/-- A single observation cannot separate all three required labels
    if it confuses the positive with one of the two negatives. -/
def loss (b t : Bool) : ℝ := if b = t then 0 else 1

theorem threeWords (a b c : Bool) (collapse : a = b ∨ a = c) :
    1 ≤ loss a true + loss b false + loss c false := by
  cases a <;> cases b <;> cases c <;> simp_all [loss]

theorem mixture {ι : Type*} (s : Finset ι) (w A B C : ι → ℝ)
    (nonneg : ∀ i ∈ s, 0 ≤ w i) (mass : ∑ i ∈ s, w i = 1)
    (err : ∀ i ∈ s, 1 ≤ A i + B i + C i)
    (eps : ℝ) (ha : ∑ i ∈ s, w i * A i ≤ eps)
    (hb : ∑ i ∈ s, w i * B i ≤ eps)
    (hc : ∑ i ∈ s, w i * C i ≤ eps) : 1 ≤ 3 * eps := by
  have h : (∑ i ∈ s, w i) ≤ ∑ i ∈ s, w i * (A i + B i + C i) :=
    Finset.sum_le_sum fun i hi => le_mul_of_one_le_right (nonneg i hi) (err i hi)
  simp only [mass, mul_add, Finset.sum_add_distrib] at h
  linarith

#print axioms rigid
#print axioms delays
#print axioms atMostOne
#print axioms threeWords
#print axioms mixture
end QuarterStart
