import Std

namespace SoftLoss

/- An arbitrary zero-one prediction indexed by the globally ordered scores.
   The fall counter and the counter plus the current bit both have unit
   slope across two consecutive score steps. -/
def fall (x y : Nat) := x-y

theorem balance (x y : Nat) :
    fall x y + y = x + fall y x := by unfold fall; omega

theorem twoSteps (x y z : Nat) (hx : x ≤ 1) (hy : y ≤ 1) (hz : z ≤ 1) :
    fall x y + fall y z ≤ 1 ∧ fall y x + fall z y ≤ 1 := by
  unfold fall
  omega

def even (p : Nat → Nat) : Nat → Nat
  | 0 => 0
  | a+1 => even p a + fall (p a) (p (a+1))

def odd (p : Nat → Nat) (a : Nat) := even p a + p a

theorem next (p : Nat → Nat) (a : Nat) :
    even p a ≤ even p (a+1) ∧ odd p a ≤ odd p (a+1) := by
  have h := balance (p a) (p (a+1))
  simp only [odd, even]
  omega

theorem shift (p : Nat → Nat) (bit : ∀ i, p i ≤ 1) (a d : Nat) :
    even p (a+2*d) ≤ even p a + d ∧
    odd p (a+2*d) ≤ odd p a + d := by
  induction d with
  | zero => simp
  | succ d ih =>
    let b := a+2*d
    have t := twoSteps _ _ _ (bit b) (bit (b+1)) (bit (b+2))
    have u := balance (p b) (p (b+1))
    have v := balance (p (b+1)) (p (b+2))
    rw [Nat.mul_succ, ← Nat.add_assoc]
    change even p (b+2) ≤ even p a + (d+1) ∧ odd p (b+2) ≤ odd p a + (d+1)
    change even p b ≤ even p a + d ∧ odd p b ≤ odd p a + d at ih
    simp only [odd] at ih ⊢
    simp only [even]
    rw [show b+1+1=b+2 by rfl]
    omega

/- A tuple may have bad predictions on either side. -/
structure Entry where
  y : Nat
  n : Nat
  good : Nat
  bad : Nat
  voteY : Nat
  voteN : Nat

def pays (e : Nat) (a : Entry) :=
  a.y+a.good+a.voteN ≤ a.n+a.bad+a.voteY+e

def chain (d : Nat) (a : Entry) : List Entry → Prop
  | [] => True
  | b::bs => a.n ≤ b.y+d ∧ chain d b bs

def total (f : Entry → Nat) (xs : List Entry) := (xs.map f).sum

theorem account (d e R : Nat) (x : Entry) (xs : List Entry)
    (cap : ∀ z ∈ x::xs, z.n ≤ R)
    (price : ∀ z ∈ x::xs, pays e z) (order : chain d x xs) :
    x.y + total Entry.good (x::xs) + total Entry.voteN (x::xs) ≤
    total Entry.bad (x::xs) + total Entry.voteY (x::xs) +
    R + (xs.length+1)*e + xs.length*d := by
  induction xs generalizing x with
  | nil =>
    have a := cap x (by simp)
    have b := price x (by simp)
    unfold pays at b
    simp [total]
    omega
  | cons y ys ih =>
    have c := price x (by simp)
    unfold pays at c
    simp only [chain] at order
    have r := ih y (fun z hz => cap z (List.mem_cons_of_mem x hz))
      (fun z hz => price z (List.mem_cons_of_mem x hz)) order.2
    simp only [total,List.map_cons,List.sum_cons,List.length_cons,Nat.succ_mul] at r ⊢
    omega

#print axioms next
#print axioms shift
#print axioms account
end SoftLoss
