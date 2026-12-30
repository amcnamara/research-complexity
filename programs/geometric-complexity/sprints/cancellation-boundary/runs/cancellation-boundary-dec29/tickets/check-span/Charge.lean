import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.Linarith

namespace SpanCheck
open Finset

-- At a path endpoint both roles are at the same copy. In the interior
-- they use adjacent copies. Distinct incidences use disjoint intervals.
def first (i : ℕ) := if i = 0 then 0 else 2*i-1
def last (n i : ℕ) := if i+1 = n then 2*i-1 else 2*i

theorem placement (n i : ℕ) (hn : 3 ≤ n) (hi : i < n) :
    first i ≤ last n i ∧ last n i ≤ first i+1 ∧ last n i < 2*n-2 := by
  unfold first last
  split_ifs <;> omega

theorem separate (n i j : ℕ) (hlt : i < j) : last n i < first j := by
  unfold first last
  split_ifs <;> omega

-- Orient the reserved link from the gate copy g to the other copy x.
-- If the copies coincide use flags both x, link 1-x, both losses zero.
-- A bad-row flag records any forbidden choice at that endpoint.
structure Arm (t : ℤ) where
  g : ℤ
  x : ℤ
  flag : ℤ
  gate : ℤ
  bad : ℤ
  left : ℤ
  right : ℤ
  link : ℤ
  badL : ℤ
  badR : ℤ
  gateRow : gate + flag + bad = 1
  exclusive : gate + t ≤ 1
  leftRow : link + left + badL = 1
  rightRow : link + right + badR = 1
  hb : 0 ≤ bad
  hl : 0 ≤ badL
  hr : 0 ≤ badR

def fee {t : ℤ} (a : Arm t) :=
  a.bad + |a.flag - a.g| + |a.g - a.left| + a.badR + |a.right - a.x|

theorem propagate {t : ℤ} (a : Arm t) : t ≤ a.x + fee a := by
  unfold fee
  linarith only [a.gateRow, a.exclusive, a.leftRow, a.rightRow, a.hl,
    le_abs_self (a.flag-a.g), le_abs_self (a.g-a.left), le_abs_self (a.right-a.x)]

theorem fee_nonneg {t : ℤ} (a : Arm t) : 0 ≤ fee a := by
  unfold fee
  exact add_nonneg (add_nonneg (add_nonneg (add_nonneg a.hb (abs_nonneg _))
    (abs_nonneg _)) a.hr) (abs_nonneg _)

structure Packet where
  t : ℤ
  readArm : Arm t
  sendArm : Arm t
  y : ℤ
  s : ℤ
  cross : ℤ
  badRead : ℤ
  badSend : ℤ
  readRow : cross + y + badRead = 1
  sendRow : cross + s + badSend = 1
  hr : 0 ≤ badRead
  hs : 0 ≤ badSend
  bt : t = 0 ∨ t = 1
  bx : readArm.x = 0 ∨ readArm.x = 1
  byFlag : y = 0 ∨ y = 1

def cost (p : Packet) :=
  fee p.readArm + fee p.sendArm + |p.sendArm.x - p.s| + p.badRead

def reward (p : Packet) (enabled : Bool) :=
  if enabled then p.t - p.readArm.x * p.y else -p.t

theorem localBound (p : Packet) (enabled : Bool) : reward p enabled ≤ cost p := by
  have h1 := propagate p.readArm
  have h2 : p.t ≤ p.y + (fee p.sendArm + |p.sendArm.x - p.s| + p.badRead) := by
    linarith only [propagate p.sendArm, le_abs_self (p.sendArm.x-p.s),
      p.sendRow, p.readRow, p.hs]
  have ha := fee_nonneg p.readArm
  have hb := fee_nonneg p.sendArm
  have hc := abs_nonneg (p.sendArm.x-p.s)
  have hd := p.hr
  unfold reward cost
  cases enabled <;> rcases p.bt with ht|ht <;> rcases p.bx with hx|hx <;>
    rcases p.byFlag with hy|hy <;> simp only [ht,hx,hy,ite_true,Bool.false_eq_true,
      ite_false,zero_mul,one_mul] <;> omega

/-- Sum at the level of row and binding losses, even when one forbidden
    pair consumes rows in two different packets. The indexing type J
    distinguishes a missing row reward from a failed binding on that row. -/
theorem globalBound {I J : Type} [Fintype I] [Fintype J] [DecidableEq J]
    (p : I → Packet) (enabled : I → Bool) (block : I → Finset J)
    (disj : (univ : Finset I).toSet.PairwiseDisjoint block)
    (loss : J → ℤ) (nn : ∀ j, 0 ≤ loss j)
    (assign : ∀ i, cost (p i) ≤ ∑ j ∈ block i, loss j)
    (delta : ℤ) (total : ∑ j, loss j ≤ delta) :
    2*delta - ∑ i, reward (p i) (enabled i) ≥ delta := by
  have h : (∑ i, reward (p i) (enabled i)) ≤ delta := calc
    _ ≤ ∑ i, ∑ j ∈ block i, loss j :=
      sum_le_sum (fun i _ => (localBound (p i) _).trans (assign i))
    _ = ∑ j ∈ univ.biUnion block, loss j := (sum_biUnion disj).symm
    _ ≤ ∑ j, loss j := sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun j _ _ => nn j)
    _ ≤ delta := total
  omega

#print axioms placement
#print axioms separate
#print axioms propagate
#print axioms localBound
#print axioms globalBound
end SpanCheck
