import Std

/- A block spans the closed interval of positions of the proof head
   over the transitions producing that block, including both endpoints.
   A hit at k uses the edge between k-1 and k. The edge at 0 is unused. -/
namespace CubicBlocks

structure Span where
  lo : Nat
  hi : Nat

def pivot : List Span → Nat
  | [] => 0
  | x :: xs => max x.lo (pivot xs)

theorem below {xs : List Span} {a : Span} (h : a ∈ xs) :
    a.lo ≤ pivot xs := by
  induction xs with
  | nil => simp at h
  | cons x xs ih =>
    rw [pivot]
    rcases List.mem_cons.mp h with e | t
    · exact e ▸ Nat.le_max_left x.lo (pivot xs)
    · exact Nat.le_trans (ih t) (Nat.le_max_right _ _)

theorem above {xs : List Span} {b : Nat} (h : ∀ x ∈ xs, x.lo ≤ b) :
    pivot xs ≤ b := by
  induction xs with
  | nil => exact Nat.zero_le b
  | cons x xs ih =>
    rw [pivot]
    exact Nat.max_le.mpr ⟨h x (by simp), ih (fun y t => h y (by simp [t]))⟩

def hit (x : Span) (k : Nat) : Nat :=
  if x.lo < k ∧ k ≤ x.hi then 1 else 0

def hits (k : Nat) : List Span → Nat
  | [] => 0
  | x :: xs => hit x k + hits k xs

theorem charge {p : Nat} {xs : List Span}
    (cover : ∀ x ∈ xs, x.lo ≤ p ∧ p ≤ x.hi ∧ x.lo < x.hi) :
    xs.length ≤ hits p xs + hits (p+1) xs := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have a := cover x (by simp)
    have b := ih (fun y t => cover y (by simp [t]))
    have c : 1 ≤ hit x p + hit x (p+1) := by
      unfold hit
      split <;> split <;> omega
    rw [List.length_cons, hits, hits]
    omega

theorem splitBlocks {xs : List Span} {h : Nat}
    (valid : ∀ x ∈ xs, x.lo ≤ x.hi)
    (budget : ∀ k, hits k xs ≤ h)
    (many : 2*h < xs.length) :
    (∃ x ∈ xs, x.lo = x.hi) ∨ (∃ x ∈ xs, ∃ y ∈ xs, x.hi < y.lo) := by
  apply Classical.byContradiction
  intro bad
  have cover : ∀ x ∈ xs, x.lo ≤ pivot xs ∧ pivot xs ≤ x.hi ∧ x.lo < x.hi := by
    intro x hx
    refine ⟨below hx, above ?_, ?_⟩
    · intro y hy
      exact Nat.le_of_not_gt (fun e => bad (.inr ⟨x, hx, y, hy, e⟩))
    · exact Nat.lt_of_le_of_ne (valid x hx) (fun e => bad (.inl ⟨x, hx, e⟩))
  have a := charge cover
  have b := budget (pivot xs)
  have c := budget (pivot xs + 1)
  omega

#print axioms splitBlocks
end CubicBlocks
