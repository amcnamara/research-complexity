import Mathlib.Data.List.Range
import Mathlib.Data.List.Pairwise

/-!
An interval with u remaining padding choices uses the greatest length
choices, and may be empty. A failure restarts with u-length choices.
base and loss refer to the block ranks without padding.
-/
namespace GridPlateaus
structure Stage where
  base : ℕ
  length : ℕ
  loss : ℕ

def legal : List Stage → ℕ → ℕ → Prop
  | [], u, _ => u = 0
  | s :: rest, u, cap =>
      s.base ≤ cap ∧ s.length ≤ u ∧ legal rest (u - s.length) s.base

def ranks : List Stage → ℕ → List ℕ
  | [], _ => []
  | s :: rest, u => ranks rest (u - s.length) ++
      List.range' (s.base + (u - s.length)) (s.length - s.loss)

def gaps : List Stage → ℕ
  | [] => 0
  | s :: rest => s.loss + gaps rest

theorem shift {g d r l u : ℕ} (hd : d ≤ g) (h : r < l - d) (le : l ≤ u) :
    u - l + r < u ∧ u - l + r + d < u ∧
    g + (u - l + r) = g - d + (u - l + r + d) := by omega

theorem count {ss : List Stage} {u cap : ℕ} (h : legal ss u cap) :
    (ranks ss u).Pairwise (· < ·) ∧
    (∀ i ∈ ranks ss u, i < cap + u) ∧ u ≤ (ranks ss u).length + gaps ss := by
  induction ss generalizing u cap with
  | nil =>
    change u = 0 at h
    simp [ranks, gaps, h]
  | cons s rest ih =>
    obtain ⟨a,b,c⟩ := h
    obtain ⟨ord,small,many⟩ := ih c
    rw [ranks, gaps, List.pairwise_append, List.length_append, List.length_range']
    refine ⟨⟨ord,?_,?_⟩,?_,by omega⟩
    · exact List.pairwise_lt_range' _ (by decide)
    · intro i hi j hj
      have := small i hi
      rw [List.mem_range'] at hj
      omega
    · intro i hi
      rw [List.mem_append] at hi
      rcases hi with he | he
      · have := small i he
        omega
      · rw [List.mem_range'] at he
        omega

#print axioms shift
#print axioms count
end GridPlateaus
