import Std

/- Source comparison only.  Each row is (order, mass in selected types).
   No assumptions about which graphical rows exist are discharged here. -/
namespace BallCounts

structure Row where
  size : Nat
  hits : Nat

def total : List Row → Row
  | [] => ⟨0, 0⟩
  | x :: xs => ⟨x.size + (total xs).size, x.hits + (total xs).hits⟩

def bound : List Row → Nat
  | [] => 0
  | x :: xs => max x.size (bound xs)

theorem below {x : Row} {gs : List Row} (h : x ∈ gs) : x.size ≤ bound gs := by
  induction gs with
  | nil => simp at h
  | cons y ys ih =>
    simp only [List.mem_cons] at h
    rcases h with rfl | mem
    · exact Nat.le_max_left _ _
    · exact Nat.le_trans (ih mem) (Nat.le_max_right _ _)

/-- A finite list of possible generators avoiding the zero-hit face
    gives a uniform lower bound on the hit proportion. -/
theorem hitBound (gs xs : List Row)
    (avoid : ∀ x ∈ gs, 0 < x.size → 0 < x.hits)
    (usingList : ∀ x ∈ xs, x ∈ gs) :
    (total xs).size ≤ bound gs * (total xs).hits := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    have h := usingList x (by simp)
    have tail := ih (fun y hy => usingList y (by simp [hy]))
    have head : x.size ≤ bound gs * x.hits := by
      by_cases z : x.size = 0
      · simp [z]
      · have lower : 1 ≤ x.hits := avoid x h (by omega)
        exact Nat.le_trans (below h) (by simpa using Nat.mul_le_mul_left (bound gs) lower)
    simp only [total, Nat.mul_add]
    exact Nat.add_le_add head tail

/-- Arbitrarily large rows with at most one hit defeat every such list. -/
theorem noFiniteList (occurs : Row → Prop)
    (avoid : ∀ x, occurs x → 0 < x.size → 0 < x.hits)
    (rare : ∀ b, ∃ x, occurs x ∧ b < x.size ∧ x.hits ≤ 1) :
    ¬ ∃ gs : List Row, (∀ y ∈ gs, occurs y) ∧
        ∀ x, occurs x → ∃ xs : List Row, (∀ y ∈ xs, y ∈ gs) ∧ total xs = x := by
  rintro ⟨gs, good, generate⟩
  obtain ⟨x, hx, big, small⟩ := rare (bound gs)
  obtain ⟨xs, used, eq⟩ := generate x hx
  have h := hitBound gs xs (fun y hy => avoid y (good y hy)) used
  rw [eq] at h
  have limit := Nat.le_trans h (Nat.mul_le_mul_left (bound gs) small)
  rw [Nat.mul_one] at limit
  exact Nat.not_lt_of_ge limit big

#print axioms noFiniteList
end BallCounts
