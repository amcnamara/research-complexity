import Mathlib.Data.Nat.Sqrt

namespace SlackRanks

-- Ranks are zero-based. These inductive predicates model the least
-- relations closed under the two rules in each definition.
inductive Match (m n : Nat) : Nat → Nat → Prop where
  | seed (left : 0 < m) (right : 0 < n) : Match m n 0 0
  | step {i j : Nat} (old : Match m n i j) (left : i+1 < m)
      (right : j+1 < n) : Match m n (i+1) (j+1)

theorem matched {m n i j : Nat} :
    Match m n i j ↔ i < m ∧ j < n ∧ i = j := by
  constructor
  · intro p
    induction p with
    | seed => omega
    | step _ _ _ ih => omega
  · rintro ⟨left,right,rfl⟩
    induction i with
    | zero => exact Match.seed left right
    | succ i ih => exact Match.step (ih (by omega) (by omega)) left right

def fits (m n : Nat) := m = 0 ∨ ∃ j, Match m n (m-1) j

theorem fits_iff {m n : Nat} : fits m n ↔ m ≤ n := by
  unfold fits
  simp only [matched]
  constructor
  · rintro (h|⟨j,h⟩) <;> omega
  · intro h
    by_cases z : m = 0
    · exact .inl z
    · exact .inr ⟨m-1, by omega⟩

inductive Keep (len : Nat) : Nat → Prop where
  | first (pos : 0 < len) : Keep len 0
  | next {i : Nat} (old : Keep len i) (inside : i+2 < len) : Keep len (i+2)

/-- The selected entries are indexed bijectively by k below ceil(len/2). -/
theorem kept {len i : Nat} :
    Keep len i ↔ ∃ k, k < (len+1)/2 ∧ i = 2*k := by
  constructor
  · intro p
    induction p with
    | first pos => exact ⟨0, by omega⟩
    | next _ _ ih =>
      obtain ⟨k,hk,e⟩ := ih
      exact ⟨k+1,by omega⟩
  · rintro ⟨k,hk,rfl⟩
    induction k with
    | zero => exact Keep.first (by omega)
    | succ k ih =>
      rw [Nat.mul_succ]
      exact Keep.next (ih (by omega)) (by omega)

def unmatched (u v : Nat) := (u-v)+(v-u)
def threshold (n : Nat) := max 1 ((n+1)/2 - n.sqrt)

theorem exact (u v : Nat) :
    (0 < u ∧ 0 < v ∧ fits (((unmatched u v+1)/2)^2) (u+v)) ↔
      threshold (u+v) ≤ min u v := by
  rw [fits_iff, ← Nat.le_sqrt']
  unfold threshold unmatched
  omega

-- Zero and the vote inequality needed for the packing estimate.
theorem rejects_zero : ¬threshold 0 ≤ min 0 0 := by decide

theorem floorBound {b n : Nat} (le : b ≤ n) (ok : threshold n ≤ min b (n-b)) :
    0 < b ∧ 0 < n-b ∧ n ≤ 2*b + 2*n.sqrt := by
  unfold threshold at ok
  omega

#print axioms matched
#print axioms fits_iff
#print axioms kept
#print axioms exact
#print axioms rejects_zero
#print axioms floorBound
end SlackRanks
