import Mathlib.Data.List.Pairwise
import Mathlib.Data.List.Flatten
import Mathlib.Algebra.BigOperators.Group.List.Basic

/-! A single triangular length bound pays for the whole sequence of removals. -/

namespace Header

variable {X Z : Type} {P : X → Z → Prop}

def Miss (P : X → Z → Prop) (a b : X × Z) : Prop := ¬ P a.1 b.2

def Triangle (P : X → Z → Prop) (w : List (X × Z)) : Prop :=
  (∀ a ∈ w, P a.1 a.2) ∧ w.Pairwise (Miss P)

def Later (P : X → Z → Prop) (u v : List (X × Z)) : Prop :=
  ∀ a ∈ u, ∀ b ∈ v, Miss P a b

theorem join {W : List (List (X × Z))}
    (localLists : ∀ w ∈ W, Triangle P w)
    (order : W.Pairwise (Later P)) : Triangle P W.flatten := by
  constructor
  · intro a ha
    obtain ⟨w, hw, h⟩ := List.mem_flatten.mp ha
    exact (localLists w hw).1 a h
  · induction W with
    | nil => simp
    | cons u W ih =>
      obtain ⟨front, rest⟩ := List.pairwise_cons.mp order
      rw [List.flatten_cons, List.pairwise_append]
      refine ⟨(localLists u (by simp)).2, ih ?_ rest, ?_⟩
      · intro w hw
        exact localLists w (List.mem_cons_of_mem _ hw)
      · intro a ha b hb
        obtain ⟨v, hv, hb'⟩ := List.mem_flatten.mp hb
        exact front v hv a ha b hb'

/-- `p ≤ 2*b*H*m` follows from the cutoff on removal. The second numerical
    premise includes the upward rounding in the chosen band. -/
theorem charge {W : List (List (X × Z))} {p b H R : ℕ}
    (cost : List (X × Z) → ℕ)
    (cap : ∀ w, Triangle P w → w.length ≤ R)
    (localLists : ∀ w ∈ W, Triangle P w)
    (order : W.Pairwise (Later P))
    (large : ∀ w ∈ W, p ≤ 2 * (b * H * w.length))
    (rounding : ∀ w ∈ W, p * cost w ≤ 4 * (b * H * w.length) + p) :
    p * (W.map cost).sum ≤ 6 * (b * H * R) := by
  have total := cap _ (join localLists order)
  rw [List.length_flatten] at total
  refine Nat.le_trans ?_ (Nat.mul_le_mul_left 6 (Nat.mul_le_mul_left (b * H) total))
  clear cap total localLists order
  induction W with
  | nil => simp
  | cons w W ih =>
    have first : p * cost w ≤ 6 * (b * H * w.length) := by
      have := large w (by simp)
      have := rounding w (by simp)
      omega
    have rest := ih (fun v hv => large v (List.mem_cons_of_mem _ hv))
      (fun v hv => rounding v (List.mem_cons_of_mem _ hv))
    simp only [List.map_cons, List.sum_cons, Nat.mul_add]
    exact Nat.add_le_add first rest

#print axioms join
#print axioms charge

end Header
