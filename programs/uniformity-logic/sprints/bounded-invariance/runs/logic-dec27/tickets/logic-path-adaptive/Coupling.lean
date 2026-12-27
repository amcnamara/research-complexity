/- Adaptive calls, repeated queries, and common traversal ranks. -/
import Std

namespace AdaptivePath

inductive Tree (X : Type) where
  | leaf (out : Bool)
  | ask (x : X) (zero one : Tree X)

variable {X : Type}

def run (f : X → Bool) : Tree X → Bool
  | .leaf b => b
  | .ask x l r => if f x then run f r else run f l

def cost (w : X → Nat) (f : X → Bool) : Tree X → Nat
  | .leaf _ => 0
  | .ask x l r => w x + if f x then cost w f r else cost w f l

def diff (f g : X → Bool) (x : X) := (f x != g x).toNat

/-- The charge is on the transcript under f alone, including when g stops earlier. -/
theorem first_hit (f g : X → Bool) (t : Tree X) :
    (run f t != run g t).toNat ≤ cost (diff f g) f t := by
  induction t with
  | leaf b => simp [run, cost]
  | ask x l r hl hr =>
    cases hf : f x <;> cases hg : g x <;> simp [run, cost, diff, hf, hg] at *
    all_goals first | assumption | apply Nat.le_trans (show _ ≤ 1 from ?_) (Nat.le_add_right 1 _)
    all_goals exact (show ∀ b : Bool, b.toNat ≤ 1 from by decide) _

def signed (b : Bool) : Int := if b then -1 else 1

def bias (f : X → Bool) (ts : List (Tree X)) :=
  (ts.map (fun t => signed (run f t))).sum

def bill (w : X → Nat) (f : X → Bool) (ts : List (Tree X)) :=
  (ts.map (cost w f)).sum

/-- A single list of ranks serves both tables. Either signed direction is allowed. -/
theorem change (f g : X → Bool) (ts : List (Tree X)) :
    (bias f ts - bias g ts).natAbs ≤ 2 * bill (diff f g) f ts := by
  induction ts with
  | nil => simp [bias, bill]
  | cons t ts ih =>
    have b := first_hit f g t
    simp only [bias, bill, List.map_cons, List.sum_cons, Nat.mul_add] at *
    cases hf : run f t <;> cases hg : run g t <;> simp [hf, hg, signed] at b ih ⊢ <;> omega

/-- Indicator weights for the two possible changes to a set of orbits. -/
def side (f : X → Bool) (p : X → Bool) (b : Bool) (x : X) :=
  (p x && (f x == b)).toNat

theorem split_cost (f p : X → Bool) (t : Tree X) :
    cost (side f p false) f t + cost (side f p true) f t =
      cost (fun x => (p x).toNat) f t := by
  induction t with
  | leaf => rfl
  | ask x l r hl hr =>
    cases hf : f x <;> cases hp : p x <;> simp [cost, side, hf, hp] at * <;> omega

theorem cheaper (f p : X → Bool) (ts : List (Tree X)) :
    2 * min (bill (side f p false) f ts) (bill (side f p true) f ts) ≤
      bill (fun x => (p x).toNat) f ts := by
  have e : bill (side f p false) f ts + bill (side f p true) f ts =
      bill (fun x => (p x).toNat) f ts := by
    induction ts with
    | nil => rfl
    | cons t ts ih =>
      have a := split_cost f p t
      simp only [bill, List.map_cons, List.sum_cons] at *
      omega
  omega

#print axioms first_hit
#print axioms change
#print axioms cheaper
end AdaptivePath
