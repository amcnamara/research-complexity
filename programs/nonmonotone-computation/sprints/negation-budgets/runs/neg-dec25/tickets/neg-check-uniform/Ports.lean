import Mathlib.Logic.Equiv.Defs

/- A bipartite description of the odd path split.
   On each shore there are ports of the old vertices on that shore
   and gaps between ports of the old vertices on the opposite shore. -/
namespace UniformCheck

variable {P : Type} {r : ℕ}

inductive Site (P : Type) (r : ℕ) where
  | port (x : P) (i : Fin (r+1))
  | gap (x : P) (j : Fin r)

open Site

/-- The unselected ports, in path order. -/
def skip (a : Fin (r+1)) (j : Fin r) : Fin (r+1) :=
  ⟨if j.val < a.val then j.val else j.val + 1, by split <;> omega⟩

def erase (a i : Fin (r+1)) (h : i ≠ a) : Fin r :=
  ⟨if i.val < a.val then i.val else i.val - 1, by split <;> omega⟩

theorem miss (a : Fin (r+1)) (j : Fin r) : skip a j ≠ a := by
  intro h
  have hv := congrArg Fin.val h
  simp only [skip] at hv
  split at hv <;> omega

theorem cancelSkip (a : Fin (r+1)) (j : Fin r) :
    erase a (skip a j) (miss a j) = j := by
  apply Fin.ext
  simp only [erase, skip]
  split_ifs <;> omega

theorem cancelErase (a i : Fin (r+1)) (h : i ≠ a) :
    skip a (erase a i h) = i := by
  apply Fin.ext
  simp only [erase, skip]
  split_ifs <;> omega

/-- Use the external slot a and pair all remaining ports to adjacent gaps. -/
def cross (w : P ≃ P) (a : Fin (r+1)) : Site P r → Site P r
  | port x i => if h : i = a then port (w x) i else gap x (erase a i h)
  | gap x j => port x (skip a j)

theorem undo (w : P ≃ P) (a : Fin (r+1)) (x : Site P r) :
    cross w.symm a (cross w a x) = x := by
  cases x with
  | gap x j => simp [cross, miss, cancelSkip]
  | port x i =>
    by_cases h : i = a
    · simp [cross, h]
    · simp [cross, h, cancelErase]

def matching (g : Fin (r+1) → P ≃ P) (a : Fin (r+1)) : Site P r ≃ Site P r where
  toFun := cross (g a) a
  invFun := cross (g a).symm a
  left_inv := undo _ _
  right_inv := undo (g a).symm a

/-- A simple bipartite relation. The permutations can repeat. -/
def Edge (g : Fin (r+1) → P ≃ P) : Site P r → Site P r → Prop
  | port x i, port y j => i = j ∧ g i x = y
  | port x i, gap y j => x = y ∧ (i.val = j.val ∨ i.val = j.val + 1)
  | gap x j, port y i => x = y ∧ (i.val = j.val ∨ i.val = j.val + 1)
  | gap _ _, gap _ _ => False

theorem inside (g : Fin (r+1) → P ≃ P) (a : Fin (r+1)) (x : Site P r) :
    Edge g x (matching g a x) := by
  change Edge g x (cross (g a) a x)
  cases x with
  | port x i =>
    by_cases h : i = a
    · simp [cross, h, Edge]
    · simp only [cross, dif_neg h, Edge, erase, true_and]
      split <;> omega
  | gap x j =>
    simp only [cross, Edge, skip, true_and]
    split <;> omega

theorem endpoints (i : Fin (r+1)) (j : Fin r)
    (h : i.val = j.val ∨ i.val = j.val + 1) :
    ∃ a : Fin (r+1), skip a j = i := by
  rcases h with h | h
  · refine ⟨⟨r, by omega⟩, ?_⟩
    apply Fin.ext
    simp only [skip]
    split <;> omega
  · refine ⟨⟨0, by omega⟩, ?_⟩
    apply Fin.ext
    simp only [skip]
    split <;> omega

theorem cover (g : Fin (r+1) → P ≃ P) (u v : Site P r) :
    Edge g u v ↔ ∃ a, matching g a u = v := by
  constructor
  · intro h
    change ∃ a, cross (g a) a u = v
    cases u <;> cases v <;> simp only [Edge] at h
    case port.port x i y j =>
      obtain ⟨rfl, rfl⟩ := h
      exact ⟨i, by simp [cross]⟩
    case port.gap x i y j =>
      obtain ⟨rfl, hi⟩ := h
      obtain ⟨a, rfl⟩ := endpoints i j hi
      exact ⟨a, by simp [cross, miss, cancelSkip]⟩
    case gap.port x j y i =>
      obtain ⟨rfl, hi⟩ := h
      obtain ⟨a, rfl⟩ := endpoints i j hi
      exact ⟨a, rfl⟩
  · rintro ⟨a, rfl⟩
    exact inside g a u

#print axioms undo
#print axioms inside
#print axioms cover
end UniformCheck
