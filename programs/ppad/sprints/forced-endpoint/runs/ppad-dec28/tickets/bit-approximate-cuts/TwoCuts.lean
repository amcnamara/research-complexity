import Overlap
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/- A representative pair is a row bit and a column bit in the same
   copy group. A mask gives the two proposed sides of a physical bit. -/
namespace TwoCuts
open Finset Matrix

abbrev Mask := Bool × Bool

def opposite (u v : Mask) : Prop := u.1 ≠ v.1 ∧ u.2 ≠ v.2

theorem common (a b c : Mask) (ab : a.1 ≠ b.1) (ac : a.2 ≠ c.2) :
    opposite a b ∨ opposite a c ∨ opposite b c := by
  by_cases h : a.2 = b.2
  · by_cases g : a.1 = c.1
    · exact Or.inr (Or.inr ⟨by rw [← g]; exact Ne.symm ab, by rw [← h]; exact ac⟩)
    · exact Or.inr (Or.inl ⟨g, ac⟩)
  · exact Or.inl ⟨ab, h⟩

/-- Singles a,b, agreeing pairs c and opposing pairs d, after orienting
    the two cuts so that c is the larger class. -/
theorem majority (a b c d : ℕ) (hd : d ≤ c) :
    (a+c+d+1)/2 ≤ a+c ∧ (b+c+d+1)/2 ≤ b+c := by omega

/-- Keep x opposing pairs in the first direction and y in the other. -/
theorem allocate (a b c d i j : ℕ) (hd : d ≤ c)
    (budget : i+j ≤ min (a+c+d) (b+c+d)) :
    ∃ x y : ℕ, x+y ≤ d ∧ i+y ≤ a+c+x ∧ j+x ≤ b+c+y := by
  exact ⟨i - (a+c), j - (b+c), by omega, by omega, by omega⟩

section Moment
variable {E : Type} [Fintype E]

def hits (f : E → Bool) := ∑ i, (f i).toNat

variable [DecidableEq E]

lemma powerSum (z : ℝ) :
    (∑ f : E → Bool, z ^ hits f) = (1+z)^Fintype.card E := by
  let g (_ : E) (x : Bool) := z ^ x.toNat
  calc
    _ = ∑ f : E → Bool, ∏ i, g i (f i) := by
      simp only [hits, g, prod_pow_eq_pow_sum]
    _ = ∏ i, ∑ x, g i x := (Fintype.prod_sum g).symm
    _ = _ := by simp [g, Fintype.sum_bool, add_comm]

lemma parity (z : ℝ) (hz : z^2 = 1/2) (n : ℕ) :
    (1/2 : ℝ)^((n+1)/2) = ((1+z)/2)*z^n + ((1-z)/2)*(-z)^n := by
  induction n using Nat.twoStepInduction with
  | zero => norm_num; ring
  | one => norm_num; nlinarith
  | more n ih _ =>
    rw [show (n+2+1)/2 = (n+1)/2+1 by omega, pow_succ, ih,
      pow_add z, pow_add (-z), neg_sq, hz]
    ring

/-- The exact expectation for a fair selector on every matching edge.
    The exponent is rounded up to the next whole bit. -/
theorem moment (z : ℝ) (hz : z^2 = 1/2) :
    (∑ f : E → Bool, (1/2 : ℝ)^((hits f+1)/2)) =
      2^Fintype.card E *
        (((1+z)/2)^(Fintype.card E+1) + ((1-z)/2)^(Fintype.card E+1)) := by
  simp only [parity z hz, sum_add_distrib, ← mul_sum, powerSum]
  rw [show (1:ℝ) + -z = 1-z by ring, mul_add, pow_succ, pow_succ]
  have fact (a : ℝ) : (2:ℝ)^Fintype.card E * ((a/2)^Fintype.card E * (a/2)) =
      a/2 * a^Fintype.card E := by
    rw [← mul_assoc, ← mul_pow, show 2*(a/2) = a by ring, mul_comm]
  rw [fact, fact]

end Moment

#print axioms common
#print axioms majority
#print axioms allocate
#print axioms moment

/-- Unnormalized matrices after pinning the flags and selectors. The
    exceptional bin can be a one-by-one matrix. The rank hypothesis is
    supplied by applying a single factorization to both summands. -/
theorem aggregate {Y : Type} [Fintype Y] (n : Y → ℕ)
    (M : ∀ y, Matrix (Fin (n y)) (Fin (n y)) ℝ)
    (t : ∀ y, Fin (n y) → ℝ) (u b w₁ w₂ : Y → ℝ) (η cost r₁ r₂ : ℝ)
    (h₁ : 0 ≤ r₁) (h₂ : 0 ≤ r₂) (hu : ∀ y, 0 ≤ u y)
    (ht : ∀ y i, 0 ≤ t y i) (hs : ∀ y i, t y i ≤ u y)
    (ha : ∀ y i, t y i ≤ |M y i i|)
    (norm : (∑ y, ∑ i, Overlap.colMass (M y) i) = 1)
    (price : ∀ y, u y * (M y).rank ≤ b y + w₁ y * r₁ + w₂ y * r₂)
    (hb : ∑ y, b y ≤ η) (hw₁ : ∑ y, w₁ y ≤ cost) (hw₂ : ∑ y, w₂ y ≤ cost) :
    (∑ y, ∑ i, t y i)^2 ≤ η + cost * (r₁+r₂) := by
  let m y := ∑ i, Overlap.colMass (M y) i
  let a y := u y * ((M y).rank : ℝ)
  have hm (y) : 0 ≤ m y := sum_nonneg fun i _ => Overlap.massNonneg (M y) i
  have hp (y) : 0 ≤ a y := mul_nonneg (hu y) (Nat.cast_nonneg _)
  have h := Overlap.combine (fun y => ∑ i, t y i) m a hm hp
    (fun y => Overlap.overlap (M y) (u y) (hu y) (t y) (ht y) (hs y) (ha y))
  have hm1 : (∑ y, m y) = 1 := norm
  rw [hm1, one_mul] at h
  refine h.trans ((sum_le_sum fun y _ => price y).trans ?_)
  rw [sum_add_distrib, sum_add_distrib, ← sum_mul, ← sum_mul, mul_add, ← add_assoc]
  exact add_le_add (add_le_add hb (mul_le_mul_of_nonneg_right hw₁ h₁))
    (mul_le_mul_of_nonneg_right hw₂ h₂)

#print axioms aggregate
end TwoCuts
