import Std

/-! Price comparison. The endpoint implications below express the two
    directions of the chain-height condition. Counts are finite list sums. -/

namespace GuardCount

variable {I J : Type}

def total (xs : List I) (f : I → Nat) := (xs.map f).sum

theorem zero (f : I → Nat) : total [] f = 0 := rfl
theorem step (x : I) (xs : List I) (f : I → Nat) :
    total (x::xs) f = f x + total xs f := rfl

theorem add (xs : List I) (f g : I → Nat) :
    total xs (fun i => f i + g i) = total xs f + total xs g := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    rw [step, step, step, ih]
    omega

theorem mul (xs : List I) (c : Nat) (f : I → Nat) :
    total xs (fun i => c * f i) = c * total xs f := by
  induction xs with
  | nil => simp [zero]
  | cons x xs ih => rw [step, ih, step, Nat.mul_add]

theorem const (xs : List I) (c : Nat) :
    total xs (fun _ => c) = xs.length * c := by
  induction xs with
  | nil => simp [zero]
  | cons x xs ih => rw [step, ih, List.length_cons, Nat.succ_mul, Nat.add_comm]

theorem mono (xs : List I) (f g : I → Nat) (le : ∀ x ∈ xs, f x ≤ g x) :
    total xs f ≤ total xs g := by
  induction xs with
  | nil => exact Nat.le_refl _
  | cons x xs ih =>
    rw [step, step]
    exact Nat.add_le_add (le _ (List.mem_cons_self ..))
      (ih (fun y mem => le y (List.mem_cons_of_mem _ mem)))

theorem one (xs : List I) (f : I → Nat) {x} (mem : x ∈ xs) :
    f x ≤ total xs f := by
  induction xs with
  | nil => contradiction
  | cons y xs ih =>
    rw [step]
    rcases List.mem_cons.mp mem with rfl | m
    · omega
    · have := ih m
      omega

theorem swap (xs : List I) (ys : List J) (f : I → J → Nat) :
    total xs (fun x => total ys (f x)) =
    total ys (fun y => total xs (fun x => f x y)) := by
  induction xs with
  | nil => simp [zero, const]
  | cons x xs ih =>
    simp only [step, ih]
    exact (add ys (f x) _).symm

/-- C and H are the restricted guards. d is the number of upper
    neighbors on the test level for one minimum of C, b caps the
    number of minima of C below each tested word. -/
theorem level {C H : I → Prop} (sub : I → I → Prop) (w : I → Nat)
    (xs ys zs : List I) (a t b d : Nat)
    (pos : 0 < d)
    (above : ∀ x y, sub x y → w x + t ≤ w y → C x → H y)
    (below : ∀ x y, sub x y → w x + t ≤ w y → H x → C y)
    (short : ∀ x, w x < a → ∃ y, sub x y ∧ w x + t ≤ w y ∧ ¬ C y)
    (start : ∀ x ∈ xs, C x ∧ w x = a)
    (test : ∀ y ∈ ys, w y = a+t)
    (sound : ∀ z ∈ zs, H z)
    (witness : ∀ y ∈ ys, H y → ∃ z ∈ zs, sub z y)
    (inc : I → I → Nat)
    (hit : ∀ x y, inc x y ≠ 0 ↔ sub x y)
    (outgoing : ∀ x ∈ xs, d ≤ total ys (inc x))
    (incoming : ∀ y ∈ ys, total xs (fun x => inc x y) ≤ b)
    (cap : ∀ z ∈ zs, a ≤ w z → total ys (inc z) ≤ d) :
    xs.length ≤ b * zs.length := by
  have high : ∀ z ∈ zs, a ≤ w z := by
    intro z hz
    apply Nat.le_of_not_lt
    intro small
    obtain ⟨y, sy, wy, bad⟩ := short z small
    exact bad (below z y sy wy (sound z hz))
  have point (y : I) (hy : y ∈ ys) :
      total xs (fun x => inc x y) ≤ b * total zs (fun z => inc z y) := by
    by_cases h : H y
    · obtain ⟨z, mem, sz⟩ := witness y hy h
      have nz := (hit z y).mpr sz
      have stepOne := one zs (fun z => inc z y) mem
      have e : 1 ≤ total zs (fun z => inc z y) := Nat.le_trans (Nat.pos_of_ne_zero nz) stepOne
      exact Nat.le_trans (incoming y hy) (by simpa using Nat.mul_le_mul_left b e)
    · have none : total xs (fun x => inc x y) ≤ total xs (fun _ => 0) := by
        apply mono
        intro x mem
        apply Nat.le_of_eq
        apply Classical.byContradiction
        intro ne
        obtain ⟨cx, wx⟩ := start x mem
        exact h (above x y ((hit x y).mp ne) (by simp [wx, test y hy]) cx)
      rw [const, Nat.mul_zero] at none
      omega
  have bound : xs.length*d ≤ b * (zs.length*d) := by
    calc
      _ = total xs (fun _ => d) := (const _ _).symm
      _ ≤ total xs (fun x => total ys (inc x)) := mono _ _ _ outgoing
      _ = total ys (fun y => total xs (fun x => inc x y)) := swap _ _ inc
      _ ≤ total ys (fun y => b * total zs (fun z => inc z y)) := mono _ _ _ point
      _ = b * total zs (fun z => total ys (inc z)) := by rw [mul, ← swap zs ys inc]
      _ ≤ b * total zs (fun _ => d) :=
        Nat.mul_le_mul_left _ (mono _ _ _ (fun z mem => cap z mem (high z mem)))
      _ = _ := by rw [const]
  rw [← Nat.mul_assoc] at bound
  exact Nat.le_of_mul_le_mul_right bound pos

