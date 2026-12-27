import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! A converse for testing a visible word. X is a full word and Y its
erased view. The calculation only uses the two conditional means. -/
namespace Residual

variable {X Y : Type*} [Fintype X] [Fintype Y]

def score (p : X → Y → ℚ) (f g : X → ℚ) (d : Y → ℚ) : ℚ :=
  ∑ x, ∑ y, p x y * (24 * d y * f x - 32 * d y * g x)

def loss (p : X → Y → ℚ) (f g : X → ℚ) (r d : Y → ℚ) : ℚ :=
  ∑ x, ∑ y, p x y * (2 * f x + 4 * r y - 8 * g x + 1 - 2 * d y)^2

lemma scalar (f r g d : ℚ) (hf : f * f = f) (hd : d * d = d) :
    24*d*f - 32*d*g + (2*f + 4*r - 8*g + 1 - 2*d)^2 =
      1 + (f-r)*(8-16*r+16*d) + (r-g)*(16+32*f-64*g) := by
  linarith only [hf, hd]

/-- Exact slack for a single label, with no constraint on the joint law
besides normalization and the indicated conditional mean equations. -/
theorem identity (p : X → Y → ℚ) (f g : X → ℚ) (r d : Y → ℚ)
    (mass : ∑ x, ∑ y, p x y = 1)
    (hf : ∀ x, f x * f x = f x) (hd : ∀ y, d y * d y = d y)
    (view : ∀ y, ∑ x, p x y * (f x - r y) = 0)
    (word : ∀ x, ∑ y, p x y * (r y - g x) = 0) :
    score p f g d + loss p f g r d = 1 := by
  have left : ∑ x, ∑ y, (p x y * (f x - r y)) * (8 - 16*r y + 16*d y) = 0 := by
    rw [Finset.sum_comm]
    simp_rw [← Finset.sum_mul, view]
    simp
  have right : ∑ x, ∑ y, (p x y * (r y - g x)) * (16 + 32*f x - 64*g x) = 0 := by
    simp_rw [← Finset.sum_mul, word]
    simp
  calc
    _ = (∑ x, ∑ y, p x y) +
        (∑ x, ∑ y, (p x y * (f x - r y)) * (8 - 16*r y + 16*d y)) +
        (∑ x, ∑ y, (p x y * (r y - g x)) * (16 + 32*f x - 64*g x)) := by
        unfold score loss
        simp_rw [← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun y _ => ?_
        rw [← mul_add, scalar _ _ _ _ (hf x) (hd y)]
        ring
    _ = 1 := by rw [mass, left, right]; norm_num

/-- A fixed seed with M available labels. Empty and unused cells are allowed.
No product assumption is needed. -/
theorem capacity {M : Type*} [Fintype M] (p : X → Y → ℚ)
    (f g : M → X → ℚ) (r d : M → Y → ℚ)
    (nonneg : ∀ x y, 0 ≤ p x y) (mass : ∑ x, ∑ y, p x y = 1)
    (hf : ∀ m x, f m x * f m x = f m x) (hd : ∀ m y, d m y * d m y = d m y)
    (view : ∀ m y, ∑ x, p x y * (f m x - r m y) = 0)
    (word : ∀ m x, ∑ y, p x y * (r m y - g m x) = 0) :
    (∑ m, score p (f m) (g m) (d m)) ≤ (Fintype.card M : ℚ) := by
  calc
    _ ≤ ∑ _m : M, (1 : ℚ) := by
      refine Finset.sum_le_sum fun m _ => ?_
      have pos : 0 ≤ loss p (f m) (g m) (r m) (d m) :=
        Finset.sum_nonneg fun x _ => Finset.sum_nonneg fun y _ =>
          mul_nonneg (nonneg x y) (sq_nonneg _)
      linarith only [pos, identity p (f m) (g m) (r m) (d m) mass
        (hf m) (hd m) (view m) (word m)]
    _ = _ := by simp

/-- One fresh symbol, with the original view erasing an independent index.
The replacement can land in the erasure or reproduce the old symbol. -/
theorem strictGap (a b : ℚ) (yes : 2/3 ≤ a)
    (refresh : b ≤ 1/3 + 2/3 * (1/128 + (127/128)*(1/128))) :
    5 + 1/768 ≤ 24*a - 32*b := by
  linarith only [yes, refresh]

/-- Conditional centering on a slice. Zero mass needs no division. -/
lemma center {A : Type*} [Fintype A] (w μ f : A → ℚ)
    (cond : ∀ a, w a = (∑ b, w b) * μ a) :
    ∑ a, w a * (f a - ∑ b, μ b * f b) = 0 := by
  simp_rw [mul_sub]
  rw [Finset.sum_sub_distrib, ← Finset.sum_mul, sub_eq_zero, Finset.mul_sum]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [← mul_assoc, ← cond a]

variable {M : Type*} [Fintype M] [DecidableEq M]

def original (p : X → Y → ℚ) (code : X → M) (d : M → Y → ℚ) :=
  ∑ x, ∑ y, p x y * d (code x) y

def refreshed (p next : X → Y → ℚ) (draw : Y → X → ℚ)
    (code : X → M) (d : M → Y → ℚ) :=
  ∑ x, ∑ y, p x y * ∑ v, next x v * ∑ z, draw v z * d (code z) y

/-- Given (x,y), use a new conditionally independent view v of x to
redraw z. The decoder still sees y. Bound the two actual acceptance
rates for every fixed encoder and binary decoder. -/
theorem fixedSeed (p next : X → Y → ℚ) (draw : Y → X → ℚ)
    (code : X → M) (d : M → Y → ℚ)
    (nonneg : ∀ x y, 0 ≤ p x y) (mass : ∑ x, ∑ y, p x y = 1)
    (givenX : ∀ x y, p x y = (∑ v, p x v) * next x y)
    (givenY : ∀ y x, p x y = (∑ z, p z y) * draw y x)
    (hd : ∀ m y, d m y * d m y = d m y) :
    24 * original p code d - 32 * refreshed p next draw code d ≤
      (Fintype.card M : ℚ) := by
  let f (m : M) (x : X) : ℚ := if code x = m then 1 else 0
  let r (m : M) (y : Y) := ∑ x, draw y x * f m x
  let g (m : M) (x : X) := ∑ y, next x y * r m y
  have bin : ∀ m x, f m x * f m x = f m x := by
    intro m x
    dsimp [f]
    split <;> norm_num
  have bound := capacity p f g r d nonneg mass bin hd
    (fun m y => center (fun x => p x y) (draw y) (f m) (givenY y))
    (fun m x => center (p x) (next x) (r m) (givenX x))
  have actual (x : X) (y : Y) : ∑ m, d m y * f m x = d (code x) y := by
    simp [f]
  have fresh (x : X) (y : Y) :
      ∑ m, d m y * g m x = ∑ v, next x v * ∑ z, draw v z * d (code z) y := by
    dsimp [g, r]
    simp_rw [Finset.mul_sum]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun v _ => ?_
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun z _ => ?_
    rw [← actual z y, Finset.mul_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl fun m _ => ?_
    ring
  apply le_trans (le_of_eq _) bound
  unfold original refreshed score
  rw [Finset.sum_comm (f := fun m x => ∑ y, p x y * (24 * d m y * f m x - 32 * d m y * g m x))]
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun x _ => ?_
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib, Finset.sum_comm (s := (Finset.univ : Finset M))]
  refine Finset.sum_congr rfl fun y _ => ?_
  rw [← actual x y, ← fresh x y]
  simp only [Finset.mul_sum, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun m _ => ?_
  ring

#print axioms fixedSeed
#print axioms identity
#print axioms capacity
#print axioms strictGap
end Residual
