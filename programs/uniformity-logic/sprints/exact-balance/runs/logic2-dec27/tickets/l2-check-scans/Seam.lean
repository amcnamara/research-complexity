import Mathlib.Data.Int.Interval
import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith

namespace CheckScans

/-- Exchange the two prefixes of length m at a and a+H. -/
def swapAt (a H m y : ℤ) : ℤ :=
  if a ≤ y ∧ y < a+m then y+H
  else if a+H ≤ y ∧ y < a+H+m then y-H
  else y

/-- In Split the edges originally entering a and a+H have exchanged targets. -/
def splitStep (a H y : ℤ) : ℤ :=
  if y+1 = a then a+H else if y+1 = a+H then a else y+1

/-- Distance coordinate for excluding potential seams.
The choice between the two possible windows is made before the swap. -/
def offset (a H b R y : ℤ) : ℤ :=
  if y ≤ a+b+R then y-a else y-(a+H)

theorem swapTwice {a H m : ℤ} (sep : m < H) :
    Function.Involutive (swapAt a H m) := by
  intro y
  unfold swapAt
  split_ifs <;> omega

theorem preserveOffset {a H b R m : ℤ} (sep : b+2*R < H)
    (hr : 0 ≤ R) (hm : m ≤ b) (y : ℤ) :
    offset a H b R (swapAt a H m y) = offset a H b R y := by
  unfold swapAt offset
  split_ifs <;> omega

/-- Includes the cut m = 0. The ordinary wrap is away from both windows. -/
theorem edge {a H m : ℤ} (sep : m < H) (hm : 0 ≤ m)
    (y : ℤ) (e : y+1 ≠ a+m) (e' : y+1 ≠ a+H+m) :
    splitStep a H (swapAt a H m y) = swapAt a H m (y+1) := by
  unfold splitStep swapAt
  split_ifs <;> omega

theorem avoid {a H b R m y : ℤ} (sep : b+2*R < H)
    (hm : 0 ≤ m) (top : m ≤ b)
    (free : m ∉ Finset.Icc (offset a H b R y - R) (offset a H b R y + R)) :
    (y < a+m-R ∨ a+m+R < y) ∧ (y < a+H+m-R ∨ a+H+m+R < y) := by
  rw [Finset.mem_Icc] at free
  unfold offset at free
  split_ifs at free <;> omega

/-- Each centre rules out at most 2R+1 positions, including repeated centres. -/
theorem room {I : Type} [Fintype I] (z : I → ℤ)
    (b R : ℕ) (bound : Fintype.card I * (2*R+1) ≤ b) :
    ∃ m : ℤ, (0 ≤ m ∧ m ≤ b) ∧ ∀ i, m ∉ Finset.Icc (z i-R) (z i+R) := by
  classical
  let bad := fun i => Finset.Icc (z i-R) (z i+R)
  have each (i : I) : (bad i).card = 2*R+1 := by
    unfold bad
    rw [Int.card_Icc]
    omega
  have size : (Finset.univ.biUnion bad).card ≤ b := by
    apply le_trans Finset.card_biUnion_le
    simpa [each] using bound
  have all : (Finset.Icc (0:ℤ) (b:ℤ)).card = b+1 := by
    rw [Int.card_Icc]
    omega
  by_contra! h
  have sub : Finset.Icc (0:ℤ) (b:ℤ) ⊆ Finset.univ.biUnion bad := by
    intro m hm
    obtain ⟨i,hi⟩ := h m (Finset.mem_Icc.mp hm)
    exact Finset.mem_biUnion.mpr ⟨i, Finset.mem_univ i, hi⟩
  have le := Finset.card_le_card sub
  omega

#print axioms swapTwice
#print axioms preserveOffset
#print axioms edge
#print axioms avoid
#print axioms room
end CheckScans
