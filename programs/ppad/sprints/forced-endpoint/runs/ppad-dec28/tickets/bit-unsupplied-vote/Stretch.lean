import Std

/- Dilation away from the overridden inlet. Shift the horizontal origin
by an integral number of blocks so both indices are natural numbers. -/
namespace BlockImage

def atEdge (d i : Nat) := (i+1)*d-1

theorem step {d : Nat} (hd : 0 < d) (i : Nat) :
    atEdge d i / d = i ∧ (atEdge d i + 1) / d = i+1 := by
  unfold atEdge
  have h : (i+1)*d = i*d + d := by rw [Nat.add_mul, Nat.one_mul]
  have next : (i+1+1)*d = (i+1)*d + d := by rw [Nat.add_mul, Nat.one_mul]
  constructor <;> apply Nat.div_eq_of_lt_le <;> omega

theorem either {d : Nat} (hd : 0 < d) (x : Nat) :
    x / d = (x+1) / d ∨ x = atEdge d (x/d) := by
  have hi : x < (x/d+1)*d := (Nat.div_lt_iff_lt_mul hd).mp (Nat.lt_succ_self (x/d))
  have lo := (Nat.le_div_iff_mul_le hd).mp (Nat.le_refl (x/d))
  by_cases b : x+1 < (x/d + 1)*d
  · left
    exact (Nat.div_eq_of_lt_le (Nat.le_succ_of_le lo) b).symm
  · right
    unfold atEdge
    omega

theorem half {d : Nat} (hd : 0 < d) (i seam : Nat) :
    seam*d ≤ atEdge d i ↔ seam ≤ i := by
  rw [← Nat.le_div_iff_mul_le hd, (step hd i).1]

def sign (a b c : Nat) : Int :=
  if a = b ∨ b = c ∨ c = a then 0 else if (a+1)%3 = b then 1 else -1

def pair (f : Nat → Nat → Nat) (x y : Nat) : Int × Int :=
  (sign (f x y) (f (x+1) y) (f (x+1) (y+1)),
   sign (f x y) (f (x+1) (y+1)) (f x (y+1)))

def stretch (d : Nat) (f : Nat → Nat → Nat) (x y : Nat) :=
  f (x/d) (y/d)

theorem copy {d : Nat} (hd : 0 < d) (f : Nat → Nat → Nat) (i j : Nat) :
    pair (stretch d f) (atEdge d i) (atEdge d j) = pair f i j := by
  simp only [pair,stretch,(step hd i).1,(step hd i).2,(step hd j).1,(step hd j).2]

theorem only {d : Nat} (hd : 0 < d) (f : Nat → Nat → Nat) (x y : Nat)
    (active : pair (stretch d f) x y ≠ (0,0)) :
    x = atEdge d (x/d) ∧ y = atEdge d (y/d) := by
  constructor
  · cases either hd x with
    | inl e => simp [pair,stretch,sign,e] at active
    | inr e => exact e
  · cases either hd y with
    | inl e => simp [pair,stretch,sign,e] at active
    | inr e => exact e

#print axioms step
#print axioms either
#print axioms half
#print axioms copy
#print axioms only
end BlockImage
