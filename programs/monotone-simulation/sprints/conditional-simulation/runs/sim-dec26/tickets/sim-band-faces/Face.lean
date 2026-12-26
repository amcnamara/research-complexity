import Std

namespace BandFaces

/- The indices 0 through k are the distinct keys retained on one
   nonempty face, in order. r is the original promised rank. -/
def drops (f : Nat → Bool) : Nat → Nat
  | 0 => 0
  | i+1 => drops f i + if f i = true ∧ f (i+1) = false then 1 else 0

/-- A yes below l or a no above h would break this argument.
    A no below l or a yes above h is allowed. -/
theorem clipped (r : Nat → Nat) (f : Nat → Bool) (l h k : Nat)
    (ordered : ∀ i, i < k → r i ≤ r (i+1))
    (strict : ∀ i, i < k → f i = true → f (i+1) = false → r i < r (i+1))
    (yes : ∀ i, i ≤ k → f i = true → l ≤ r i)
    (no : ∀ i, i ≤ k → f i = false → r i ≤ h) :
    drops f k ≤ min (r k - l) (h - l) := by
  induction k with
  | zero => simp [drops]
  | succ i ih =>
    have old := ih (fun j hj => ordered j (by omega))
      (fun j hj => strict j (by omega)) (fun j hj => yes j (by omega))
      (fun j hj => no j (by omega))
    have rise := ordered i (by omega)
    rw [drops]
    split
    · rename_i hdrop
      have low := yes i (by omega) hdrop.1
      have high := no (i+1) (by omega) hdrop.2
      have lt := strict i (by omega) hdrop.1 hdrop.2
      omega
    · omega

theorem loss (r : Nat → Nat) (f : Nat → Bool) (u v k M : Nat)
    (room : u + v + 1 ≤ M)
    (ordered : ∀ i, i < k → r i ≤ r (i+1))
    (strict : ∀ i, i < k → f i = true → f (i+1) = false → r i < r (i+1))
    (yes : ∀ i, i ≤ k → f i = true → u ≤ r i)
    (no : ∀ i, i ≤ k → f i = false → r i + v < M) :
    drops f k + 1 + u + v ≤ M := by
  have cap : ∀ i, i ≤ k → f i = false → r i ≤ M-1-v := by
    intro i hi lab
    have z := no i hi lab
    omega
  have h := clipped r f u (M-1-v) k ordered strict yes cap
  omega

/- Natural offsets for the full weight interval and its mixed part.
   At central native weights the mixed part is the whole interval. -/
theorem reserve (a b c e L d down up : Nat) (ab : a ≤ b)
    (ac : a ≤ c) (eb : e ≤ b)
    (small : a ≤ L) :
    (∃ z : Nat, L ≤ z+a ∧ z+b < L+d ∧
       L+down ≤ z+c ∧ z+e+up < L+d) ↔
      b-a+1 + (down-(c-a)) + (up-(b-e)) ≤ d := by
  constructor
  · rintro ⟨_, _, _, _, _⟩
    omega
  · intro h
    refine ⟨L-a+(down-(c-a)), ?_⟩
    omega

/-- Where the two labels overlap, the same offset fits the product. -/
theorem box (L d z down up c e g i j : Nat)
    (lo : L+down ≤ z+c) (hi : z+e+up < L+d) (cg : c ≤ g)
    (ge : g ≤ e) (ii : i ≤ down) (jj : j ≤ up) :
    L ≤ z+g+j-i ∧ z+g+j-i < L+d := by omega

#print axioms clipped
#print axioms loss
#print axioms reserve
#print axioms box

end BandFaces
