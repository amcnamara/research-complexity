import Std

namespace BandReveal

def sum (n : Nat) (f : Nat → Nat) : Nat :=
  match n with
  | 0 => 0
  | m+1 => sum m f + f m

theorem mono (n : Nat) {f g : Nat → Nat} (h : ∀ i, f i ≤ g i) :
    sum n f ≤ sum n g := by
  induction n with
  | zero => exact Nat.le_refl 0
  | succ m ih => exact Nat.add_le_add ih (h m)

theorem add (n : Nat) (f g : Nat → Nat) :
    sum n (fun i => f i + g i) = sum n f + sum n g := by
  induction n with
  | zero => rfl
  | succ m ih => simp only [sum]; omega

theorem mul (n c : Nat) (f : Nat → Nat) :
    sum n (fun i => c * f i) = c * sum n f := by
  induction n with
  | zero => simp [sum]
  | succ m ih => simp only [sum, ih, Nat.mul_add]

theorem con (n c : Nat) : sum n (fun _ => c) = n * c := by
  induction n with
  | zero => simp [sum]
  | succ m ih => simp only [sum, ih, Nat.succ_mul]

theorem two (x y : Nat) : 2*(x*y) ≤ x*x + y*y := by
  suffices h : ∀ a b : Nat, a ≤ b → 2*(a*b) ≤ a*a + b*b by
    rcases Nat.le_total x y with lt | gt
    · exact h x y lt
    · rw [Nat.mul_comm x y, Nat.add_comm]; exact h y x gt
  intro a b h
  obtain ⟨t,rfl⟩ := Nat.exists_eq_add_of_le h
  simp only [Nat.add_mul, Nat.mul_add, Nat.mul_comm t a, Nat.two_mul]
  omega

/-- For equally weighted child cells with a common probability denominator,
    revealing the child never decreases the averaged squared mean. -/
theorem squares (n : Nat) (f : Nat → Nat) :
    sum n f * sum n f ≤ n * sum n (fun i => f i * f i) := by
  have row : ∀ i, 2*(f i * sum n f) ≤ n*(f i * f i) + sum n (fun j => f j * f j) := by
    intro i
    have h := mono n (fun j => two (f i) (f j))
    rw [mul, mul, add, con] at h
    exact h
  have h := mono n row
  simp only [Nat.mul_comm (f _) (sum n f)] at h
  rw [mul, mul, add, mul, con] at h
  omega

/-- A single chronological pass for any fixed set of delayed draws.
    E i is the energy at the start of stage i, or the final output
    at index k. All quantities share a common integer scale. -/
theorem pass (k budget error : Nat) (gain E : Nat → Nat)
    (step : ∀ i, i < k → E i + gain i ≤ E (i+1) + error)
    (cap : E k ≤ budget) : sum k gain ≤ budget + k*error := by
  have grow : ∀ j, j ≤ k → E 0 + sum j gain ≤ E j + j * error := by
    intro j
    induction j with
    | zero => simp [sum]
    | succ j ih =>
      intro hj
      have prev := ih (by omega)
      have now := step j hj
      simp only [sum, Nat.succ_mul]
      omega
  have h := grow k (by omega)
  omega

#print axioms squares
#print axioms pass

end BandReveal
