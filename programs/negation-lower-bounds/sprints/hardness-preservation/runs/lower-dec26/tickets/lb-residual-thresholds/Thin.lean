import Pivot

/- Finite counting in (12) for one observer and one original row.
   One list enumerates row experiments, one enumerates list draws.
   Exceptions for different slots can coincide arbitrarily. -/
namespace ThresholdThin
open FullPivots
variable {A O H X : Type}

private theorem sum_le (xs : List A) (f g : A → Nat)
    (h : ∀ x ∈ xs, f x ≤ g x) : total xs f ≤ total xs g := by
  induction xs with
  | nil => exact Nat.le_refl _
  | cons x xs ih =>
    exact Nat.add_le_add (h x (by simp)) (ih fun y hy => h y (by simp [hy]))

private theorem scale (n : Nat) (xs : List A) (f : A → Nat) :
    n * total xs f = total xs (fun x => n * f x) := by
  induction xs with
  | nil => simp
  | cons x xs ih => simp only [cons, Nat.mul_add, ih]

private theorem one (xs : List A) (f : A → Nat) (x : A) (mem : x ∈ xs) :
    f x ≤ total xs f := by
  induction xs with
  | nil => simp at mem
  | cons y xs ih =>
    rcases List.mem_cons.mp mem with e | h
    · subst y; exact Nat.le_add_right _ _
    exact Nat.le_trans (ih h) (Nat.le_add_left _ _)

/-- Count a meeting via the available points, allowing correlated picks. -/
theorem hits (points : List X) (draws : List H) (pick : H → X → Bool)
    (q p M : Nat) (small : points.length ≤ M)
    (rare : ∀ x, q * total draws (fun h => (pick h x).toNat) ≤ p) :
    q * total draws (fun h => total points (fun x => (pick h x).toNat)) ≤ M * p := by
  rw [exchange draws points (fun h x => (pick h x).toNat), scale]
  exact Nat.le_trans (upper points _ p (fun x _ => rare x)) (Nat.mul_le_mul_right p small)

/-- Sum over the original experiments only after paying for meeting
    the exceptional slot in the independent draw. -/
theorem slot (obs : List O) (draws : List H) (pick : H → X → Bool)
    (E : O → Bool) (pts : O → List X) (q p M B : Nat)
    (small : ∀ o ∈ obs, E o = true → (pts o).length ≤ M)
    (rare : ∀ x, q * total draws (fun h => (pick h x).toNat) ≤ p)
    (few : total obs (fun o => (E o).toNat) ≤ B) :
    q * total obs (fun o => total draws (fun h =>
      if E o then total (pts o) (fun x => (pick h x).toNat) else 0)) ≤ (M*p)*B := by
  apply Nat.le_trans _ (Nat.mul_le_mul_left (M*p) few)
  rw [scale, scale (M*p)]
  apply sum_le
  intro o ho
  cases e : E o with
  | true => simpa [e] using hits (pts o) draws pick q p M (small o ho e) rare
  | false =>
    have z := upper draws (fun _ => 0) 0 (by simp)
    simp only [Nat.mul_zero] at z
    simp [e, Nat.eq_zero_of_le_zero z]

/-- q may be small or large. It cancels because there are at most q slots.
    bad can be any subevent covered by the indicated meetings. -/
theorem thinning (slots : List A) (obs : List O) (draws : List H)
    (pick : H → X → Bool) (E : A → O → Bool) (pts : A → O → List X)
    (bad : O → H → Bool) (q p M B : Nat) (pos : 0 < q) (count : slots.length ≤ q)
    (small : ∀ a ∈ slots, ∀ o ∈ obs, E a o = true → (pts a o).length ≤ M)
    (rare : ∀ x, q * total draws (fun h => (pick h x).toNat) ≤ p)
    (few : ∀ a ∈ slots, total obs (fun o => (E a o).toNat) ≤ B)
    (cover : ∀ o ∈ obs, ∀ h ∈ draws, bad o h = true →
       ∃ a ∈ slots, E a o = true ∧ ∃ x ∈ pts a o, pick h x = true) :
    total obs (fun o => total draws (fun h => (bad o h).toNat)) ≤ (M*p)*B := by
  let cost (o : O) (h : H) (a : A) :=
    if E a o then total (pts a o) (fun x => (pick h x).toNat) else 0
  have bound (o : O) (ho : o ∈ obs) :
      total draws (fun h => (bad o h).toNat) ≤
      total slots (fun a => total draws (fun h => cost o h a)) := by
    rw [← exchange draws slots (cost o)]
    apply sum_le
    intro h hh
    cases e : bad o h with
    | false => exact Nat.zero_le _
    | true =>
      obtain ⟨a,ha,ea,x,hx,px⟩ := cover o ho h hh e
      apply Nat.le_trans _ (one slots (cost o h) a ha)
      simp only [cost,ea,if_true]
      have sub := one (pts a o) (fun y => (pick h y).toNat) x hx
      simpa [px] using sub
  apply Nat.le_trans (sum_le obs _ _ bound)
  rw [exchange obs slots (fun o a => total draws (fun h => cost o h a))]
  apply Nat.le_of_mul_le_mul_left _ pos
  rw [scale]
  apply Nat.le_trans _ (Nat.mul_le_mul_right ((M*p)*B) count)
  apply upper
  intro a ha
  exact slot obs draws pick (E a) (pts a) q p M B (small a ha) rare (few a ha)

#print axioms hits
#print axioms slot
#print axioms thinning
end ThresholdThin
