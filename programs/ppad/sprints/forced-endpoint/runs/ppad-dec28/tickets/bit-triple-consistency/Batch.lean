import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/-! A reply table supporting both bits on prescribed local patterns
can have no two disjoint explanations. Arithmetic for short symbol lists. -/
namespace TripleLists
open Finset
variable {S I A : Type}

-- A row is feasible if each possible answer is forced by some pair
-- of multiplicities. Extra constraints can only shrink the family.
def Feasible (c : I → S → A) (ans : I → Bool) (x y : S) :=
  ∀ b, ∃ u v, ∀ i, c i x = u → c i y = v → ans i = b

def Cover (c : I → S → A) :=
  ∀ x y z w, x ≠ y → z ≠ w → x ≠ z → x ≠ w → y ≠ z → y ≠ w →
    ∀ a b d e, ∃ i, c i x = a ∧ c i y = b ∧ c i z = d ∧ c i w = e

theorem hit {c : I → S → A} {ans : I → Bool} {x y z w : S}
    (cover : Cover c) (xy : x ≠ y) (zw : z ≠ w)
    (picked : Feasible c ans x y) (actual : Feasible c ans z w) :
    x = z ∨ x = w ∨ y = z ∨ y = w := by
  by_contra! h
  obtain ⟨a, b, left⟩ := picked false
  obtain ⟨d, e, right⟩ := actual true
  obtain ⟨i, ha, hb, hd, he⟩ :=
    cover x y z w xy zw h.1 h.2.1 h.2.2.1 h.2.2.2 a b d e
  have clash := (left i ha hb).symm.trans (right i hd he)
  contradiction

theorem bucket (r : ℕ) : 4*r ≤ r*(r-1)+6 := by
  cases r with
  | zero => decide
  | succ r =>
    rw [Nat.succ_sub_one]
    rcases le_or_gt r 1 with h|h
    · nlinarith
    · nlinarith

-- A bucket is a listed symbol at one position. Sum ordered collisions.
theorem inner {t : ℕ} (s : Finset I) (a : I → ℕ) (pos : 0 < t)
    (size : s.card ≤ 2*t) (many : 6*t ≤ ∑ i ∈ s, a i)
    (few : 32 * (∑ i ∈ s, a i * (a i-1)) ≤ 306*t) : False := by
  have bound : 4 * (∑ i ∈ s, a i) ≤ (∑ i ∈ s, a i * (a i-1)) + s.card * 6 := by
    rw [mul_sum]
    have h := sum_le_sum (s := s) (fun i _ => bucket (a i))
    simpa [sum_add_distrib] using h
  omega

-- With at most an eighth of blocks heavy, each word hits at most
-- five twelfths of all positions.
theorem light {blockSize count heavy hits : ℕ}
    (small : 8*heavy ≤ count)
    (pieces : 3*hits ≤ (count+2*heavy)*blockSize) :
    12*hits ≤ 5*(count*blockSize) := by
  have h := Nat.mul_le_mul_right blockSize small
  nlinarith

theorem one_list {k s u v : ℕ} (pos : 0 < k) (bits : 0 < s)
    (far : (8192*k-k)*(31*s) ≤ u+v) :
    5*(8192*k*(32*s)) < 12*u ∨ 5*(8192*k*(32*s)) < 12*v := by
  rw [show 8192*k-k = 8191*k by omega] at far
  have := Nat.mul_pos pos bits
  by_contra! h
  obtain ⟨hu,hv⟩ := h
  nlinarith

theorem interpolation (k : ℕ) (pos : 0 < k) :
    17*(8192*k) < (512*k)*512 ∧ 512*k-1 + 511*(k-1) < 1024*k := by
  omega

#print axioms hit
#print axioms bucket
#print axioms inner
#print axioms light
#print axioms one_list
#print axioms interpolation
end TripleLists
