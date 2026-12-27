import Std

/- Local checks and the orbit lift arithmetic used in prefix.md. -/
namespace ActivePrefix

def bit (c : Bool) : Nat := if c then 1 else 0
def digit (c : Bool) (x : Nat) : Nat := (x + bit c) % 4
def finalBit (c : Bool) (x : Nat) : Bool :=
  let y := digit c x
  if y == 0 then c else y == 2

theorem total : ∀ c : Bool,
    bit (finalBit c 0) + bit (finalBit c 1) + bit (finalBit c 2) +
      bit (finalBit c 3) = 1 + bit c := by decide

/-- Scan x with the supplied activation bits in order. -/
def advance (x : Nat) : List Bool → Nat
  | [] => x % 4
  | c :: rest => advance (digit c x) rest

theorem move (x : Nat) (bs : List Bool) :
    advance x bs = (x + (bs.map bit).sum) % 4 := by
  induction bs generalizing x with
  | nil => simp [advance]
  | cons c cs ih =>
    rw [advance, ih]
    simp only [List.map_cons, List.sum_cons, digit, ← Nat.add_assoc, Nat.mod_add_mod]

theorem periods (a p : Nat) (h : 3*a = p+1) (m : p%4 = 0) :
    3*(p+a) = 4*p+1 ∧ a%4 = 3 ∧
    (a%4 ≠ 0 ∧ (2*a)%4 ≠ 0 ∧ (3*a)%4 ≠ 0 ∧ (4*a)%4 = 0) := by
  omega

/-- After passing from the quotient by the second kernel to the
    common quotient, the two assignments agree on digit 2 as well.
    The three edge identities then identify all letters. -/
theorem quotient_collapse {G : Type} (mul : G → G → G) (e x y z t h : G)
    (rid : ∀ a, mul a e = a) (lid : ∀ a, mul e a = a)
    (cancel : ∀ a b c, mul a b = mul a c → b = c)
    (two : mul t h = t) (zero : x = mul h y)
    (second : t = mul h z) (third : mul z h = mul h x) :
    x = y ∧ t = y ∧ z = y := by
  have he := cancel t h e (two.trans (rid t).symm)
  subst h
  rw [lid] at zero second
  rw [rid, lid] at third
  exact ⟨zero, second.trans (third.trans zero), third.trans zero⟩

#print axioms total
#print axioms move
#print axioms periods
#print axioms quotient_collapse
end ActivePrefix
