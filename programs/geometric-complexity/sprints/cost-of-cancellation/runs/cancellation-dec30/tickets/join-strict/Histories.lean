import Strict
import Mathlib.Data.Fintype.Basic

/-! Single sign substitutions and propagation through a saturated level.
A history is a word of prefix signs and one available last sign. -/

open StrictWork
namespace Saturated

variable {V W : Type} [AddCommGroup V] [Module ℝ V] [AddCommGroup W] [Module ℝ W]

/-- Flipping only this step changes a common substituted linear suffix
by a multiple of this test on the substituted linear prefix. -/
theorem flip (p : Step V) (U : W →ₗ[ℝ] V) (L : V →ₗ[ℝ] ℝ) (x : W) :
    L (p.lin (U x) + p.test (U x) • p.wire) - L (p.lin (U x)) =
    L p.wire * p.test (U x) := by
  simp [mul_comm]

/-- Opposite contact orientations at neighboring words contradict
the existence of both signs of the earlier flipped test. -/
theorem polarity {X : Type} (K : X → Prop) (p q z : X → ℝ) (e : X)
    (p₀ : p e = 1) (q₀ : q e = 1)
    (hp : ∀ x, K x → p x ≤ 0) (hq : ∀ x, K x → q x ≤ 0)
    (neg : ∃ x, K x ∧ z x < 0) (pos : ∃ x, K x ∧ 0 < z x)
    {a b c : ℝ} (ha : 0 < a) (hb : b < 0)
    (h : ∀ x, a * p x - b * q x = c * z x) : False := by
  have le (x) (hx : K x) : c * z x ≤ 0 := by
    rw [← h x]
    exact sub_nonpos.mpr ((mul_nonpos_of_nonneg_of_nonpos ha.le (hp x hx)).trans
      (mul_nonneg_of_nonpos_of_nonpos hb.le (hq x hx)))
  rcases lt_trichotomy c 0 with lt | eq | gt
  · obtain ⟨x,hx,hz⟩ := neg
    exact (not_lt.mpr (le x hx)) (mul_pos_of_neg_of_neg lt hz)
  · have at_e := h e
    rw [p₀,q₀,eq] at at_e
    linarith
  · obtain ⟨x,hx,hz⟩ := pos
    exact (not_lt.mpr (le x hx)) (mul_pos gt hz)

variable {ι : Type} [Fintype ι]

def Near (x y : ι → Bool) : Prop := ∃ i, ∀ j, j ≠ i → x j = y j

/-- A value agrees on the whole cube as soon as it agrees along flips. -/
theorem cube {α : Type} (F : (ι → Bool) → α)
    (step : ∀ x y, Near x y → F x = F y) (x y : ι → Bool) : F x = F y := by
  classical
  let w (s : Finset ι) (i : ι) := if i ∈ s then y i else x i
  have all (s : Finset ι) : F x = F (w s) := by
    induction s using Finset.induction_on with
    | empty => simp [w]
    | @insert a s _ ih =>
      refine ih.trans (step _ _ ⟨a, ?_⟩)
      intro j hj
      simp [w,hj]
  simpa [w] using all Finset.univ

/-- Last signs may be unavailable. Adjacent prefixes must have at
least one available sign in common. This includes the empty prefix. -/
theorem connected {α : Type} (A : (ι → Bool) → Bool → Prop)
    (F : (ι → Bool) → Bool → α)
    (nonempty : ∀ x, ∃ b, A x b)
    (overlap : ∀ x y, Near x y → ∃ b, A x b ∧ A y b)
    (vertical : ∀ x b c, A x b → A x c → F x b = F x c)
    (horizontal : ∀ x y b, Near x y → A x b → A y b → F x b = F y b)
    {x y : ι → Bool} {s t : Bool} (hx : A x s) (hy : A y t) :
    F x s = F y t := by
  choose f hf using nonempty
  have same : ∀ u v, Near u v → F u (f u) = F v (f v) := by
    intro u v n
    obtain ⟨b, h, h'⟩ := overlap u v n
    exact (vertical _ _ _ (hf u) h).trans
      ((horizontal u v b n h h').trans (vertical _ _ _ h' (hf v)))
  exact (vertical _ _ _ hx (hf x)).trans
    ((cube (fun u => F u (f u)) same x y).trans (vertical _ _ _ (hf y) hy))

/-- Both readings change by multiples of one strict flipped test.
Local proportionality must have the same coefficient on both words. -/
theorem same_ratio {X : Type} (B B' z : X → ℝ) (u v : X)
    (zero : B' u = 0) (strict_at : z u ≠ 0) (nz : B' v ≠ 0)
    {a b c d : ℝ} (h : ∀ x, B x - B' x = a * z x)
    (g : ∀ x, c * B x - d * B' x = b * z x) : c = d := by
  have m : b = c * a := by
    apply mul_right_cancel₀ strict_at
    rw [← g, mul_assoc, ← h, zero, mul_zero, sub_zero, sub_zero]
  have t : c * B' v = d * B' v := by
    have r := g v
    rw [m, mul_assoc, ← h, mul_sub] at r
    linarith
  exact mul_right_cancel₀ nz t

#print axioms flip
#print axioms polarity
#print axioms connected
#print axioms same_ratio
end Saturated
