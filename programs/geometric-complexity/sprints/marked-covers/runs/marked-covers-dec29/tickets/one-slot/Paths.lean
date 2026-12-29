import Twist

/-! Group identities for the four strands and the preferred path calculation. -/
namespace OneSlot
open FramedPeriod FramedPeriod.Laws
local infixl:70 " ⋆ " => Laws.mul
attribute [local simp] assoc idLeft idRight invLeft invRight unmul mulInv
  inverseId inverseProd twice
variable {G : Type} [Laws G]

def carry (a p : G) := inv p ⋆ a ⋆ p

theorem through (a p q : G) : carry (carry a p) q = carry a (p ⋆ q) := by
  simp [carry]

theorem prodCarry (a b p : G) :
    carry a p ⋆ carry b p = carry (a ⋆ b) p := by
  simp [carry]

theorem invCarry (a p : G) : inv (carry a p) = carry (inv a) p := by
  simp [carry]

theorem powCarry (a p : G) (n : Nat) :
    pow (carry a p) n = carry (pow a n) p := by
  induction n with
  | zero => simp [pow, carry]
  | succ n ih => rw [pow, ih, prodCarry, pow]

theorem powInv (a : G) (n : Nat) : inv (pow a n) = pow (inv a) n := by
  induction n with
  | zero => simp [pow]
  | succ n ih => rw [pow, inverseProd, ih, ← powLeft]

theorem sameAxis (a : G) (n : Nat) : carry a (pow a n) = a := by
  have eq : a ⋆ pow a n = pow a n ⋆ a := by rw [← powLeft, pow]
  unfold carry
  rw [assoc, eq, unmul]

@[simp] theorem powUnit (n : Nat) : pow (e : G) n = e := by
  induction n with
  | zero => rfl
  | succ n ih => simp [pow, ih]

-- Signed meridional factor a^(-t) when |t| = n.
def cost (a : G) (neg : Bool) (n : Nat) := pow (if neg then a else inv a) n

theorem costCarry (a p : G) (neg : Bool) (n : Nat) :
    cost (carry a p) neg n = carry (cost a neg n) p := by
  cases neg <;> simp [cost, invCarry, powCarry]

theorem costInv (a : G) (neg : Bool) (n : Nat) :
    inv (cost a neg n) = cost (inv a) neg n := by
  cases neg <;> simp [cost, powInv]

-- D is the prefix of the oriented tour, H the common normalized path.
-- The ordinary meridian is read at the entry going down, at the exit going up.
theorem down (M D H a : G) (neg : Bool) (n : Nat) (ha : a = carry M D) :
    D ⋆ (cost a neg n ⋆ H) = cost M neg n ⋆ (D ⋆ H) := by
  rw [ha, costCarry]
  simp [carry]

theorem up (M D H a : G) (neg : Bool) (n : Nat) (ha : inv a = carry M (D ⋆ inv H)) :
    D ⋆ inv (cost a neg n ⋆ H) = cost M neg n ⋆ (D ⋆ inv H) := by
  rw [inverseProd, costInv, ha, costCarry]
  simp [carry]

structure Four (G : Type) where
  outerLeft : G
  innerLeft : G
  innerRight : G
  outerRight : G
  leftPath : G
  rightPath : G

-- The negative full twists on the left have product b*d. The right
-- conjugator r is the path delivered by the lifted commutators.
def correct (b d c r : G) (j : Nat) : Four G :=
  let l := inv (pow (b ⋆ d) j)
  ⟨carry b l, carry d l, carry (inv d) r, carry c r, l, r⟩

theorem inactive (b c : G) (j : Nat) :
    correct b (inv b) c e j = ⟨b, inv b, b, c, e, e⟩ := by
  simp [correct, carry]

theorem active (x z : G) (j : Nat) :
    let p := pow (x ⋆ z) j
    let b := carry x p
    let c := carry z p
    correct b c c (inv p) j = ⟨x, z, inv z, z, inv p, inv p⟩ := by
  dsimp only [correct]
  rw [prodCarry, sameAxis, invCarry]
  simp only [through, invRight]
  simp [carry]

-- Each list contains one shared path per pair, in tour order.
def paired (firstUp : Bool) : List G → G
  | [] => e
  | a :: t =>
    let z := if firstUp then inv a else a
    z ⋆ inv z ⋆ paired firstUp t

theorem paired_eq (upward : Bool) (t : List G) : paired upward t = e := by
  induction t with
  | nil => rfl
  | cons a t ih => simp [paired, ih]

-- The suffix seam has path one. D occurs first down and last up.
theorem preferred (M D : G) (N : Nat) (pre suf : List G)
    (renamed : carry M D = inv M) :
    pow M (2*N+1) ⋆
      (pow (inv M) (2*N) ⋆
        (D ⋆ M ⋆ paired false suf ⋆ paired true pre ⋆ inv D)) = e := by
  have eq : carry (inv M) D = M := by rw [← invCarry, renamed, twice]
  have inner : D ⋆ M ⋆ inv D = inv M := by
    change carry (inv M) D = _ at eq
    calc
      _ = D ⋆ carry (inv M) D ⋆ inv D := by rw [eq]
      _ = inv M := by simp [carry]
  rw [paired_eq, paired_eq, idRight, idRight, inner, ← powInv, powLeft]
  simp

#print axioms down
#print axioms up
#print axioms inactive
#print axioms active
#print axioms preferred
end OneSlot
