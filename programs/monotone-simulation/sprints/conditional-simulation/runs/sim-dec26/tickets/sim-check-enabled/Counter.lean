import Std

namespace Enabled

/-- Little-endian interpretation, retaining every final carry. -/
def val : List Bool → Nat
  | [] => 0
  | x :: xs => x.toNat + 2 * val xs

/-- An allowed record names a sum bit and a carry for three input bits.
    This relation uses only equality of their integer values. -/
inductive Ripple : List Bool → List Bool → Bool → List Bool → Prop
  | last (c) : Ripple [] [] c [c]
  | step {a b c s d : Bool} {xs ys zs : List Bool}
      (localEq : a.toNat + b.toNat + c.toNat = s.toNat + 2*d.toNat)
      (next : Ripple xs ys d zs) : Ripple (a :: xs) (b :: ys) c (s :: zs)

theorem sumBits {xs ys zs : List Bool} {c : Bool} (ok : Ripple xs ys c zs) :
    zs.length = xs.length + 1 ∧ val zs = val xs + val ys + c.toNat := by
  induction ok with
  | last => simp [val]
  | step localEq _ ih =>
    simp only [List.length_cons, val]
    omega

theorem extendBits (xs ys : List Bool) (c : Bool) (eq : xs.length = ys.length) :
    ∃ zs, Ripple xs ys c zs := by
  induction xs generalizing ys c with
  | nil =>
    cases ys with
    | nil => exact ⟨_, Ripple.last c⟩
    | cons => simp at eq
  | cons a xs ih =>
    cases ys with
    | nil => simp at eq
    | cons b ys =>
      let d := (a && b) || (b && c) || (a && c)
      let s := xor a (xor b c)
      have localEq : a.toNat + b.toNat + c.toNat = s.toNat + 2*d.toNat := by
        unfold s d
        cases a <;> cases b <;> cases c <;> decide
      obtain ⟨zs, ok⟩ := ih ys d (by simpa using eq)
      exact ⟨_, Ripple.step localEq ok⟩

theorem canonical {xs ys : List Bool}
    (len : xs.length = ys.length) (value : val xs = val ys) : xs = ys := by
  induction xs generalizing ys with
  | nil => simpa using len.symm
  | cons a xs ih =>
    cases ys with
    | nil => simp at len
    | cons b ys =>
      simp only [val] at value
      have same : a = b := by
        cases a <;> cases b <;> simp [Bool.toNat] at value ⊢ <;> omega
      subst b
      exact congrArg (List.cons a) (ih (by simpa using len) (by omega))

inductive Tree : Nat → Type
  | leaf : Bool → Tree 0
  | join {p} : Tree p → Tree p → Tree (p+1)

def pop : {p : Nat} → Tree p → Nat
  | _, .leaf b => b.toNat
  | _, .join l r => pop l + pop r

/-- The two child words feed a chain of records, starting at carry zero. -/
inductive Realizes : {p : Nat} → Tree p → List Bool → Prop
  | leaf (b) : Realizes (.leaf b) [b]
  | join {p} {l r : Tree p} {xs ys zs : List Bool}
      (left : Realizes l xs) (right : Realizes r ys)
      (sum : Ripple xs ys false zs) : Realizes (.join l r) zs

theorem sound {p} {t : Tree p} {xs} (ok : Realizes t xs) :
    xs.length = p+1 ∧ val xs = pop t := by
  induction ok with
  | leaf => simp [pop, val]
  | join _ _ sum l r =>
    obtain ⟨len, valEq⟩ := sumBits sum
    simp only [pop]
    rw [show false.toNat = 0 from rfl, Nat.add_zero] at valEq
    omega

theorem complete {p} (t : Tree p) : ∃ xs, Realizes t xs := by
  induction t with
  | leaf b => exact ⟨_, Realizes.leaf b⟩
  | join _ _ l r =>
    obtain ⟨xs, hx⟩ := l
    obtain ⟨ys, hy⟩ := r
    obtain ⟨zs, ok⟩ := extendBits xs ys false ((sound hx).1.trans (sound hy).1.symm)
    exact ⟨_, Realizes.join hx hy ok⟩

/-- Filtering the root records to the prescribed output word is exact. -/
theorem count {p} (t : Tree p) (target : List Bool) (len : target.length = p+1) :
    Realizes t target ↔ pop t = val target := by
  constructor
  · exact fun h => (sound h).2.symm
  · intro eq
    obtain ⟨xs, ok⟩ := complete t
    have same := canonical ((sound ok).1.trans len.symm) ((sound ok).2.trans eq)
    exact same ▸ ok

#print axioms sumBits
#print axioms extendBits
#print axioms canonical
#print axioms sound
#print axioms complete
#print axioms count
end Enabled
