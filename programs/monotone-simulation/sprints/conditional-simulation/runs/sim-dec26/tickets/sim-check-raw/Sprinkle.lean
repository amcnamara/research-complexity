import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace FreshMask
open Finset

variable {E T Ω : Type} [DecidableEq E]

abbrev Word (E : Type) := E → Bool

def up (x : Word E) (s : Finset E) : Word E := fun i => if i ∈ s then true else x i
def dn (x : Word E) (s : Finset E) : Word E := fun i => if i ∈ s then false else x i

-- A completed query path certifies the transcript on all completions
-- agreeing off M and on Q. It need not certify the output.
def Known (run : Word E → T) (x : Word E) (M Q : Finset E) :=
  ∀ y : Word E, (∀ i, i ∉ M ∨ i ∈ Q → y i = x i) → run y = run x

def toll (x y : Word E) (i : E) : ℝ := if y i = x i then 0 else 1

omit [DecidableEq E] in
theorem side (run : Word E → T) (x y : Word E) (M Q : Finset E)
    (cert : Known run x M Q) (fixed : ∀ i, i ∉ M → y i = x i)
    (f : T → ℝ) (lo : ∀ t, 0 ≤ f t) (hi : ∀ t, f t ≤ 1) :
    f (run x) - f (run y) ≤ ∑ i ∈ Q, toll x y i := by
  have pos (i) (_ : i ∈ Q) : 0 ≤ toll x y i := by
    unfold toll
    split <;> norm_num
  by_cases h : ∀ i ∈ Q, y i = x i
  · have eq := cert y (fun i a => a.elim (fixed i) (h i))
    rw [eq,sub_self]
    exact sum_nonneg pos
  · push_neg at h
    obtain ⟨i,mem,diff⟩ := h
    have one := single_le_sum pos mem
    rw [toll,if_neg diff] at one
    linarith only [lo (run y),hi (run x),one]

-- The two endpoints cannot both change one bit of x. A hit is
-- therefore charged at most once, even when both paths change.
theorem coupled (run : Word E → T) (x : Word E) (M Q Z : Finset E)
    (C : T → Word E → ℝ) (cert : Known run x M Q) (sub : Z ⊆ M)
    (lo : ∀ t z, 0 ≤ C t z) (hi : ∀ t z, C t z ≤ 1) :
    C (run x) (up x Z) - C (run x) (dn x Z) ≤
      C (run (up x Z)) (up x Z) - C (run (dn x Z)) (dn x Z)
      + ∑ i ∈ Q, if i ∈ Z then (1:ℝ) else 0 := by
  have u := side run x (up x Z) M Q cert
    (fun i h => by simp [up,show i ∉ Z from fun a => h (sub a)])
    (fun t => C t (up x Z)) (fun t => lo t _) (fun t => hi t _)
  have d := side run x (dn x Z) M Q cert
    (fun i h => by simp [dn,show i ∉ Z from fun a => h (sub a)])
    (fun t => 1 - C t (dn x Z))
    (fun t => sub_nonneg.mpr (hi t _)) (fun t => sub_le_self _ (lo t _))
  have h : (∑ i ∈ Q, toll x (up x Z) i) + (∑ i ∈ Q, toll x (dn x Z) i) =
      ∑ i ∈ Q, if i ∈ Z then (1:ℝ) else 0 := by
    rw [← sum_add_distrib]
    apply sum_congr rfl
    intro i _
    by_cases m : i ∈ Z <;> cases b : x i <;> simp [toll,up,dn,m,b]
  dsimp only at u d
  rw [← h]
  linarith only [u,d]

-- Average over the random submask conditional on the input and fresh
-- mask. Marginal inclusion bounds suffice for this direction.
theorem average [Fintype Ω] (run : Word E → T) (x : Word E) (M Q : Finset E)
    (C : T → Word E → ℝ) (cert : Known run x M Q)
    (lo : ∀ t z, 0 ≤ C t z) (hi : ∀ t z, C t z ≤ 1)
    (Z : Ω → Finset E) (sub : ∀ t, Z t ⊆ M)
    (w : Ω → ℝ) (wn : ∀ t, 0 ≤ w t) (rate : ℝ)
    (hit : ∀ i ∈ Q, ∑ t, w t * (if i ∈ Z t then (1:ℝ) else 0) ≤ rate) :
    (∑ t, w t * (C (run x) (up x (Z t)) - C (run x) (dn x (Z t)))) ≤
    (∑ t, w t * (C (run (up x (Z t))) (up x (Z t)) -
      C (run (dn x (Z t))) (dn x (Z t)))) + Q.card * rate := by
  have step := sum_le_sum (s := univ) (fun t _ =>
    mul_le_mul_of_nonneg_left (coupled run x M Q (Z t) C cert (sub t) lo hi) (wn t))
  simp only [mul_add, mul_sum, sum_add_distrib] at step
  refine step.trans (add_le_add le_rfl ?_)
  rw [sum_comm]
  simpa using sum_le_sum hit

#print axioms side
#print axioms coupled
#print axioms average
end FreshMask
