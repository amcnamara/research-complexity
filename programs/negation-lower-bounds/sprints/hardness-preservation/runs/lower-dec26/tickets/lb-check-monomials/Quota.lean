import Levels

/- No monotonicity in the chosen weight splits is assumed.
   Keep the grid and the original off-point score separate. -/
namespace QuotaReview
open Finset ScoreTree

def protect (level b : ℝ) (G : Finset ℕ) (L : ℕ → ℝ) :=
  b ≤ level ∧ ∀ s ∈ G, L s < b

variable {level b : ℝ} {G H : Finset ℕ} {L : ℕ → ℝ}

theorem nested (inc : G ⊆ H) (h : protect level b H L) :
    protect level b G L := ⟨h.1,fun s hs => h.2 s (inc hs)⟩

/-- Select the scale from deterministic numbers alone. A quota
    equal to a chain level goes to the activation branch. -/
theorem select (no : ¬ protect level b G L) :
    level < b ∨ ∃ s ∈ G, b ≤ L s := by
  by_cases high : level < b
  · exact Or.inl high
  right
  by_contra fail
  exact no ⟨le_of_not_gt high,fun s hs => lt_of_not_ge fun h => fail ⟨s,hs,h⟩⟩

variable {X : Type} [DecidableEq X] {P : Score X}
    {E R A Z : Finset X} {p x : X} {l : ℝ} {u : X → ℝ}
    {sparse forced : Prop} {s : ℕ}

theorem reserved (tr : Trace E R P Z A l u) (hp : p ∈ A) (ne : p ≠ x)
    (safe : protect (l + u p) b G L) (hs : s ∈ G)
    (ch : Chain E R sparse forced (fun W => P (W.erase p)) (L s))
    (thin : sparse) : Good E R x P b := by
  have off := (chain_level ch).1 thin
  exact ⟨Z,A,l,u,tr,Or.inl ⟨p,hp,ne,safe.1,off.trans_lt (safe.2 s hs)⟩⟩

theorem activated (tr : Trace E R P Z A l u) (mono : Monotone P)
    (solo : p ∈ Z → ∀ v ∈ Z, v ∈ E → v = p)
    (enough : b ≤ L s)
    (ch : Chain E R sparse forced (fun W => P (W.erase p)) (L s))
    (on : forced) : Good E R p P b := by
  have low : b ≤ P (R.erase p) := enough.trans ((chain_level ch).2 on)
  exact ⟨Z,A,l,u,tr,Or.inr ⟨solo,fun _ => Or.inl (low.trans (mono (erase_subset p R)))⟩⟩

theorem direct (tr : Trace E R P Z A l u)
    (solo : x ∈ Z → ∀ v ∈ Z, v ∈ E → v = x)
    (ok : x ∈ A → l + u x < b ∨ ∃ v ∈ A, v ∈ R ∧ u x ≤ u v) :
    Good E R x P b :=
  ⟨Z,A,l,u,tr,Or.inr ⟨solo,fun hx => Or.inr (ok hx)⟩⟩

/-- Simultaneous accounting of the branching bounds and tail scales.
    n i counts the nodes at depth i in one slot. -/
theorem depth (D r : ℕ) (n scale : ℕ → ℕ)
    (one : n 0 = 1) (start : scale 0 = D)
    (next : ∀ i, scale (i+1) = scale i * scale i)
    (branch : ∀ i, n (i+1) ≤ n i * (r * scale i)) (i : ℕ) :
    D * n i ≤ r^i * scale i := by
  induction i with
  | zero => simp [start,one]
  | succ i ih =>
    calc
      _ ≤ D * (n i * (r * scale i)) := Nat.mul_le_mul_left _ (branch i)
      _ = D * n i * (r * scale i) := (Nat.mul_assoc _ _ _).symm
      _ ≤ r^i * scale i * (r * scale i) := Nat.mul_le_mul_right _ ih
      _ = r^(i+1) * scale (i+1) := by
        rw [pow_succ,next]
        simp only [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm]

#print axioms nested
#print axioms select
#print axioms reserved
#print axioms activated
#print axioms direct
#print axioms depth
end QuotaReview
