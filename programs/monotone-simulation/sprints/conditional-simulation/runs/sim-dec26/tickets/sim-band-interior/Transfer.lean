import Std

namespace InteriorTransfer

/- Each entry stores its two reference sums and the two actual vote totals. -/
structure Entry where
  Y : Nat
  N : Nat
  yes : Nat
  no : Nat

def useful (h e : Nat) (x : Entry) : Prop :=
  x.Y + h + x.no ≤ x.yes + x.N + e

def linked (d : Nat) (x y : Entry) : Prop := x.N ≤ y.Y + d

theorem noShift (h e : Nat) (x : Entry)
    (hy : x.Y+h ≤ x.yes) (hn : x.no ≤ x.N+e) : useful h e x := by
  unfold useful; omega

theorem yesShift (h e : Nat) (x : Entry)
    (hy : x.Y+h ≤ x.yes+e) (hn : x.no ≤ x.N) : useful h e x := by
  unfold useful; omega

def chain (d : Nat) (x : Entry) : List Entry → Prop
  | [] => True
  | y::ys => linked d x y ∧ chain d y ys

def totalY (xs : List Entry) := (xs.map Entry.yes).sum
def totalN (xs : List Entry) := (xs.map Entry.no).sum

theorem telescope (h e d R : Nat) (x : Entry) (xs : List Entry)
    (good : ∀ a ∈ x :: xs, useful h e a)
    (cap : ∀ a ∈ x :: xs, a.N ≤ R)
    (adj : chain d x xs) :
    x.Y + (xs.length+1)*h + totalN (x::xs) ≤
      totalY (x::xs) + (xs.length+1)*e + xs.length*d + R := by
  induction xs generalizing x with
  | nil =>
    have a := good x (by simp)
    have b := cap x (by simp)
    unfold useful at a
    simp [totalN,totalY]
    omega
  | cons z zs ih =>
    have a := good x (by simp)
    simp only [chain] at adj
    have p := ih z (by intro y hy; exact good y (List.mem_cons_of_mem x hy))
                    (by intro y hy; exact cap y (List.mem_cons_of_mem x hy))
                    adj.2
    have q := adj.1
    unfold useful at a
    unfold linked at q
    simp only [totalY,totalN,List.map_cons,List.sum_cons,List.length_cons,
               Nat.succ_mul] at p ⊢
    omega

theorem bridge (pn py lo hi d : Nat)
    (slip : pn ≤ lo + d) (up : lo ≤ hi) (valid : hi ≤ py) :
    pn ≤ py + d := by omega

theorem absorb (j w d : Nat) (hj : j ≥ 1) (hw : w ≥ 1) :
    j*((w-1)*d)+(j-1)*d=(j*w-1)*d := by
  obtain ⟨k,rfl⟩ : ∃ k, j = k+1 := ⟨j-1, by omega⟩
  obtain ⟨m,rfl⟩ : ∃ m, w = m+1 := ⟨w-1, by omega⟩
  rw [← Nat.mul_assoc, ← Nat.add_mul, Nat.mul_add, Nat.mul_one]
  simp
  congr 1

#print axioms noShift
#print axioms yesShift
#print axioms telescope
#print axioms bridge
#print axioms absorb

end InteriorTransfer
