import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod

/-!
Two comparable inputs, lower x and higher y. We compare the ideal rank
digits. On y the true route has been followed. On x the two assumptions
about actual wires are needed only as long as the true route is followed.
-/
namespace SplitBypass

structure Round where
  low : Bool
  high : Bool
  kept : Bool
  left : Bool

-- The low cell is strictly before the high cell in binary order.
def earlier : List Round → Prop
  | [] => False
  | b :: bs =>
    (b.low = false ∧ b.high = true) ∨ (b.low = b.high ∧ earlier bs)

-- While on track, retained digits agree by transcript agreement.
-- A skipped left supply is at most the high input's correct supply.
def consistent : List Round → Prop
  | [] => True
  | b :: bs =>
    (b.kept = true → b.low = b.high) ∧
    (b.kept = false → b.high = true → b.left = false) ∧
    (b.kept = true ∨ b.left = !b.low → consistent bs)

-- First fault is a lost left branch, with no active child.
def killed : List Round → Prop
  | [] => False
  | b :: bs =>
    (b.kept = false ∧ b.low = false ∧ b.left = false) ∨
    ((b.kept = true ∨ b.left = !b.low) ∧ killed bs)

def faithful : List Round → Prop
  | [] => True
  | b :: bs => (b.kept = true ∨ b.left = !b.low) ∧ faithful bs

theorem earlier_kills {bs : List Round} (h : earlier bs) (ok : consistent bs) :
    killed bs := by
  induction bs with
  | nil => exact False.elim h
  | cons b bs ih =>
    rcases ok with ⟨eq, mono, rest⟩
    rcases h with ⟨lo, hi⟩ | ⟨same, h⟩
    · have skip : b.kept = false := by
        cases e : b.kept with
        | false => rfl
        | true => exact False.elim (by have contra := eq e; simp [lo, hi] at contra)
      exact Or.inl ⟨skip, lo, mono skip hi⟩
    · by_cases good : b.kept = true ∨ b.left = !b.low
      · exact Or.inr ⟨good, ih h (rest good)⟩
      push_neg at good
      have skip : b.kept = false := Bool.eq_false_iff.mpr good.1
      have lo : b.low = false := by
        cases e : b.low with
        | false => rfl
        | true =>
          have l := mono skip (same.symm.trans e)
          exact False.elim (good.2 (by simp [l, e]))
      exact Or.inl ⟨skip, lo, Bool.eq_false_iff.mpr (by simpa [lo] using good.2)⟩

theorem fault_not_faithful {bs : List Round} (h : killed bs) (ok : faithful bs) :
    False := by
  induction bs with
  | nil => exact h
  | cons b bs ih =>
    rcases ok with ⟨good, rest⟩
    rcases h with ⟨e, lo, l⟩ | ⟨_, h⟩
    · simp [e, lo, l] at good
    · exact ih h rest

-- Too many ordered rank cells for the auxiliary patterns.
theorem capacity {n a : ℕ} (pattern : Fin n → Fin a)
    (witness : ∀ i j, i < j → pattern i = pattern j →
      ∃ bs, earlier bs ∧ consistent bs ∧ faithful bs) : n ≤ a := by
  have bad : ∀ i j, i < j → pattern i = pattern j → False := by
    intro i j lt eq
    obtain ⟨bs, h, ok, live⟩ := witness i j lt eq
    exact fault_not_faithful (earlier_kills h ok) live
  have inj : Function.Injective pattern := by
    intro i j eq
    rcases lt_trichotomy i j with lt | same | gt
    · exact False.elim (bad i j lt eq)
    · exact same
    · exact False.elim (bad j i gt eq.symm)
  simpa using Fintype.card_le_of_injective pattern inj

-- y and z are two selected words with the same initial segment through
-- the start of the same retained run. x is the alternative below y.
-- first reads that common segment, throughRun also reads the next run.
theorem no_repeat (first throughRun : ℕ → ℕ)
    (mf : Monotone first) (mr : Monotone throughRun)
    {x y z : ℕ} (sandwich : z ≤ x ∧ x ≤ y) (same : first z = first y)
    (bs : List Round) (h : earlier bs)
    (agree : first x = first y → consistent bs)
    (zero : first x = first z → killed bs → throughRun x < throughRun z) :
    False := by
  have e : first x = first y := le_antisymm (mf sandwich.2)
    (same ▸ mf sandwich.1 : first y ≤ first x)
  have dead := earlier_kills h (agree e)
  exact (not_lt_of_ge (mr sandwich.1)) (zero (e.trans same.symm) dead)

#print axioms earlier_kills
#print axioms fault_not_faithful
#print axioms capacity
#print axioms no_repeat
end SplitBypass
