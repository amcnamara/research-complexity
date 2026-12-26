import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

import Mathlib.Tactic.Positivity

namespace TwoPlants
open Finset

-- Condition on the bias, graph vertex set, and all mask choices and
-- input bits except those at one internal edge. g is the event G.
def avg (p : ℝ) (f : Bool → ℝ) := (1-p)*f false + p*f true

theorem forceLive (p θ : ℝ) (g q : Bool → Bool → ℝ) (y : Bool → ℝ)
    (hidden : ∀ m x, g m x = g true false)
    (absent : ∀ x, q false x = 0) (blind : q true true = q true false) :
    θ * p * (1-p) * avg θ (fun m =>
      avg p (fun x => g m x * q true x * (y true - y false))) =
    avg θ (fun m => avg p (fun x => g m x * q m x * y x *
      ((if x then 1 else 0) - p))) := by
  unfold avg
  simp only [hidden, absent, blind, Bool.false_eq_true, if_false, if_true]
  ring

-- Once the restriction is given, both independently chosen plants
-- use the very same query path and underlying live values.
inductive Tree (E : Type) where
  | stop
  | ask (e : E) (lo hi : Tree E)

variable {E S : Type}

def cost (p : ℝ) (f : E → ℝ) : Tree E → ℝ
  | .stop => 0
  | .ask e l h => f e + (1-p) * cost p f l + p * cost p f h

def cross (p : ℝ) (f g : E → ℝ) (u v : ℝ) : Tree E → ℝ
  | .stop => u*v
  | .ask e l h =>
    (1-p)*cross p f g (u-p*f e) (v-p*g e) l +
    p*cross p f g (u+(1-p)*f e) (v+(1-p)*g e) h

theorem covariance (p : ℝ) (f g : E → ℝ) (t : Tree E) (u v : ℝ) :
    cross p f g u v t = u*v + p*(1-p)*cost p (fun i => f i * g i) t := by
  induction t generalizing u v with
  | stop => simp [cross,cost]
  | ask e l h il ih =>
    rw [cross, cost, il, ih]
    ring

theorem linear [Fintype S] (p : ℝ) (w : S → ℝ) (f : S → E → ℝ) (t : Tree E) :
    (∑ s, w s * cost p (f s) t) = cost p (fun e => ∑ s, w s * f s e) t := by
  induction t with
  | stop => simp [cost]
  | ask e l h il ih =>
    simp only [cost, mul_add, sum_add_distrib, ← il, ← ih]
    simp_rw [mul_left_comm (w _) (1-p), mul_left_comm (w _) p]
    rw [← mul_sum, ← mul_sum]

theorem square [Fintype S] (p : ℝ) (w : S → ℝ) (f : S → E → ℝ) (t : Tree E) :
    (∑ s, w s * ∑ a, w a * cross p (f s) (f a) 0 0 t) =
    p*(1-p)*cost p (fun e => (∑ s, w s * f s e)^2) t := by
  simp only [covariance, zero_mul, zero_add]
  have scale (g : S → ℝ) :
      (∑ s, w s * (p*(1-p) * g s)) = p*(1-p)*(∑ s, w s * g s) := by
    rw [mul_sum]
    exact sum_congr rfl (fun _ _ => mul_left_comm _ _ _)
  simp only [scale,linear]
  apply congrArg (fun x => p*(1-p) * cost p x t)
  funext e
  simp_rw [mul_left_comm (w _) (f _ e), ← mul_sum]
  rw [sq]
  simp_rw [← mul_assoc, ← sum_mul]

theorem total [Fintype S] (p b : ℝ) (w : S → ℝ) (f : S → E → ℝ) (t : Tree E)
    (hp : 0 ≤ p) (up : p ≤ 1)
    (marginal : ∀ e, |∑ s, w s * f s e| ≤ b) :
    (∑ s, w s * ∑ a, w a * cross p (f s) (f a) 0 0 t) ≤
      p*(1-p)*(b^2 * cost p (fun _ => 1) t) := by
  rw [square]
  have h := sub_nonneg.mpr up
  apply mul_le_mul_of_nonneg_left _ (mul_nonneg hp h)
  induction t with
  | stop => simp [cost]
  | ask e l r il ir =>
    rw [cost,cost]
    have a := mul_le_mul_of_nonneg_left il h
    have c := mul_le_mul_of_nonneg_left ir hp
    have d := pow_le_pow_left₀ (abs_nonneg _) (marginal e) 2
    rw [sq_abs] at d
    linarith only [a,c,d]

#print axioms total
#print axioms forceLive
#print axioms covariance
#print axioms square
end TwoPlants
