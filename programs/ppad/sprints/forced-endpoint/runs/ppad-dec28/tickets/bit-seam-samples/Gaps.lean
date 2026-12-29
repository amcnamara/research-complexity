import Mathlib.Data.Fintype.Basic

/-! Local game for oriented walks on three labels. The two costs are
the amounts removed from the extreme possible increments at either end.
Lengths and colour differences here are residues, not actual distances. -/
namespace SeamGame

abbrev R := Fin 3
def low (a c : R) : Nat := (a+c).val
def high (a c : R) : Nat := (a-c).val
def good (a c : R) : Prop := low a c + high a c ≤ 2
instance (a c : R) : Decidable (good a c) := Nat.decLe _ _

def drop (a b : R) : Nat :=
  if a.val = 0 ∨ b.val = 0 ∨ (a.val = 2 ∧ b.val = 2) then 0 else 1

-- One answer realizes both child maxima. On a loss, either end can
-- be charged. Each child receives at least one unit of the charged cost.
set_option maxRecDepth 4096 in
theorem reply : ∀ (a b c : R) (chargeLow : Bool), good (a+b) c →
    ∃ x : R, good a x ∧ good b (c-x) ∧
      low a x + low b (c-x) = low (a+b) c + (if chargeLow then 3*drop a b else 0) ∧
      high a x + high b (c-x) = high (a+b) c + (if chargeLow then 0 else 3*drop a b) ∧
      (drop a b = 1 →
        if chargeLow then 0 < low a x ∧ 0 < low b (c-x)
        else 0 < high a x ∧ 0 < high b (c-x)) := by
  decide

theorem width (len a b w : Nat) (hlen : 0 < len)
    (count : 3*w+a+b = 2*len) :
    w ≤ (2*(len-1)+2)/3 ∧ (w = (2*(len-1)+2)/3 ↔ a+b ≤ 2) := by
  omega

-- The sum of the maximal gap widths dominates the rounded total.
theorem combine (u v : Nat) :
    (2*(u+v)+2)/3 ≤ (2*u+2)/3 + (2*v+2)/3 := by omega

-- An old packet can be assigned to child positions while retaining
-- one unit of the fresh packet on either specified side.
theorem retain (old l r : Nat) (hl : 1 ≤ l) (hr : 1 ≤ r)
    (h : l+r = old+3) :
    ∃ a b : Nat, a+b = old ∧ a < l ∧ b < r := by
  refine ⟨old - (r-1), min old (r-1), ?_⟩
  omega

-- A near-balanced width can be kept with the extra integer on the
-- positive side. A is upper D and -B is lower D.
theorem nextBalance (A B : Nat) (h : 0 < A+B) (bal : B ≤ A ∧ A ≤ B+1) :
    if A ≤ B then 0 < B ∧ B-1 ≤ A ∧ A ≤ B-1+1
    else 0 < A ∧ B ≤ A-1 ∧ A-1 ≤ B+1 := by
  split <;> omega

theorem cube (A B b k : Nat) (bal : B ≤ A ∧ A ≤ B+1) (hw : b ≤ A+B)
    (hk : k ≤ b) :
    -(B : Int) ≤ (k : Int) - ↑(b/2) ∧ (k : Int) - ↑(b/2) ≤ A := by
  omega

#print axioms reply
#print axioms width
#print axioms combine
#print axioms retain
#print axioms nextBalance
#print axioms cube
end SeamGame
