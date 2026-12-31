import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace ApexShear

open Finset

/- A line through the support of an old exposed face, parametrized
   by the coefficient of the height price. Slopes are integral, and
   each active intercept is between -C and C. -/
structure Spectrum (f : ℝ → ℝ) (lo hi C : ℝ) : Prop where
  low : ∀ u, -C + lo*u ≤ f u
  high : ∀ u, -C + hi*u ≤ f u
  active : ∀ u, ∃ b m : ℝ, b ≤ C ∧ f u = b + m*u ∧
    (m = lo ∨ lo + 1 ≤ m) ∧ (m = hi ∨ m + 1 ≤ hi) ∧
    ∀ v, b + m*v ≤ f v

variable {f : ℝ → ℝ} {lo hi C : ℝ}

/-- Every line attaining far enough out has the extreme slope. -/
theorem far (hf : Spectrum f lo hi C) (u m : ℝ)
    (side : (u < -2*C ∧ m = lo) ∨ (2*C < u ∧ m = hi)) :
    ∀ v, f u + m*(v-u) ≤ f v := by
  obtain ⟨b, a, hb, hu, al, ah, minor⟩ := hf.active u
  have eq : a = m := by
    rcases side with ⟨left,rfl⟩ | ⟨right,rfl⟩
    · rcases al with eq|gap
      · exact eq
      · have nonneg : 0 ≤ C := by
          obtain ⟨b', a', hb', hu', _⟩ := hf.active 0
          linarith [hf.low 0]
        have neg : u < 0 := by linarith
        nlinarith [hf.low u, mul_le_mul_of_nonpos_right gap neg.le]
    · rcases ah with eq|gap
      · exact eq
      · have nonneg : 0 ≤ C := by
          obtain ⟨b', a', hb', hu', _⟩ := hf.active 0
          linarith [hf.high 0]
        have pos : 0 < u := by linarith
        nlinarith [hf.high u, mul_le_mul_of_nonneg_right gap pos.le]
  intro v
  rw [hu, eq]
  rw [eq] at minor
  linarith [minor v]

theorem two_values (hf : Spectrum f lo hi C) (u v m : ℝ)
    (side : (u < -2*C ∧ v < -2*C ∧ m = lo) ∨
      (2*C < u ∧ 2*C < v ∧ m = hi)) : f v - f u = m*(v-u) := by
  have h₁ := far hf u m (by rcases side with ⟨a,_,b⟩|⟨a,_,b⟩
                            · exact .inl ⟨a,b⟩
                            · exact .inr ⟨a,b⟩) v
  have h₂ := far hf v m (by rcases side with ⟨_,a,b⟩|⟨_,a,b⟩
                            · exact .inl ⟨a,b⟩
                            · exact .inr ⟨a,b⟩) u
  linarith

variable {I : Type*} [Fintype I]

/-- A signed linear combination of both copies and a free linear term.
    At this row the first copy is shifted by 2D and the other by zero. -/
theorem secant (old : I → ℝ → ℝ) (l h α β : I → ℝ) (D base height : ℝ)
    (hf : ∀ i, Spectrum (old i) (l i) (h i) C) (big : 4*C < D)
    (Y : ℝ → ℝ) (split : ∀ t, Y t = base + height*t +
      ∑ i, (α i * old i (t+2*D) + β i * old i t)) :
    Y (-D/2) - Y (-D) =
    (height + ∑ i, ((α i + β i) * l i) + ∑ i, α i * (h i - l i)) * (D/2) := by
  have c0 : ∀ i : I, 0 ≤ C := by
    intro i
    obtain ⟨b, a, hb, hu, _⟩ := (hf i).active 0
    linarith [(hf i).low 0]
  have term : ∀ i, (α i * old i (-D/2+2*D) + β i * old i (-D/2))
                - (α i * old i (-D+2*D) + β i * old i (-D)) =
              ((α i + β i)*l i + α i*(h i-l i)) * (D/2) := by
    intro i
    have hp := c0 i
    have a := two_values (hf i) (-D+2*D) (-D/2+2*D) (h i)
      (.inr ⟨by linarith, by linarith, rfl⟩)
    have b := two_values (hf i) (-D) (-D/2) (l i)
      (.inl ⟨by linarith, by linarith, rfl⟩)
    linear_combination α i * a + β i * b
  have sums := Finset.sum_congr (s₁ := (univ : Finset I)) rfl (fun i _ => term i)
  rw [Finset.sum_sub_distrib, ← Finset.sum_mul] at sums
  rw [split, split]
  simp only [Finset.sum_add_distrib] at sums ⊢
  linarith

/-- A single marked row. The jump can have either sign. -/
theorem row (u mid top slope jump D p slack : ℝ)
    (sec : mid-u = (slope+jump)*(D/2))
    (convex : 2*mid ≤ u+top)
    (atLow : p-D*slope ≤ u) (atTop : top ≤ slack+p) :
    D*jump ≤ slack := by
  linarith

/-- No positivity assumption on either signed copy, only on total width. -/
theorem average (μ slack plus minus : I → ℝ) (D W a b p : ℝ)
    (prob : ∀ i, 0 ≤ μ i)
    (rows : ∀ i, D*(plus i*a + minus i*b) ≤ slack i)
    (mass₁ : ∑ i, μ i * plus i = p) (mass₂ : ∑ i, μ i * minus i = p)
    (total : W = a + b) (frac : 1/4 ≤ p) (pos : 0 ≤ D) (width : 0 ≤ W) :
    D*W/4 ≤ ∑ i, μ i * slack i := by
  calc
    D*W/4 ≤ D*W*p := by nlinarith [mul_le_mul_of_nonneg_left frac (mul_nonneg pos width)]
    _ = D*((∑ i, μ i * plus i)*a + (∑ i, μ i * minus i)*b) := by
      rw [mass₁, mass₂, total]
      ring
    _ = ∑ i, μ i * (D*(plus i*a + minus i*b)) := by
      rw [Finset.sum_mul, Finset.sum_mul, ← Finset.sum_add_distrib, Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro i _
      ring
    _ ≤ _ := Finset.sum_le_sum (fun i _ => mul_le_mul_of_nonneg_left (rows i) (prob i))

theorem jump (l h α β : I → ℝ) (height : ℝ) :
    (height + ∑ i, (α i + β i) * h i) - (height + ∑ i, (α i + β i) * l i) =
    (∑ i, α i * (h i - l i)) + (∑ i, β i * (h i - l i)) := by
  rw [add_sub_add_left_eq_sub, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  ring

/-- Common numerator for the shifted height pair. -/
theorem input (a x y A : ℝ) (nonneg : 0 ≤ A) :
    a + max (A*x) (A*y) - A*y = a + A * max (x-y) 0 := by
  rcases le_total x y with h|h
  · rw [max_eq_right (mul_le_mul_of_nonneg_left h nonneg),
        max_eq_right (sub_nonpos.mpr h)]
    ring
  · rw [max_eq_left (mul_le_mul_of_nonneg_left h nonneg),
        max_eq_left (sub_nonneg.mpr h)]
    ring

theorem paired (x y f g : ℝ) :
    max (x + f + g) (y + g + f) = max x y + (f+g) := by
  rcases le_total x y with h|h
  · rw [max_eq_right h, max_eq_right (by linarith : x+f+g ≤ y+g+f)]
    ring
  · rw [max_eq_left h, max_eq_left (by linarith : y+g+f ≤ x+f+g)]
    ring

#print axioms far
#print axioms two_values
#print axioms secant
#print axioms row
#print axioms average
#print axioms jump
#print axioms input
#print axioms paired

end ApexShear
