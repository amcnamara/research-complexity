import Std

namespace PairedSwaps

theorem commonPrefix (a d y z : Nat)
    (yl : a ≤ y) (yu : y ≤ a+d) (zl : a ≤ z) (zu : z ≤ a+d) :
    y + (a+d-y) = a+d ∧ z + (a+2*d-z) = a+2*d ∧
    a+d-y ≤ d ∧ d ≤ a+2*d-z ∧ a+2*d-z ≤ 2*d := by omega

theorem weight (k j a d : Nat) (fits : j ≤ k) :
    j*(a+2*d)+(k-j)*(a+d) = k*(a+d)+j*d := by
  have h : a+2*d = (a+d)+d := by omega
  rw [h, Nat.mul_add j (a+d) d, Nat.add_right_comm, ← Nat.add_mul]
  rw [show j+(k-j)=k by omega]

/- Each entry is the expected yes and no acceptance scaled by
   a common denominator. Intervening links run from current yes
   to the next no, not between the signs of one swap. -/
structure Trial where
  y : Int
  n : Int

def linked (cap : Int) : List Trial → Prop
  | [] => True
  | [_] => True
  | x::y::xs => x.y ≤ y.n+cap ∧ linked cap (y::xs)

def cost : List Trial → Int
  | [] => 0
  | x::xs => x.y-x.n+cost xs

theorem chain (cap scale : Int) (x : Trial) (xs : List Trial)
    (ok : linked cap (x::xs)) (bound : ∀ t ∈ x::xs, t.y ≤ scale) :
    cost (x::xs)+x.n ≤ scale+xs.length*cap := by
  induction xs generalizing x with
  | nil =>
    have b := bound x (by simp)
    simp [cost]
    omega
  | cons y ys ih =>
    simp only [linked] at ok
    have h := ih y ok.2 (fun t ht => bound t (List.mem_cons_of_mem _ ht))
    simp only [List.length_cons, Int.natCast_add, Int.natCast_one, Int.add_mul,
      Int.one_mul]
    rw [cost]
    omega

theorem two (y1 y2 n1 n2 scale slack : Int) (hi : y2 ≤ scale)
    (lo : 0 ≤ n1) (win : scale+slack ≤ y1-n1+y2-n2) :
    slack ≤ y1-n2 := by omega

#print axioms commonPrefix
#print axioms weight
#print axioms chain
#print axioms two
end PairedSwaps
