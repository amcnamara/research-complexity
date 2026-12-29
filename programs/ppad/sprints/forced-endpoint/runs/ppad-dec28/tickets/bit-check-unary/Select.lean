import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Push

open Finset
noncomputable section
namespace SelectWiring

variable {I : Type} [Fintype I]

def pm (b : Bool) : ℝ := if b then -1 else 1

def weight (f : I → I) (z : I → Bool) : ℝ :=
  (∏ j, pm (z j)) * (∏ i, pm (z (f i)))

-- This is the selector used on each of the two label sets after
-- expanding the product of diagonal entries.
theorem permutation (f : I → I) (h : Function.Bijective f) (z : I → Bool) :
    weight f z = 1 := by
  have hh : (∏ i, pm (z (f i))) = ∏ j, pm (z j) :=
    (Equiv.ofBijective f h).prod_comp (fun j => pm (z j))
  rw [weight,hh,← prod_mul_distrib]
  apply prod_eq_one
  intro i _
  cases he : z i <;> simp [pm]

variable [DecidableEq I]

def flip (a : I) (z : I → Bool) (i : I) := if i = a then !(z i) else z i

omit [Fintype I] in
theorem involution (a : I) (z : I → Bool) : flip a (flip a z) = z := by
  funext i
  by_cases hi : i = a <;> simp [flip,hi]

theorem omitted (f : I → I) (a : I) (miss : ∀ i, f i ≠ a) :
    ∑ z : I → Bool, weight f z = 0 := by
  let e : (I → Bool) ≃ (I → Bool) := ⟨flip a, flip a, involution a, involution a⟩
  have neg (z : I → Bool) : weight f (e z) = -weight f z := by
    have hp : (∏ i, pm (flip a z (f i))) = ∏ i, pm (z (f i)) := by
      exact prod_congr rfl fun i _ => by simp [flip,miss i]
    have hn : (∏ i, pm (flip a z i)) = -(∏ i, pm (z i)) := by
      have er : (∏ i ∈ univ.erase a, pm (flip a z i)) =
          ∏ i ∈ univ.erase a, pm (z i) :=
        prod_congr rfl fun i hi => by simp [flip,(mem_erase.mp hi).1]
      rw [← mul_prod_erase _ _ (mem_univ a), ← mul_prod_erase univ (fun i => pm (z i)) (mem_univ a),er]
      have hh : pm (flip a z a) = -pm (z a) := by unfold flip; rw [if_pos rfl]; cases z a <;> simp [pm]
      rw [hh,neg_mul]
    change weight f (flip a z) = _
    rw [weight,weight,hp,hn,neg_mul]
  have re := e.sum_comp (weight f)
  simp only [neg, sum_neg_distrib] at re
  linarith

#print axioms permutation
#print axioms omitted

open scoped Classical in
theorem select (F : I → I → ℝ) :
    (∑ z : I → Bool, (∏ j, pm (z j)) * ∏ i, ∑ j, pm (z j) * F i j) =
    (Fintype.card (I → Bool) : ℝ) *
      ∑ f : I → I, if Function.Bijective f then ∏ i, F i (f i) else 0 := by
  simp only [Fintype.prod_sum, mul_sum, prod_mul_distrib]
  rw [sum_comm]
  refine sum_congr rfl fun f _ => ?_
  simp only [← mul_assoc, ← sum_mul]
  change (∑ z, weight f z) * _ = _
  by_cases hf : Function.Bijective f
  · rw [if_pos hf]
    simp [permutation f hf]
  · have ns : ¬ Function.Surjective f :=
      fun h => hf ((Fintype.bijective_iff_surjective_and_card f).mpr ⟨h,rfl⟩)
    unfold Function.Surjective at ns
    push_neg at ns
    obtain ⟨a,ha⟩ := ns
    rw [if_neg hf,omitted f a ha,zero_mul,mul_zero]

#print axioms select

-- Apply to F i j k = U i j * V j k * Z k i. There is no condition
-- relating the signs at different positions in V or Z.
open scoped Classical in
theorem doubleSelect (F : I → I → I → ℝ) :
    (∑ y : I → Bool, (∏ k, pm (y k)) *
      ∑ z : I → Bool, (∏ j, pm (z j)) *
        ∏ i, ∑ j, pm (z j) * ∑ k, pm (y k) * F i j k) =
    (Fintype.card (I → Bool) : ℝ) * ((Fintype.card (I → Bool) : ℝ) *
      ∑ f : I → I, if Function.Bijective f then
        ∑ g : I → I, if Function.Bijective g then ∏ i, F i (f i) (g i) else 0
      else 0) := by
  let q : ℝ := Fintype.card (I → Bool)
  let s (y : I → Bool) := ∏ k, pm (y k)
  let term (y : I → Bool) (f : I → I) := ∏ i, ∑ k, pm (y k) * F i (f i) k
  calc
    _ = ∑ y, q * (s y * ∑ f, if Function.Bijective f then term y f else 0) := by
      refine sum_congr rfl fun y _ => ?_
      have hz := select (fun i j => ∑ k, pm (y k) * F i j k)
      rw [hz, mul_left_comm]
    _ = q * ∑ f, ∑ y, s y * (if Function.Bijective f then term y f else 0) := by
      rw [← mul_sum]
      congr 1
      simp only [mul_sum]
      rw [sum_comm]
    _ = _ := by
      congr 1
      rw [mul_sum]
      refine sum_congr rfl fun f _ => ?_
      by_cases h : Function.Bijective f
      · simp only [if_pos h]
        exact select (fun i k => F i (f i) k)
      · simp only [if_neg h,mul_zero,sum_const_zero]

#print axioms doubleSelect

end SelectWiring
