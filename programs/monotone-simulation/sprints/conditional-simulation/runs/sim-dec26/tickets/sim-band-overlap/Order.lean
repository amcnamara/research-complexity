import Std

namespace BandOverlap

/- One physical position. a = yes, b = no. Stages are zero based.
   Changes of the bridge itself do not update the remembered bit. -/
def hit (a b : Bool) : Bool := !a && b

def step (t a b : Bool) : Bool := (t && b) || hit a b

def tally (g : Nat → Nat) : Nat → Nat
  | 0 => 0
  | i+1 => tally g i + g i

def mark (a b : Nat → Bool) : Nat → Bool
  | 0 => false
  | i+1 => step (mark a b i) (a i) (b i)

theorem after (a b : Nat → Bool) (i : Nat) :
    mark a b (i+1) = true → b i = true := by
  cases hb : b i <;> simp [mark, step, hit, hb]

theorem before (a b : Nat → Bool) (i : Nat)
    (bridge : ∀ j, j < i → b j = true → a (j+1) = true) :
    mark a b i = true → a i = true := by
  cases i with
  | zero => simp [mark]
  | succ j => exact fun h => bridge j (by omega) (after a b j h)

/-- Natural-number form of the path identity, without signed subtraction. -/
theorem account (a b : Nat → Bool) (k : Nat)
    (bridge : ∀ j, j+1 < k → b j = true → a (j+1) = true) :
    tally (fun i => (hit (a i) (b i)).toNat) k +
        tally (fun i => (mark a b i && b i).toNat) k =
    (mark a b k).toNat + tally (fun i => (mark a b i && a i).toNat) k := by
  induction k with
  | zero => rfl
  | succ j ih =>
    have prev := ih (fun i hi => bridge i (by omega))
    have ok := before a b j (fun i hi => bridge i (by omega))
    have one : (mark a b j).toNat + (hit (a j) (b j)).toNat +
        (mark a b j && b j).toNat =
        (mark a b (j+1)).toNat + (mark a b j && a j).toNat := by
      rw [mark]
      revert ok
      generalize mark a b j = t
      generalize a j = u
      generalize b j = v
      decide +revert
    simp only [tally]
    omega

/-- Count ordered independent pairs. If one output has o ones and z zeros,
    its directed changing edges from all inputs are at most 2r min(o,z). -/
theorem pairCharge (o z r edges : Nat)
    (h : edges ≤ 2*r*min o z) :
    (o+z)*edges ≤ 4*r*(o*z) := by
  have h' : (o+z)*min o z ≤ 2*(o*z) := by
    rw [Nat.add_mul, Nat.two_mul]
    exact Nat.add_le_add (Nat.mul_le_mul_left o (Nat.min_le_right _ _))
      (by rw [Nat.mul_comm o z]; exact Nat.mul_le_mul_left z (Nat.min_le_left _ _))
  calc
    _ ≤ (o+z)*(2*r*min o z) := Nat.mul_le_mul_left _ h
    _ = 2*r*((o+z)*min o z) := by ac_rfl
    _ ≤ 2*r*(2*(o*z)) := Nat.mul_le_mul_left _ h'
    _ = 4*r*(o*z) := by
      rw [← Nat.mul_assoc, Nat.mul_right_comm 2 r 2, Nat.mul_assoc]

#print axioms after
#print axioms before
#print axioms account
#print axioms pairCharge

end BandOverlap
