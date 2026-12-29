import Mathlib.Data.Fintype.Prod

/- One contiguous interval. A private name has all occurrences inside
   and is outside the determining set of coordinates. The remaining
   names seen inside are recorded by 'code'. -/
namespace Reread

structure Interval (J Q : Type) where
  inside : J → Prop
  localOnly : J → Prop
  enter : (J → Bool) → Q
  act : Q → (J → Bool) → Q
  finish : Q → (J → Bool) → Prop
  pre : ∀ x y, (∀ j, ¬localOnly j → x j = y j) → enter x = enter y
  mid : ∀ q x y, (∀ j, inside j → x j = y j) → act q x = act q y
  post : ∀ q x y, (∀ j, ¬localOnly j → x j = y j) → (finish q x ↔ finish q y)

namespace Interval

variable {J Q A O : Type}

def leave (s : Interval J Q) (x : J → Bool) := s.act (s.enter x) x
def valid (s : Interval J Q) (x : J → Bool) := s.finish (s.leave x) x
def Yes (s : Interval J Q) := {x : J → Bool // s.valid x}

def tag (s : Interval J Q) (code : s.Yes → A) (x : s.Yes) : (Q × Q) × A :=
  ((s.enter x.val, s.leave x.val), code x)

theorem inside_eq (s : Interval J Q)
    (unique : ∀ x y, s.valid x → s.valid y →
      (∀ j, ¬s.localOnly j → x j = y j) → x = y)
    (code : s.Yes → A)
    (shared : ∀ x y : s.Yes, code x = code y →
      ∀ j, s.inside j → ¬s.localOnly j → x.val j = y.val j)
    (x y : s.Yes) (h : s.tag code x = s.tag code y) :
    ∀ j, s.inside j → x.val j = y.val j := by
  classical
  have he : s.enter x.val = s.enter y.val := congrArg Prod.fst (congrArg Prod.fst h)
  have hl : s.leave x.val = s.leave y.val := congrArg Prod.snd (congrArg Prod.fst h)
  let z : J → Bool := fun j => if s.localOnly j then x.val j else y.val j
  have outside : ∀ j, ¬s.localOnly j → z j = y.val j := by
    intro j hj
    exact if_neg hj
  have inside : ∀ j, s.inside j → x.val j = z j := by
    intro j hj
    by_cases hp : s.localOnly j
    · exact (if_pos hp).symm
    · rw [outside j hp]
      exact shared x y (congrArg Prod.snd h) j hj hp
  have hz : s.leave z = s.leave y.val := by
    calc
      s.leave z = s.act (s.enter x.val) z := by rw [leave, s.pre z y.val outside, he]
      _ = s.leave x.val := (s.mid _ x.val z inside).symm
      _ = s.leave y.val := hl
  have good : s.valid z := by
    unfold valid
    rw [hz]
    exact (s.post _ z y.val outside).mpr y.property
  have hz' := unique z y.val good y.property outside
  rwa [hz'] at inside

theorem range_bound (s : Interval J Q) [Fintype Q] [Fintype A] [Fintype O]
    (unique : ∀ x y, s.valid x → s.valid y →
      (∀ j, ¬s.localOnly j → x j = y j) → x = y)
    (code : s.Yes → A)
    (shared : ∀ x y : s.Yes, code x = code y →
      ∀ j, s.inside j → ¬s.localOnly j → x.val j = y.val j)
    (out : s.Yes → O) (onto : Function.Surjective out)
    (observed : ∀ x y : s.Yes,
      (∀ j, s.inside j → x.val j = y.val j) → out x = out y) :
    Fintype.card O ≤ Fintype.card Q * Fintype.card Q * Fintype.card A := by
  choose rep right using onto
  have inj : Function.Injective (fun v => s.tag code (rep v)) := by
    intro v v' h
    exact (right v).symm.trans
      ((observed _ _ (s.inside_eq unique code shared _ _ h)).trans (right v'))
  simpa only [Fintype.card_prod] using Fintype.card_le_of_injective _ inj

#print axioms inside_eq
#print axioms range_bound
end Interval
end Reread
