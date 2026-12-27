import Mathlib.Data.List.Basic

/-! The measurements are consecutive differences after adjoining a known zero
    at each end. A parity pass plus an incorrect output requires two bad votes. -/
namespace NeighborReads

def edges (prev : Bool) : List Bool → List Bool
  | [] => [prev]
  | x :: xs => xor prev x :: edges x xs

def walk (prev : Bool) : List Bool → List Bool
  | [] => []
  | t :: ts => xor prev t :: walk (xor prev t) ts

def parity : List Bool → Bool
  | [] => false
  | t :: ts => xor t (parity ts)

def dist : List Bool → List Bool → ℕ
  | [], _ => 0
  | _, [] => 0
  | x :: xs, y :: ys => (if x = y then 0 else 1) + dist xs ys

theorem edgeCount (x : List Bool) (p : Bool) : (edges p x).length = x.length + 1 := by
  induction x generalizing p with
  | nil => rfl
  | cons y ys ih => simp only [edges, List.length_cons, ih]

theorem syndrome (x : List Bool) (p : Bool) : parity (edges p x) = p := by
  induction x generalizing p with
  | nil => cases p <;> rfl
  | cons y ys ih =>
    simp only [edges, parity, ih]
    cases p <;> cases y <;> rfl

theorem inverse (x : List Bool) (p : Bool) : walk p (edges p x) = x ++ [false] := by
  induction x generalizing p with
  | nil => cases p <;> rfl
  | cons y ys ih =>
    have h : xor p (xor p y) = y := by cases p <;> cases y <;> rfl
    simp only [edges, walk, h, ih, List.cons_append]

private theorem eq_of_zero (u v : List Bool) (len : u.length = v.length)
    (zero : dist u v = 0) : u = v := by
  induction u generalizing v with
  | nil => cases v <;> simp_all
  | cons a u ih =>
    cases v with
    | nil => simp at len
    | cons b v =>
      simp only [List.length_cons, Nat.succ.injEq] at len
      by_cases eq : a = b
      · subst b
        simp [dist] at zero
        rw [ih v len zero]
      · simp [dist, eq] at zero

theorem evenGap (u v : List Bool) (len : u.length = v.length) :
    (u = v) ∨ (parity u ≠ parity v) ∨ 2 ≤ dist u v := by
  induction u generalizing v with
  | nil =>
    cases v
    · exact Or.inl rfl
    · simp at len
  | cons a u ih =>
    cases v with
    | nil => simp at len
    | cons b v =>
      simp only [List.length_cons, Nat.succ.injEq] at len
      rcases ih v len with rfl | diff | far
      · by_cases hab : a = b
        · exact Or.inl (by rw [hab])
        right; left
        cases a <;> cases b <;> cases h : parity u <;> simp_all [parity, h]
      · by_cases hab : a = b
        · right; left
          subst b
          cases a <;> cases hu : parity u <;> cases hv : parity v <;>
            simp_all [parity, hu, hv]
        right; right
        simp only [dist, if_neg hab]
        have nz : dist u v ≠ 0 := fun e => diff (congrArg parity (eq_of_zero u v len e))
        omega
      · right; right; simp only [dist]; omega

/-- No restrictions on dependence between the tentative votes. -/
theorem twoErrors (x votes : List Bool)
    (len : votes.length = x.length + 1) (pass : parity votes = false)
    (wrong : walk false votes ≠ x ++ [false]) :
    2 ≤ dist votes (edges false x) := by
  rw [← edgeCount x false] at len
  rcases evenGap votes (edges false x) len with eq | ne | h
  · exact (wrong (eq ▸ inverse x false)).elim
  · exact (ne (pass.trans (syndrome x false).symm)).elim
  · exact h

#print axioms edgeCount
#print axioms syndrome
#print axioms inverse
#print axioms evenGap
#print axioms twoErrors
end NeighborReads
