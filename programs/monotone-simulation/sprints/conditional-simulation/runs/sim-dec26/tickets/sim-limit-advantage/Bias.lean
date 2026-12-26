import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace Bias

/-- A finite raw query tree. A leaf stores the conditional response
    after its path, with all unqueried input bits averaged out. -/
inductive Tree
  | leaf : ℝ → Tree
  | ask : Tree → Tree → Tree

def mean (p : ℝ) (g : ℝ → ℝ → ℝ) (z : ℝ) : Tree → ℝ
  | .leaf v => g z v
  | .ask l r => (1-p)*mean p g (z-p) l + p*mean p g (z+1-p) r

def count (p : ℝ) : Tree → ℝ
  | .leaf _ => 0
  | .ask l r => 1+(1-p)*count p l + p*count p r

def valid : Tree → Prop
  | .leaf v => 0 ≤ v ∧ v ≤ 1
  | .ask l r => valid l ∧ valid r

/-- The centered read sum has variance p(1-p) per actual query,
    even when stopping varies from path to path. -/
theorem second (t : Tree) (p z : ℝ) :
    mean p (fun u _ => u^2) z t = z^2 + p*(1-p)*count p t := by
  induction t generalizing z with
  | leaf v => simp [mean, count]
  | ask l r ihl ihr =>
    rw [mean, count, ihl, ihr]
    linarith only

theorem bound (t : Tree) (p z a : ℝ) (low : 0 ≤ p) (high : p ≤ 1)
    (ok : valid t) :
    -2*a*mean p (fun u v => u*v) z t ≤
      mean p (fun u _ => u^2) z t + a^2 := by
  induction t generalizing z with
  | leaf v =>
    rw [mean, mean]
    change 0 ≤ v ∧ v ≤ 1 at ok
    have h : 0 ≤ 1-v^2 := by
      linarith [mul_nonneg (sub_nonneg.mpr ok.2) (add_nonneg (zero_le_one) ok.1)]
    linarith [sq_nonneg (z+a*v), mul_nonneg (sq_nonneg a) h]
  | ask l r ihl ihr =>
    change valid l ∧ valid r at ok
    rw [mean, mean]
    have h₀ := mul_le_mul_of_nonneg_left (ihl (z-p) ok.1) (sub_nonneg.mpr high)
    have h₁ := mul_le_mul_of_nonneg_left (ihr (z+1-p) ok.2) low
    linarith only [h₀,h₁]

theorem pathCost (t : Tree) (p a : ℝ) (low : 0 ≤ p) (high : p ≤ 1)
    (ok : valid t) :
    -2*a*mean p (fun u v => u*v) 0 t ≤ p*(1-p)*count p t + a^2 := by
  have h := bound t p 0 a low high ok
  rw [second] at h
  simpa using h

/-- Flipping one unused coordinate, expressed without division. -/
theorem unused (p a b : ℝ) :
    (1-p)*(0-p)*a + p*(1-p)*b = p*((1-p)*(b-a)) := by linarith only

/-- Product order makes every label effect payable from the next cut. -/
theorem hit (u v : ℕ → ℝ) (ordered : ∀ w, v w ≤ u (w+1)) (w : ℕ) :
    v w - u w ≤ u (w+1) - u w := by linarith [ordered w]

#print axioms second
#print axioms bound
#print axioms pathCost
#print axioms unused
#print axioms hit

end Bias
