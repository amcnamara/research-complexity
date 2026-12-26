import Std

namespace Drift

/- E and O are the local even and odd counts. Move one reference
   to the adjacent level so its gap to the next stage is free. -/
theorem noBound (Elo Emid Omid Ohi a b k : Nat)
    (actual : Omid = Emid) (left : Emid ≤ Elo+a)
    (right : Ohi ≤ Omid+b) (cap : Ohi ≤ k) :
    Ohi ≤ Elo + min k (a+b) := by omega

theorem yesBound (Olo Omid Emid Ehi a b k : Nat)
    (actual : Omid = Emid+1) (left : Omid ≤ Olo+a)
    (right : Ehi ≤ Emid+b) (cap : Ehi < k) :
    Ehi + 1 ≤ Olo + min k (a+b) := by omega

structure Row where
  Y : Nat
  N : Nat
  passY : Nat
  passN : Nat
  loss : Nat

def good (h : Nat) (x : Row) := h + x.Y + x.passN ≤ x.passY + x.N + x.loss
def chain (x : Row) : List Row → Prop
  | [] => True
  | a::as => x.N ≤ a.Y ∧ chain a as

def tot (p : Row → Nat) (xs : List Row) := (xs.map p).sum

theorem allLosses (h R : Nat) (x : Row) (xs : List Row)
    (caps : ∀ z ∈ x::xs, z.N ≤ R)
    (localVote : ∀ z ∈ x::xs, good h z)
    (order : chain x xs) :
    (xs.length+1)*h + x.Y + tot Row.passN (x::xs) ≤
      tot Row.passY (x::xs) + R + tot Row.loss (x::xs) := by
  induction xs generalizing x with
  | nil =>
    have a := caps x (by simp)
    have b := localVote x (by simp)
    unfold good at b
    simp [tot]
    omega
  | cons y ys ih =>
    have a := localVote x (by simp)
    unfold good at a
    simp only [chain] at order
    have r := ih y (fun z hz => caps z (List.mem_cons_of_mem x hz))
      (fun z hz => localVote z (List.mem_cons_of_mem x hz)) order.2
    simp only [tot,List.map_cons,List.sum_cons,List.length_cons,Nat.succ_mul] at r ⊢
    omega

def total (p : Nat → Nat) (xs : List Nat) := (xs.map p).sum

theorem addTotal (p q : Nat → Nat) (xs : List Nat) :
    total (fun x => p x + q x) xs = total p xs + total q xs := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    simp only [total, List.map_cons, List.sum_cons] at ih ⊢
    omega

/- c w t is the contribution of step t to the charge on layer w. -/
theorem overlap (c : Nat → Nat → Nat) (step : Nat → Nat)
    (layers times : List Nat) (d : Nat)
    (bound : ∀ t ∈ times, total (fun w => c w t) layers ≤ d * step t) :
    total (fun w => total (c w) times) layers ≤ d * total step times := by
  induction times with
  | nil => simp [total,List.map_const']
  | cons t ts ih =>
    have h := bound t (by simp)
    have hr := ih (fun u hu => bound u (List.mem_cons_of_mem t hu))
    have eq (p : Nat → Nat) : total p (t::ts) = p t + total p ts := by simp [total]
    simp only [eq, Nat.mul_add]
    rw [addTotal]
    omega

theorem clipTotal (xs : List Nat) (p : Nat → Nat) (k : Nat) :
    min k (total p xs) ≤ total (fun i => min k (p i)) xs := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    simp only [total, List.map_cons, List.sum_cons] at ih ⊢
    omega

#print axioms noBound
#print axioms yesBound
#print axioms allLosses
#print axioms overlap
#print axioms clipTotal

end Drift
