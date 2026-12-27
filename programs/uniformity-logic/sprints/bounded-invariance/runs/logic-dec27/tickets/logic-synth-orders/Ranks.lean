import Std

/- Natural ranks in the first order. The list of these ranks in the second
   order has a prescribed Boolean side sequence. Only two names on the
   structure are needed to impose the relation 'before' on each side. -/
namespace TwoOrders

def before (d : Nat → Bool) (a b : Nat) : Prop :=
  (a < b ∧ ¬(a + 1 = b ∧ d a = true)) ∨ (b + 1 = a ∧ d b = true)

theorem asymm (d : Nat → Bool) (a b : Nat) (h : before d a b) (g : before d b a) :
    a = b := by
  rcases h with ⟨_, hn⟩ | he <;> rcases g with ⟨_, gn⟩ | ge
  · omega
  · exact False.elim (hn ge)
  · exact False.elim (gn he)
  · omega

def arm (s : Nat → Bool) (b : Bool) (l : List Nat) :=
  l.filter fun a => s a == b

theorem join (s : Nat → Bool) (l r : List Nat) (seq : l.map s = r.map s)
    (arms : ∀ b, arm s b l = arm s b r) : l = r := by
  induction l generalizing r with
  | nil => cases r <;> simp_all
  | cons a l ih =>
    cases r with
    | nil => simp at seq
    | cons b r =>
      have ⟨hab, hr⟩ := List.cons.inj seq
      have head := arms (s b)
      simp [arm, hab] at head
      have tails (z : Bool) : arm s z l = arm s z r := by
        have hz := arms z
        by_cases h : s b = z <;> simp [arm, hab, h] at hz <;> exact (by
          first | exact hz | exact hz.2)
      rw [head.1, ih r hr tails]

theorem uniqueRead (s d : Nat → Bool) (l r : List Nat)
    (covers : l.Perm r) (seq : l.map s = r.map s)
    (left : ∀ b, (arm s b l).Pairwise (before d))
    (right : ∀ b, (arm s b r).Pairwise (before d)) : l = r := by
  refine join s l r seq ?_
  intro b
  exact List.Perm.eq_of_sorted (fun a c _ _ => asymm d a c)
    (left b) (right b) (covers.filter fun a => s a == b)

-- Two marked edges at distance two can only be the double marker.
def possible (k j : Nat) : Prop :=
  j = 2 ∨ j = 4 ∨ (7 ≤ j ∧ j + 3 ≤ k ∧ j % 3 = 1)

theorem doubleMarker (k j : Nat) (hk : 10 ≤ k) (h : possible k j)
    (g : possible k ((j+2) % k)) : j = 2 := by
  unfold possible at h g
  rw [Nat.mod_eq_of_lt (show j+2 < k by omega)] at g
  omega

theorem header (k i : Nat) (hk : 10 ≤ k) (d : Nat → Bool)
    (ok : ∀ j, d j = true → possible k (j % k))
    (set : ∀ j, j % k = 2 ∨ j % k = 4 → d j = true) :
    (d (i+2) = true ∧ d (i+4) = true) ↔ i % k = 0 := by
  constructor
  · rintro ⟨a, b⟩
    have g : possible k (((i+2)%k + 2) % k) := by
      rw [Nat.mod_add_mod]
      exact ok (i+4) b
    have h := doubleMarker k _ hk (ok (i+2) a) g
    rw [Nat.add_mod, Nat.mod_eq_of_lt (show 2 < k by omega)] at h
    have m := Nat.mod_lt i (show 0 < k by omega)
    by_cases hi : i % k + 2 < k
    · rw [Nat.mod_eq_of_lt hi] at h
      omega
    · rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)] at h
      omega
  · intro h
    constructor
    · apply set
      left
      rw [Nat.add_mod, h, Nat.zero_add, Nat.mod_mod, Nat.mod_eq_of_lt (by omega)]
    · apply set
      right
      rw [Nat.add_mod, h, Nat.zero_add, Nat.mod_mod, Nat.mod_eq_of_lt (by omega)]

#print axioms uniqueRead
#print axioms header

end TwoOrders
