import CslibFrontier.Computability.Circuit.Boolean.Inversion.Decrease

/-!
The finite part of the threshold comparison. All functions have one Boolean output.
No assumption about the circuit cost of a chain predicate is made here.
-/

open Cslib Cslib.Circuits.Boolean Cslib.BitString

namespace Boundary
noncomputable section

variable {n : ℕ} (f : BitString n → Bool)

def rounded (x : BitString n) := (weight x + 1 - (f x).toNat) / 2

def shifted (h : ℕ) (x : BitString n) := max (rounded f x - h) (decreaseTo f x)

theorem tally {x y : BitString n} (le : x ≤ y) :
    2 * (if f x ≤ f y then 0 else 1) + (f y).toNat + weight x ≤ weight y + (f x).toNat := by
  rcases (monotone_weight le).lt_or_eq with lt | eq
  · cases f x <;> cases f y <;> simp [Bool.le_iff_imp] <;> omega
  · rw [eq_of_le_of_weight_eq le eq]
    simp [Nat.add_comm]

theorem chain_bound (y x : BitString n) (xs : List (BitString n))
    (inc : (x :: xs).IsChain (· ≤ ·)) (cap : ∀ z ∈ x :: xs, z ≤ y) :
    2 * chainDecrease f (x :: xs) + (f y).toNat + weight x ≤ weight y + (f x).toNat := by
  induction xs generalizing x with
  | nil =>
    have h := tally f (cap x (by simp))
    simp only [chainDecrease]
    omega
  | cons z zs ih =>
    obtain ⟨le, tail⟩ := List.isChain_cons_cons.mp inc
    have rest := ih z tail (fun u hu => cap u (by simp [hu]))
    have first := tally f le
    rw [chainDecrease]
    split_ifs at * <;> omega

theorem below (x : BitString n) : decreaseTo f x ≤ rounded f x := by
  have bx : (f x).toNat ≤ 1 := by cases f x <;> decide
  unfold decreaseTo
  apply csSup_le
  · exact ⟨0, [], List.IsChain.nil, by simp, rfl⟩
  rintro d ⟨xs, inc, cap, rfl⟩
  cases xs with
  | nil => exact Nat.zero_le _
  | cons z zs =>
    have bz : (f z).toNat ≤ 1 := by cases f z <;> decide
    have h := chain_bound f x z zs inc cap
    unfold rounded
    omega

theorem rank (h : ℕ) : IsDescentRank id f (shifted f h) := by
  have d := isDescentRank_decreaseTo f
  have pair (x y : BitString n) (le : x ≤ y) :
      shifted f h x ≤ shifted f h y ∧ (shifted f h x = shifted f h y → f x ≤ f y) := by
    have a := d.monotone le
    have b := d.preserves_eq le
    have c := tally f le
    unfold shifted rounded
    cases hx : f x <;> cases hy : f y <;> simp [hx, hy, Bool.le_iff_imp] at * <;> omega
  exact ⟨fun {_ _} le => (pair _ _ le).1, fun {_ _} le => (pair _ _ le).2⟩

/-- h = 1 includes n = 2M, where the lower budget is F(n) - 2. -/
theorem fit {M h : ℕ} (positive : 1 ≤ h) (length : n + 2 ≤ 2 * M + 2 * h)
    (feasible : decrease f < M) (x : BitString n) :
    shifted f h x < M ∧
    weight x ≤ 2 * shifted f h x + (f x).toNat + 2 * h ∧
    2 * shifted f h x + (f x).toNat ≤ weight x + 1 := by
  have a := below f x
  have b := decreaseTo_le_decrease f x
  have c := weight_le_length x
  have bit : (f x).toNat ≤ 1 := by cases f x <;> decide
  unfold shifted
  unfold rounded at *
  omega

#print axioms tally
#print axioms chain_bound
#print axioms below
#print axioms rank
#print axioms fit

end
end Boundary
