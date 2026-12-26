import Std

namespace MaskedOrder

theorem available (K L r w : Nat) (size : L = 4*K)
    (cap : r < K) (lo : K ≤ w) (hi : w < L) :
    ∃ z ≤ L, r+z=w := by exact ⟨w-r, by omega⟩

theorem budget (K old noise : Nat) (r : old < K) (h : noise ≤ 4*K) :
    K+old+noise < 6*K ∧ 7*K ≤ 8*K := by omega

theorem countFill (K z m p : Nat) (pos : z ≤ 4*K) (size : m ≤ p) :
    ∃ x ≤ 4*K+p, z+x+m=4*K+p := by
  exact ⟨4*K+p-z-m, by omega⟩

/- If the ordered list contains both labels at each of d consecutive
   addresses, a nondecreasing relabelling by integer scores preserving
   parity gains at least d-1 in address across the list. -/
theorem rankSpan (f : Nat → Nat) (l d : Nat)
    (step : ∀ i, l ≤ i → i < l+d → f i < f (i+1)) :
    f l + d ≤ f (l+d) := by
  induction d with
  | zero => simp
  | succ d ih =>
    have h := ih (fun i a b => step i a (by omega))
    have g := step (l+d) (by omega) (by omega)
    rw [Nat.add_succ l d, Nat.succ_eq_add_one (l+d)]
    omega

theorem common (K up low Ehi Elo Bhi Blo Uhi Ulo : Nat)
    (positive : 1 ≤ K) (inc : Blo ≤ Bhi) (span : Elo+3*K-1 ≤ Ehi)
    (eqlo : Ulo+low = Elo+Blo) (eqhi : Uhi+up = Ehi+Bhi)
    (err : up ≤ low+K) :
    Ulo+(2*K-1) ≤ Uhi := by omega

def charge (K : Nat) (f : Nat → Nat) (branches : Nat → Bool) (i : Nat) :=
  f i + (if branches i then 2*K-1 else 0) ≤ f (i+1)

def num (branches : Nat → Bool) : Nat → Nat
  | 0 => 0
  | i+1 => num branches i + (if branches i then 1 else 0)

theorem steps (K : Nat) (f : Nat → Nat) (bs : Nat → Bool) (h : Nat)
    (ok : ∀ i < h, charge K f bs i) :
    f 0 + num bs h * (2*K-1) ≤ f h := by
  induction h with
  | zero => simp [num]
  | succ h ih =>
    have a := ih (fun i b => ok i (by omega))
    have t := ok h (by omega)
    unfold charge at t
    simp only [num, Nat.add_mul]
    cases e : bs h <;> simp [e] at t ⊢ <;> omega

theorem pivot (y n : Nat) (lighter : y ≤ n) :
    (2*y+1-1) + 1 ≤ 2*n+1 := by omega

theorem votes (r a b f : Nat) :
    r + max a (min b f) = max (r+a) (min (r+b) (r+f)) := by omega

#print axioms pivot
#print axioms votes
#print axioms available
#print axioms budget
#print axioms countFill
#print axioms rankSpan
#print axioms common
#print axioms steps

end MaskedOrder
