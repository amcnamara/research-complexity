import Std

namespace VariableProjection.Banks

-- Each present bank coordinate has a private single-use parent z.
-- A refresh writes r at the receiver from the sender's z. The
-- opposite transport, if present, can copy either r or z.
theorem regenerate (zx zy rx ry : Bool) (useParent : Bool)
    (same : zy = zx)
    (fresh : ry = zx)
    (back : rx = if useParent then zy else ry) :
    rx = zx ∧ ry = zy := by
  cases useParent <;> simp_all

-- If one side is the shorter prefix, only the longer side has r.
theorem firstLevel (zx zy ry : Bool) (same : zy = zx) (fresh : ry = zx) :
    ry = zy := by
  rw [fresh,same]

def parentCost (refreshLeft refreshRight : Bool) : Nat :=
  if refreshLeft || refreshRight then 2 +
    (if refreshLeft then 0 else 1) + (if refreshRight then 0 else 1)
  else 2

def terminalCost (refreshLeft refreshRight : Bool) (uses : Nat) : Nat :=
  if refreshLeft || refreshRight then uses else 2

-- The register sends to gates in at most one direction.
theorem charges (f g : Bool) (one : ¬ (f = true ∧ g = true))
    (uses : Nat) (cap : uses ≤ 3) :
    parentCost f g ≤ 3 ∧ terminalCost f g uses ≤ 3 := by
  cases f <;> cases g <;> simp_all [parentCost,terminalCost]

-- One surviving live input in each read function suffices to split it.
theorem twoSettings {α : Type} (read : (α → Bool) → Bool)
    (i : α) (locality : ∀ x y, x i = y i → read x = read y) (x : α → Bool) :
    read x = if x i then read (fun _ => true) else read (fun _ => false) := by
  cases h : x i with
  | false => exact locality x _ h
  | true => exact locality x _ h

-- A two-bit unsigned arity, with each bit constant or one literal,
-- gives a constant or literal enable on a cube. If both bits can be
-- one, the literals must be opposite. Here is the resulting case split.
theorem slotOne {α : Type} (lo hi : α → Bool)
    (legal : ∀ x, ¬(lo x = true ∧ hi x = true))
    (cube : (∃ x, lo x = true) → (∃ x, hi x = true) →
      (∃ x, lo x = true ∧ hi x = true) ∨ ∀ x, lo x ≠ hi x) :
    (∀ x, (lo x || hi x) = true) ∨
    (∀ x, (lo x || hi x) = lo x) ∨
    (∀ x, (lo x || hi x) = hi x) := by
  by_cases l : ∃ x, lo x = true
  · by_cases h : ∃ x, hi x = true
    · rcases cube l h with ⟨x,bad⟩ | opp
      · exact False.elim (legal x bad)
      left
      intro x
      specialize opp x
      cases h₁ : lo x <;> cases h₂ : hi x <;> simp_all
    · right; left
      simp at h
      simp [h]
  · right; right
    simp at l
    simp [l]

#print axioms regenerate
#print axioms firstLevel
#print axioms charges
#print axioms twoSettings
#print axioms slotOne
end VariableProjection.Banks
