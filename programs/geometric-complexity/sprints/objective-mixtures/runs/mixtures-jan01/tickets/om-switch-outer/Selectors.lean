import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace SwitchSelectors
open Finset

def val (a : Bool) : ℝ := if a then 1 else 0
def digit (a p : Bool) : ℝ := val a * (1 + val p)
def hit (a b p : Bool) : ℝ := if a && (b != p) then 1 else 0

theorem single (a b t z : Bool) (l : ℝ) (hl : 1 ≤ l) :
    0 ≤ l * (digit t z - digit a b)^2 - hit a b z := by
  cases a <;> cases b <;> cases t <;> cases z <;>
    norm_num [digit, val, hit] <;> linarith

theorem pair (a b t z : Bool) (e : ℝ) (h : -2 ≤ e) (j : e ≤ 2) :
    0 ≤ 2*(digit t z - digit a b)^2 + (digit t z - digit a b)*e := by
  cases a <;> cases b <;> cases t <;> cases z <;>
    norm_num [digit, val] <;> linarith

theorem tail (n : ℕ) :
    (5:ℝ)^n = 1 + 4*∑ j ∈ range n, (5:ℝ)^j := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, pow_succ]
    linarith

theorem expansion (d : ℕ → ℝ) (n : ℕ) :
    (∑ i ∈ range n, (5:ℝ)^i*d i)^2 =
      ∑ i ∈ range n, ((5:ℝ)^i*(d i)^2 +
        ∑ j ∈ range i, 2*5^i*5^j*(2*(d i)^2+d i*d j)) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, sum_range_succ, add_sq, ih]
    have step : ∀ j : ℕ,
        2*(5:ℝ)^n*5^j*(2*(d n)^2+d n*d j) =
          (4*5^n*(d n)^2)*5^j+(2*5^n*d n)*(5^j*d j) := by
      intro j
      ring
    simp_rw [step]
    rw [sum_add_distrib, sum_add_distrib, ← mul_sum, ← mul_sum]
    have ht := congrArg (fun x : ℝ => (5:ℝ)^n*(d n)^2*x) (tail n)
    dsimp at ht
    linarith

theorem forced (p q w : ℝ) (a b : Bool) (hp : p = val a) (hq : q = val b)
    (h0 : 0 ≤ w) (h1 : w ≤ p) (h2 : w ≤ q) (h3 : p+q-1 ≤ w) :
    w = val a * val b := by
  cases a <;> cases b <;> norm_num [val] at * <;> linarith

theorem moment (p q w : ℝ) (hw : w = p*q) :
    1+p+q+w = (1+p)*(1+q) := by rw [hw]; ring

theorem mixed (c x u v e : ℝ) :
    ((x+u+v-c)^2-e)-((x+u-c)^2-e)-((x+v-c)^2-e)+((x-c)^2-e) =
      2*u*v := by ring

#print axioms single
#print axioms pair
#print axioms tail
#print axioms expansion
#print axioms forced
#print axioms moment
#print axioms mixed
end SwitchSelectors
