import Std

namespace PinSwap

/- P is the common port information. The local relation can include
   every step of one visit. E records its actual word, tallies and flags.
   S is the entire local half of the tape. -/
variable {P S E : Type}

inductive Trace (step : P → S → E → S → Prop) :
    List (Bool × P) → S → S → List E → S → S → Prop
  | stop (l r : S) : Trace step [] l r [] l r
  | left {p l a m ps r as u v} : step p l a m → Trace step ps m r as u v →
      Trace step ((false,p) :: ps) l r (a :: as) u v
  | right {p r a m ps l as u v} : step p r a m → Trace step ps l m as u v →
      Trace step ((true,p) :: ps) l r (a :: as) u v

def combine : List (Bool × P) → List E → List E → List E
  | (side,_) :: ps, x :: xs, y :: ys =>
    (if side then y else x) :: combine ps xs ys
  | _, _, _ => []

def owned (side : Bool) : List (Bool × P) → List E → List E
  | (s,_) :: ps, a :: as =>
    if s == side then a :: owned side ps as else owned side ps as
  | _, _ => []

theorem exchange {step : P → S → E → S → Prop}
    {ps : List (Bool × P)} {l r u v l' r' u' v' : S} {xs ys : List E}
    (h : Trace step ps l r xs u v) (k : Trace step ps l' r' ys u' v') :
    Trace step ps l r' (combine ps xs ys) u v' ∧
    owned false ps (combine ps xs ys) = owned false ps xs ∧
    owned true ps (combine ps xs ys) = owned true ps ys := by
  induction h generalizing l' r' ys u' v' with
  | stop =>
    cases k
    exact ⟨.stop _ _, rfl, rfl⟩
  | left hx _ ih =>
    cases k with
    | left _ kt =>
      obtain ⟨walk, a, b⟩ := ih kt
      refine ⟨.left hx walk, ?_, ?_⟩ <;> simp [combine, owned, a, b]
  | right _ _ ih =>
    cases k with
    | right hy kt =>
      obtain ⟨walk, a, b⟩ := ih kt
      refine ⟨.right hy walk, ?_, ?_⟩ <;> simp [combine, owned, a, b]

/- A representative of each index that occurs on both sides. -/
def dist : List Bool → List Bool → Nat
  | [], ys => ys.length
  | _::xs, [] => xs.length+1
  | x::xs, y::ys => (if x = y then 0 else 1) + dist xs ys

theorem conflicts (xs ys zs : List Bool) (h : xs.length = ys.length)
    (k : xs.length = zs.length) :
    dist xs ys ≤ dist xs zs + dist ys zs := by
  induction xs generalizing ys zs with
  | nil =>
    cases ys <;> cases zs <;> simp_all [dist]
  | cons x xs ih =>
    cases ys with
    | nil => simp at h
    | cons y ys =>
      cases zs with
      | nil => simp at k
      | cons z zs =>
        simp only [List.length_cons, Nat.succ.injEq] at h k
        have := ih ys zs h k
        cases x <;> cases y <;> cases z <;> simp [dist] <;> omega

#print axioms exchange
#print axioms conflicts
end PinSwap
