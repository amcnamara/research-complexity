import Mathlib.Tactic

namespace JointSelector

/-- Read the early target from a common prefix. At each such prefix
the ordinary producer vector is the displayed one except at the hit. -/
theorem identify {ι : Type} [DecidableEq ι] (w : ι → Bool) (p q : ι)
    (c : Bool) (hp : w p = c) (hq : w q = c)
    (dom : ∀ i, (if i = p then !c else w i) ≤
                (if i = q then !c else w i)) : p = q := by
  by_contra ne
  have first := dom p
  have other := dom q
  simp only [if_pos rfl, if_neg ne, if_neg (Ne.symm ne), hp, hq] at first other
  cases c
  · exact (by decide : ¬ (true ≤ false)) first
  · exact (by decide : ¬ (true ≤ false)) other

/-- Split the fixed width g between the quotient and optional identities. -/
theorem mask (P x B h z : ℕ) (hx : x ≤ P) (hB : 0 < B) (hz : z ≤ h) :
    let y := x + (P - B*(x/B)) + z
    P ≤ y ∧ y < P + (B+h) := by
  have dvd := Nat.mod_add_div x B
  have rem := Nat.mod_lt x hB
  dsimp only
  omega

def gated (special regular src : Bool) (fixed : Option Bool) : Bool :=
  (!special && regular) || (special && fixed.getD src)

/-- Replacing the source occurrence does not change the regular producer. -/
theorem regular (input src : Bool) (fixed : Option Bool) :
    gated false input src fixed = input := by
  simp [gated]

theorem special (input c src : Bool) :
    (!gated true input src (some c)) = !c ∧
    (!gated true input (!src) none) = src := by
  simp [gated]

/-- Fold positive threshold comparisons right to left, even with
independent suffixes. The empty suffix is a tie. -/
def cmp (strict : Bool) : List (Bool × Bool) → Bool
  | [] => !strict
  | (b, a) :: tail => if a then b && cmp strict tail else b || cmp strict tail

def shared (pre : List Bool) : List (Bool × Bool) := pre.map (fun b => (b,b))

theorem tiedPrefix (pre : List Bool) (tail : List (Bool × Bool)) (strict : Bool) :
    cmp strict (shared pre ++ tail) = cmp strict tail := by
  induction pre with
  | nil => rfl
  | cons b pre ih =>
    cases b <;> simp [shared, cmp] at ih ⊢ <;> exact ih

def decision (pairs : List (Bool × Bool)) (W : Bool) : Bool :=
  cmp true pairs || (cmp false pairs && W)

theorem ordinary (pre : List Bool) (W : Bool) :
    decision (shared pre) W = W := by
  have eq (s : Bool) : cmp s (shared pre) = !s := by
    simpa [cmp] using tiedPrefix pre [] s
  simp [decision, eq]

theorem firstClamp (pre : List Bool) (c W : Bool) (tail : List (Bool × Bool)) :
    decision (shared pre ++ (c, !c) :: tail) W = c := by
  cases c <;> simp [decision, tiedPrefix, cmp]

/-- Optional branch counting effective zero replacements in bin u. -/
theorem limited {ι : Type} (S : Finset ι) (isZero : ι → Prop) [DecidablePred isZero]
    (t : ℕ) (small : S.card ≤ t) :
    ¬ t + 1 ≤ (S.filter isZero).card := by
  have sub := Finset.card_filter_le S isZero
  omega

#print axioms identify
#print axioms mask
#print axioms regular
#print axioms special
#print axioms tiedPrefix
#print axioms ordinary
#print axioms firstClamp
#print axioms limited
end JointSelector
