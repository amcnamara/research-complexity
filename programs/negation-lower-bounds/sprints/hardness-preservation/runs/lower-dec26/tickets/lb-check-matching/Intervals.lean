import Std

/- Simultaneous control of prefixes. Repeat frames to represent rational
   probabilities and clear denominators of masses, tails and threshold.
   I indexes dyadic intervals. Selection may depend on the whole frame,
   including the choice of a worst word and a worst prefix. -/
namespace IntervalTest

variable {I Ω : Type}

def total (f : I → Nat) : List I → Nat
  | [] => 0
  | i :: xs => f i + total f xs

theorem compare (xs : List I) {f g : I → Nat} (h : ∀ i ∈ xs, f i ≤ g i) :
    total f xs ≤ total g xs := by
  induction xs with
  | nil => exact Nat.le_refl 0
  | cons i xs ih =>
    exact Nat.add_le_add (h i (by simp)) (ih fun j hj => h j (by simp [hj]))

theorem add (xs : List I) (f g : I → Nat) :
    total (fun i => f i + g i) xs = total f xs + total g xs := by
  induction xs <;> simp only [total, *] <;> omega

theorem scale (xs : List I) (f : I → Nat) (n : Nat) :
    total (fun i => n * f i) xs = n * total f xs := by
  induction xs <;> simp [total, *, Nat.mul_add]

theorem swap (xs : List I) (ys : List Ω) (f : I → Ω → Nat) :
    total (fun i => total (f i) ys) xs =
      total (fun y => total (fun i => f i y) xs) ys := by
  induction xs with
  | nil =>
    show 0 = total (fun _ => 0) ys
    induction ys with
    | nil => rfl
    | cons y ys ih => rw [total, ← ih]
  | cons i xs ih =>
    simp only [total, ih, add]

theorem restrict (xs : List I) (p : I → Bool) (f : I → Nat) :
    total f (xs.filter p) ≤ total f xs := by
  induction xs with
  | nil => exact Nat.le_refl 0
  | cons i xs ih => cases hp : p i <;> simp [List.filter_cons, hp, total] <;> omega

private theorem cross (x y : Nat) : 2*x*y ≤ x*x + y*y := by
  have ordered (a b : Nat) (le : a ≤ b) : 2*a*b ≤ a*a + b*b := by
    obtain ⟨c, rfl⟩ := Nat.exists_eq_add_of_le le
    simp only [Nat.mul_add, Nat.add_mul, Nat.mul_assoc, Nat.mul_comm c a]
    omega
  rcases Nat.le_total x y with h | h
  · exact ordered _ _ h
  · rw [Nat.mul_right_comm, Nat.add_comm]
    exact ordered _ _ h

private theorem pay (xs : List I) (f : I → Nat) (b t : Nat) :
    2*t*b * total f xs ≤ xs.length * (t*t) +
      b*b * total (fun i => f i * f i) xs := by
  induction xs with
  | nil => simp [total]
  | cons i xs ih =>
    have term : 2*t*b*f i ≤ t*t + b*b*(f i*f i) := by
      simpa only [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm] using cross t (b*f i)
    rw [total, total, List.length_cons, Nat.succ_mul xs.length, Nat.mul_add, Nat.mul_add]
    omega

/-- An arbitrarily chosen short list cannot exceed the threshold
    without using this much of the total squared tail. -/
theorem charge (xs : List I) (p : I → Bool) (f : I → Nat) {b t : Nat}
    (pos : 0 < b) (few : (xs.filter p).length ≤ b)
    (large : t ≤ total f (xs.filter p)) :
    t*t ≤ b * total (fun i => f i * f i) xs := by
  have h := Nat.le_trans (Nat.mul_le_mul_left (2*t*b) large)
    (Nat.le_trans (pay (xs.filter p) f b t) (Nat.add_le_add
      (Nat.mul_le_mul_right _ few)
      (Nat.mul_le_mul_left _ (restrict xs p (fun i => f i * f i)))))
  rw [show 2*t*b*t = 2*(b*(t*t)) by ac_rfl, Nat.mul_assoc b b] at h
  apply Nat.le_of_mul_le_mul_left _ pos
  omega

/-- Frame count version of the exceptional probability estimate.
    For the application, the sum of interval masses is at most b
    times the total input mass. The moment constant incorporates
    the size of the frame sample and the common scaling. -/
theorem exceptional (frames : List Ω) (blocks : List I) (bad : Ω → Bool)
    (choose : Ω → I → Bool) (tail : Ω → I → Nat) (mass : I → Nat)
    {b t K M : Nat} (pos : 0 < b)
    (witness : ∀ w ∈ frames, bad w = true →
      (blocks.filter (choose w)).length ≤ b ∧
      t ≤ total (tail w) (blocks.filter (choose w)))
    (moment : ∀ i ∈ blocks, total (fun w => tail w i * tail w i) frames ≤ K * mass i)
    (partition : total mass blocks ≤ b*M) :
    t*t * total (fun w => (bad w).toNat) frames ≤ b * (K * (b*M)) := by
  rw [← scale]
  have hw (w) (mem : w ∈ frames) :
      t*t * (bad w).toNat ≤ b * total (fun i => tail w i * tail w i) blocks := by
    cases h : bad w with
    | false => simp
    | true =>
      obtain ⟨few, large⟩ := witness w mem h
      simpa using charge blocks (choose w) (tail w) pos few large
  refine Nat.le_trans (compare frames hw) ?_
  rw [scale, swap frames blocks (fun w i => tail w i * tail w i)]
  apply Nat.mul_le_mul_left
  refine Nat.le_trans (compare blocks moment) ?_
  rw [scale]
  exact Nat.mul_le_mul_left _ partition

#print axioms charge
#print axioms exceptional
end IntervalTest
