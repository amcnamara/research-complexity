import Cycle

namespace BlockCycle
open BitPartition

variable {A : Type} {n : Nat}
structure Node (n : Nat) (A : Type) where
  c : Bool
  t : Word n
  w : Fin (n+1) → A → Bool

def zero : Node n A := ⟨false, low, fun _ _ => false⟩
def mid : Node n A := ⟨false, high, fun _ _ => false⟩
variable (odd : A → Bool) (x : Fin (n+1) → A)

def succ (v : Node n A) : Node n A :=
  ⟨v.t 0, high, fun j a => odd a && v.t (prev j)⟩
def pred (v : Node n A) : Node n A :=
  ⟨false, fun j => v.w j (x j), fun _ _ => false⟩
def good := ∀ j, odd (x j) = true
def lastNode (n : Nat) (odd : A → Bool) : Node n A := succ odd mid

theorem source :
    pred x zero = zero ∧ succ odd (zero : Node n A) = mid ∧
    (mid : Node n A) ≠ zero ∧ pred x mid = zero := by
  refine ⟨rfl, ?_, ?_, rfl⟩
  · simp [succ, zero, mid, low]
  · intro e
    exact Bool.noConfusion (congrArg (fun v => v.t 0) e)

theorem tails (v : Node n A) :
    pred x (succ odd v) = v ↔ v = zero ∨ (v = mid ∧ good odd x) := by
  constructor
  · intro h
    have eq (j) : v.t j = (odd (x j) && v.t (prev j)) :=
      congrArg (fun u => u.t j) h.symm
    have shape : v = ⟨false,v.t,fun _ _ => false⟩ := by
      conv => lhs; rw [← h]
      rw [show v.t = (pred x (succ odd v)).t from congrArg Node.t h.symm]
      rfl
    rcases cycle v.t (fun i => odd (x i)) eq with lowT | ⟨highT, ok⟩
    · exact .inl (shape.trans (by rw [lowT]; rfl))
    · exact .inr ⟨shape.trans (by rw [highT]; rfl),ok⟩
  · rintro (rfl | ⟨rfl, h⟩)
    · rw [(source odd x).2.1, (source odd x).2.2.2]
    · have eq : (pred x (succ odd mid)).t = high := by
        funext i
        change (odd (x i) && true) = true
        rw [h i]
        rfl
      exact congrArg (fun t : Word n => Node.mk (A := A) false t (fun _ _ => false)) eq

theorem heads (v : Node n A) :
    succ odd (pred x v) = v ↔ v = mid ∨ (v = lastNode n odd ∧ good odd x) := by
  constructor
  · intro h
    have hit := (tails odd x (pred x v)).mp (congrArg (pred x) h)
    rcases hit with a | ⟨a,b⟩
    · exact .inl (h.symm.trans (by rw [a, (source odd x).2.1]))
    · exact .inr ⟨h.symm.trans (by rw [a]; rfl), b⟩
  · rintro (rfl | ⟨rfl,h⟩)
    · rw [(source odd x).2.2.2, (source odd x).2.1]
    · exact congrArg (succ odd) ((tails odd x mid).mpr (.inr ⟨rfl,h⟩))

/-- The genuine endpoint other than zero is unique, on either side. -/
theorem other (v : Node n A) (hne : v ≠ zero) :
    (¬ (pred x (succ odd v) = v ↔ succ odd (pred x v) = v)) ↔
    (good odd x ∧ v = lastNode n odd) ∨ (¬ good odd x ∧ v = mid) := by
  have ne : (mid : Node n A) ≠ lastNode n odd := by
    intro e
    exact Bool.noConfusion (congrArg Node.c e)
  rw [tails, heads]
  by_cases g : good odd x
  · by_cases e : v = mid
    · simp [hne, e, g, ne, (source odd x).2.2.1]
    · simp [hne, e, g]
  · simp [g,hne]

#print axioms source
#print axioms tails
#print axioms heads
#print axioms other
end BlockCycle