/-- The fractional-cover inequality after clearing denominators.
    dist x q is the incidence of x in q. Each column covers at most
    scale * price q points, and each point has coverage at least den. -/
theorem weighted (points : List I) (cubes : List J)
    (price weight : J → Nat) (dist : I → J → Nat) (den scale : Nat)
    (cover : ∀ x ∈ points, den ≤ total cubes (fun q => weight q * dist x q))
    (cap : ∀ q ∈ cubes, total points (fun x => dist x q) ≤ scale * price q) :
    points.length * den ≤ scale * total cubes (fun q => weight q * price q) := by
  calc
    _ = total points (fun _ => den) := (const _ _).symm
    _ ≤ total points (fun x => total cubes (fun q => weight q * dist x q)) :=
      mono _ _ _ cover
    _ = total cubes (fun q => total points (fun x => weight q * dist x q)) :=
      swap _ _ (fun x q => weight q * dist x q)
    _ ≤ total cubes (fun q => scale * (weight q * price q)) := by
      apply mono
      intro q mem
      rw [mul, Nat.mul_left_comm scale (weight q)]
      exact Nat.mul_le_mul_left _ (cap q mem)
    _ = _ := mul _ _ _

/-- Local conversion for (3). u,v count the two boundaries for one
    representative, z is its binomial sum, k bounds the omitted block.
    In each bank one can use either an incidence count or z alone. -/
theorem localBound {l r m u v z k : Nat} (hl : l ≤ m) (hr : r ≤ m) (hk : 1 ≤ k)
    (left : l ≤ z * u ∨ l ≤ k * z) (right : r ≤ z * v ∨ r ≤ k * z) :
    l*r ≤ k*m*((1+min u v)*z) := by
  have aux (x b : Nat) (h : x ≤ z * b ∨ x ≤ k * z) :
      x ≤ k * ((1+b)*z) := by
    rw [Nat.add_mul, Nat.one_mul, Nat.mul_add]
    rcases h with h | h
    · rw [Nat.mul_comm z b] at h
      have := Nat.mul_le_mul_right (b*z) hk
      rw [Nat.one_mul] at this
      omega
    · omega
  rcases Nat.le_total u v with h | h
  · rw [Nat.min_eq_left h, Nat.mul_right_comm k m]
    exact Nat.mul_le_mul (aux _ _ left) hr
  · rw [Nat.min_eq_right h, Nat.mul_right_comm k m, Nat.mul_comm l r]
    exact Nat.mul_le_mul (aux _ _ right) hl

end GuardCount

#print axioms GuardCount.level
#print axioms GuardCount.localBound
#print axioms GuardCount.weighted
