import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Ever
open Finset

-- c, f, and g are one shared dictionary and two families of column
-- vectors. A can contain an arbitrary continuum of rows.
variable {I A V E X : Type} [Fintype I]

theorem reuse (c : A → I → ℝ) (f : V → I → ℝ) (g : X → E → I → ℝ)
    (m : A → X → ℝ) (t : A → V → ℝ) (u : A → E → ℝ)
    (e : V → E) (zero : X → Prop) [DecidablePred zero]
    (L ε : ℝ) (hL : 1 ≤ L) (he : 0 ≤ ε) (big : 1 ≤ ε*L)
    (hf : ∀ v i, 0 ≤ f v i) (hg : ∀ x j i, 0 ≤ g x j i)
    (ht : ∀ a v, ∑ i, c a i * f v i = t a v)
    (hs : ∀ a x j, ∑ i, c a i * g x j i = m a x + u a j)
    (hm : ∀ a x, 0 ≤ m a x) (hz : ∀ a x, zero x → m a x = 0)
    (hu : ∀ a v, 0 ≤ u a (e v)) (dom : ∀ a v, u a (e v) ≤ t a v) :
    ∃ p : X → V → I → ℝ, (∀ x v i, 0 ≤ p x v i) ∧
      ∀ a x v, let Y := ∑ i, c a i * p x v i
               let S := m a x + L*t a v
               (1-ε)*S ≤ Y ∧ Y ≤ S ∧
                 (zero x ∨ u a (e v) = t a v → Y = S) := by
  let p := fun x v i => if zero x then L*f v i
    else (L-1)*f v i + g x (e v) i
  have pos : 0 ≤ L := le_trans zero_le_one hL
  refine ⟨p, ?_, ?_⟩
  · intro x v i
    by_cases h : zero x
    · simpa only [p, if_pos h] using mul_nonneg pos (hf v i)
    · simpa only [p, if_neg h] using add_nonneg
        (mul_nonneg (sub_nonneg.mpr hL) (hf v i)) (hg x (e v) i)
  intro a x v
  dsimp only
  have tt := (hu a v).trans (dom a v)
  have rescale (s : ℝ) : ∑ i, c a i * (s*f v i) = s*t a v := by
    rw [← ht a v, mul_sum]
    exact sum_congr rfl fun i _ => by ring
  by_cases h : zero x
  · simp only [p, if_pos h, rescale, hz a x h, zero_add]
    refine ⟨?_, le_rfl, fun _ => trivial⟩
    linarith [mul_nonneg he (mul_nonneg pos tt)]
  · have move : ∑ i, c a i * p x v i = (L-1)*t a v + (m a x + u a (e v)) := by
      simp only [p, if_neg h, mul_add, sum_add_distrib, rescale, hs]
    rw [move]
    refine ⟨?_, ?_, ?_⟩
    · linarith [mul_nonneg he (hm a x), mul_le_mul_of_nonneg_right big tt, hu a v]
    · linarith [dom a v]
    · intro H
      rw [H.resolve_left h]
      ring

#print axioms reuse
end Ever
