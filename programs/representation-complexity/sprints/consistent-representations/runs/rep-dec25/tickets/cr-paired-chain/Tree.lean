import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local deductions for the two alternatives on an arbitrary layout. -/
namespace TreeTest

/-- The abstract two-block continuation step. The two "extend"
hypotheses apply only to the separately quadratic defect under test. -/
theorem extendTwo {A B : Type} (R U : A → Prop) (S W : B → Prop)
    (D : A → B → ℝ)
    (first : ∀ y, (∀ x, R x → D x y = 0) → ∀ x, U x → D x y = 0)
    (second : ∀ x, (∀ y, S y → D x y = 0) → ∀ y, W y → D x y = 0)
    (reachable : ∀ x y, R x → S y → D x y = 0) :
    ∀ x y, U x → W y → D x y = 0 := by
  intro x y hx hy
  apply second x _ y hy
  intro b hb
  exact first b (fun a ha => reachable a b ha hb) x hx

/-- A long monotone subsequence with few output coordinates. -/
theorem many (s h m : ℝ) (large : 10 + 6*m ≤ s)
    (test : s ≤ 8*h + 3*m + 5) : s ≤ 16*h := by linarith

/-- Charging all missing children to paths from minimal large nodes
forces enough incomparable subtrees. -/
theorem count (n p H a b : ℝ) (ha : 0 < a) (hp : 0 < p) (hh : 0 ≤ H)
    (cap : n ≤ b*(H+2)*a) (cut : 4*p*(H+1)*a ≤ n) : 2*p ≤ b := by
  have h1 : 2*p*(H+2)*a ≤ 4*p*(H+1)*a := by
    nlinarith [mul_nonneg (mul_nonneg hp.le hh) ha.le]
  have h2 : 0 < H+2 := by linarith
  exact le_of_mul_le_mul_right (le_of_mul_le_mul_right (h1.trans (cut.trans cap)) ha) h2

/-- After taking the earliest quota each remaining group lost at
most a quota. -/
theorem quota (p b n lost : ℕ) (start : (p+1)*b ≤ n)
    (earliest : lost ≤ b) : p*b ≤ n - lost := by
  rw [Nat.add_mul, Nat.one_mul] at start
  omega

/-- Iterating the logarithmic shrink estimate through six levels. -/
theorem six (u a b c d e f g : ℝ) (hu : 0 ≤ u)
    (ab : b ≤ u*a) (bc : c ≤ u*b) (cd : d ≤ u*c) (de : e ≤ u*d)
    (ef : f ≤ u*e) (fg : g ≤ u*f) : g ≤ u^6*a := by
  have h1 := bc.trans (mul_le_mul_of_nonneg_left ab hu)
  have h2 := cd.trans (mul_le_mul_of_nonneg_left h1 hu)
  have h3 := de.trans (mul_le_mul_of_nonneg_left h2 hu)
  have h4 := ef.trans (mul_le_mul_of_nonneg_left h3 hu)
  exact (fg.trans (mul_le_mul_of_nonneg_left h4 hu)).trans_eq (by ring)

#print axioms extendTwo
#print axioms many
#print axioms count
#print axioms quota
#print axioms six
end TreeTest
