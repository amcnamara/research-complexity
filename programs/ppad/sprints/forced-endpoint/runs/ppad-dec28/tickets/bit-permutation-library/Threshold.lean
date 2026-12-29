import Std

/-! Finite threshold step in entropy.md.
A row which does not pass has value zero. A column which does not
pass has a value above all ordinary ranks. Lists may contain repetitions.
Inversions use the product distribution, independently resampling the
two ends. No approximate independence is assumed in this counting step. -/
namespace MatchingLabels

def above (h : Nat) : List Nat → Nat
  | [] => 0
  | x :: xs => (if h < x then 1 else 0) + above h xs

def below (h : Nat) : List Nat → Nat
  | [] => 0
  | y :: ys => (if y < h then 1 else 0) + below h ys

def inversions (xs : List Nat) : List Nat → Nat
  | [] => 0
  | y :: ys => above y xs + inversions xs ys

theorem tail_antitone (a b : Nat) (le : a ≤ b) (xs : List Nat) :
    above b xs ≤ above a xs := by
  induction xs with
  | nil => simp [above]
  | cons x xs ih =>
    simp only [above]
    split <;> split <;> omega

theorem cross (xs ys : List Nat) (h : Nat) :
    above h xs * below (h+1) ys ≤ inversions xs ys := by
  induction ys with
  | nil => simp [below, inversions]
  | cons y ys ih =>
    rw [inversions, below, Nat.mul_add]
    apply Nat.add_le_add _ ih
    split
    · rw [Nat.mul_one]
      apply tail_antitone
      omega
    · simp

private theorem thresholdStep (xs ys : List Nat) (d a M : Nat)
    (ok : d * above M xs ≤ a) :
    ∃ h ≤ M, d * above h xs ≤ a ∧ a * below h ys ≤ d * inversions xs ys := by
  induction M with
  | zero =>
    have h : below 0 ys = 0 := by
      induction ys with
      | nil => rfl
      | cons y ys ih => simp [below, ih]
    exact ⟨0, Nat.le_refl _, ok, by simp [h]⟩
  | succ m ih =>
    by_cases prev : d * above m xs ≤ a
    · obtain ⟨h, le, small, inv⟩ := ih prev
      exact ⟨h, by omega, small, inv⟩
    · refine ⟨m+1, Nat.le_refl _, ok, ?_⟩
      apply Nat.le_trans (Nat.mul_le_mul_right _ (show a ≤ d * above m xs by omega))
      rw [Nat.mul_assoc]
      exact Nat.mul_le_mul_left _ (cross xs ys m)

theorem threshold (xs ys : List Nat) (d a M : Nat)
    (top : ∀ x ∈ xs, x ≤ M) :
    ∃ h ≤ M, d * above h xs ≤ a ∧ a * below h ys ≤ d * inversions xs ys := by
  have empty : above M xs = 0 := by
    induction xs with
    | nil => rfl
    | cons x xs ih =>
      have hx := top x (by simp)
      have ht := ih fun z hz => top z (List.mem_cons_of_mem _ hz)
      simp [above, Nat.not_lt.mpr hx, ht]
  apply thresholdStep
  simp [empty]

theorem matched (row col h : Nat) (eq : row = col)
    (hi : ¬ h < row) (lo : ¬ col < h) : row = h := by omega

#print axioms cross
#print axioms threshold
#print axioms matched
end MatchingLabels
