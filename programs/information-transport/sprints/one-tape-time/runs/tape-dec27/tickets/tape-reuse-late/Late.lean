import Std

/-! Counting shifts on common prefixes, followed by the physical offset count.
    A shift index is an enumeration of the selected continuations. -/

namespace LateShift

def total : Nat → (Nat → Nat) → Nat
  | 0, _ => 0
  | n+1, f => total n f + f n

theorem mono {n : Nat} {f g : Nat → Nat} (h : ∀ i, i < n → f i ≤ g i) :
    total n f ≤ total n g := by
  induction n with
  | zero => exact Nat.le_refl _
  | succ n ih =>
    exact Nat.add_le_add (ih fun i hi => h i (by omega)) (h n (by omega))

theorem term {i n : Nat} (h : i < n) (f : Nat → Nat) : f i ≤ total n f := by
  induction n with
  | zero => omega
  | succ n ih =>
    rw [total]
    by_cases e : i = n
    · subst i
      exact Nat.le_add_left _ _
    · exact Nat.le_trans (ih (by omega)) (Nat.le_add_right _ _)

theorem constant (n a : Nat) : total n (fun _ => a) = n*a := by
  induction n with
  | zero => simp [total]
  | succ n ih => rw [total, ih, Nat.succ_mul]

theorem plus (n : Nat) (f g : Nat → Nat) :
    total n (fun i => f i + g i) = total n f + total n g := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [total, ih]
    omega

theorem scale (n a : Nat) (f : Nat → Nat) :
    total n (fun i => a * f i) = a * total n f := by
  induction n with
  | zero => simp [total]
  | succ n ih => rw [total, ih, total, Nat.mul_add]

theorem swap (m n : Nat) (f : Nat → Nat → Nat) :
    total m (fun i => total n (f i)) = total n (fun j => total m (fun i => f i j)) := by
  induction m with
  | zero => simp [total, constant]
  | succ m ih => simp only [total, plus, ih]

/-- A partial enumeration without repetitions cannot increase a nonnegative sum. -/
theorem sample {k m : Nat} (a : Nat → Nat)
    (bound : ∀ s, s < k → a s < m)
    (inj : ∀ s, s < k → ∀ t, t < k → a s = a t → s = t)
    (f : Nat → Nat) : total k (fun s => f (a s)) ≤ total m f := by
  let weight := fun s j => if a s = j then f j else 0
  have once (j : Nat) (n : Nat) (hn : n ≤ k) :
      total n (fun s => weight s j) ≤ f j := by
    induction n with
    | zero => exact Nat.zero_le _
    | succ n ih =>
      rw [total]
      by_cases e : a n = j
      · have small : total n (fun s => weight s j) ≤ total n (fun _ => 0) := by
          apply mono
          intro s hs
          have ne : a s ≠ j := by
            intro h
            have := inj s (by omega) n hn (h.trans e.symm)
            omega
          simp [weight, ne]
        rw [constant, Nat.mul_zero] at small
        rw [show weight n j = f j from if_pos e]
        omega
      · rw [show weight n j = 0 from if_neg e, Nat.add_zero]
        exact ih (by omega)
  calc
    _ ≤ total k (fun s => total m (weight s)) := by
      apply mono
      intro s hs
      have h := term (bound s hs) (weight s)
      simpa [weight] using h
    _ = _ := swap k m weight
    _ ≤ _ := mono (fun j _ => once j k (by omega))

theorem cyclic_inj {m i a b : Nat} (hi : i < m) (ha : a < m) (hb : b < m)
    (eq : (i+a) % m = (i+b) % m) : a = b := by
  have wrap (x : Nat) (hx : x < m) :
      (i+x)%m = if i+x < m then i+x else i+x-m := by
    split
    · exact Nat.mod_eq_of_lt (by omega)
    · rw [Nat.mod_eq_sub_mod (by omega : i+x ≥ m), Nat.mod_eq_of_lt (by omega)]
  rw [wrap a ha, wrap b hb] at eq
  split at eq <;> split at eq <;> omega

variable {L : Type} [DecidableEq L]

def same (x y : L) : Nat := if x = y then 1 else 0

/-- A and D are the labels of x and y in a prefix, indexed by preparation
    and input position. The labels may vary with the data and the offset. -/
def intact (m : Nat) (A D : Nat → Nat → L) (pick shift : Nat → Nat) (s : Nat) :=
  total m (fun i => same (A (pick s) i) (D (pick s) ((i+shift s)%m)))

/-- Sum the intact pairs over k distinct shifts. Any one preparation permits
    at most h partners in y for an x position, independently of the selector. -/
theorem intact_sum {k m h B : Nat} (A D : Nat → Nat → L) (pick shift : Nat → Nat)
    (hp : ∀ s, s < k → pick s < B)
    (hs : ∀ s, s < k → shift s < m)
    (distinct : ∀ s, s < k → ∀ t, t < k → shift s = shift t → s = t)
    (cap : ∀ b, b < B → ∀ l, total m (fun j => same l (D b j)) ≤ h) :
    total k (intact m A D pick shift) ≤ m * (B*h) := by
  let pair := fun i s b => same (A b i) (D b ((i+shift s)%m))
  have one (i : Nat) (hi : i < m) (b : Nat) (hb : b < B) :
      total k (fun s => pair i s b) ≤ h := by
    have inj (s : Nat) (u : s < k) (t : Nat) (v : t < k)
        (e : (i+shift s)%m = (i+shift t)%m) : s = t :=
      distinct s u t v (cyclic_inj hi (hs s u) (hs t v) e)
    exact Nat.le_trans (sample (k := k) (m := m) (fun s => (i+shift s)%m)
      (fun _ _ => Nat.mod_lt _ (by omega)) inj (fun j => same (A b i) (D b j)))
      (cap b hb (A b i))
  have column (i : Nat) (hi : i < m) :
      total k (fun s => pair i s (pick s)) ≤ B*h := by
    calc
      _ ≤ total k (fun s => total B (pair i s)) :=
        mono fun s u => term (hp s u) (pair i s)
      _ = _ := swap k B (pair i)
      _ ≤ total B (fun _ => h) := mono (one i hi)
      _ = _ := constant B h
  change total k (fun s => total m (fun i => pair i s (pick s))) ≤ m * (B*h)
  rw [swap k m (fun s i => pair i s (pick s)), ← constant m (B*h)]
  exact mono column

theorem one_offset {m k h B c : Nat} (hm : 0 < m) (fit : 4*B*h ≤ k)
    (I C : Nat → Nat) (budget : total k I ≤ m*(B*h))
    (price : ∀ s, s < k → 2*I s ≤ m → c ≤ C s) :
    k*c ≤ 2 * total k C := by
  have both (s : Nat) (hs : s < k) :
      m*c ≤ (2*c)*I s + m*C s := by
    by_cases e : 2*I s ≤ m
    · exact Nat.le_trans (Nat.mul_le_mul_left m (price s hs e)) (Nat.le_add_left _ _)
    · apply Nat.le_trans _ (Nat.le_add_right _ _)
      calc
        _ ≤ 2*I s*c := Nat.mul_le_mul_right c (by omega)
        _ = _ := by ac_rfl
  have all := mono (n := k) (f := fun _ => m*c)
    (g := fun s => (2*c)*I s + m*C s) both
  rw [constant, plus, scale, scale] at all
  have savings : 2*((2*c) * total k I) ≤ k*(m*c) := by
    calc
      _ ≤ 2*((2*c) * (m*(B*h))) :=
        Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ budget)
      _ = (2*2)*B*h*(m*c) := by ac_rfl
      _ ≤ _ := Nat.mul_le_mul_right (m*c) fit
  apply Nat.le_of_mul_le_mul_left _ hm
  rw [show m*(k*c) = k*(m*c) by ac_rfl,
      show m*(2*total k C) = 2*(m*total k C) by ac_rfl]
  omega

/-- A trace lists one offset per unit work-head move, the residue of
    the boundary crossed. Missing residues can only reduce the count. -/
def hits (u : Nat) : List Nat → Nat
  | [] => 0
  | v :: vs => same u v + hits u vs

theorem charge_once (w : Nat) (move : List Nat) :
    total w (fun u => hits u move) ≤ move.length := by
  have single (v : Nat) (n : Nat) : total n (fun u => same u v) ≤ 1 := by
    induction n with
    | zero => exact Nat.zero_le _
    | succ n ih =>
      rw [total]
      by_cases e : n = v
      · have tiny : total n (fun u => same u v) ≤ total n (fun _ => 0) := by
          apply mono
          intro i hi
          simp [same, show i ≠ v by omega]
        rw [constant, Nat.mul_zero] at tiny
        rw [show same n v = 1 from if_pos e]
        omega
      · rw [show same n v = 0 from if_neg e, Nat.add_zero]
        exact ih
  induction move with
  | nil => simp [hits, constant]
  | cons v vs ih =>
    simp only [hits, plus, List.length_cons]
    have := single v w
    omega

/-- Use the same paths for every offset. Preparation labels depend on u
    and the selected preparation, never directly on the future shift. -/
theorem aggregate {m k w h B c : Nat} (hm : 0 < m) (fit : 4*B*h ≤ k)
    (A D : Nat → Nat → Nat → L) (pick shift : Nat → Nat)
    (hp : ∀ s, s < k → pick s < B)
    (hs : ∀ s, s < k → shift s < m)
    (distinct : ∀ s, s < k → ∀ t, t < k → shift s = shift t → s = t)
    (cap : ∀ u, u < w → ∀ b, b < B → ∀ l, total m (fun j => same l (D u b j)) ≤ h)
    (move : Nat → List Nat) (cost : Nat → Nat)
    (shorter : ∀ s, s < k → (move s).length ≤ cost s)
    (price : ∀ u, u < w → ∀ s, s < k →
      2*intact m (A u) (D u) pick shift s ≤ m → c ≤ hits u (move s)) :
    w * (k*c) ≤ 2 * total k cost := by
  have row (u : Nat) (hu : u < w) :
      k*c ≤ 2 * total k (fun s => hits u (move s)) :=
    one_offset hm fit _ _ (intact_sum (A u) (D u) pick shift hp hs distinct
      (cap u hu)) (price u hu)
  calc
    _ = total w (fun _ => k*c) := (constant w _).symm
    _ ≤ total w (fun u => 2 * total k (fun s => hits u (move s))) := mono row
    _ = 2 * total k (fun s => total w (fun u => hits u (move s))) := by
      rw [scale, swap w k (fun u s => hits u (move s))]
    _ ≤ _ := Nat.mul_le_mul_left 2 (mono fun s p =>
      Nat.le_trans (charge_once _ _) (shorter s p))

theorem one_run {k w c : Nat} (hk : 0 < k) (cost : Nat → Nat)
    (all : w * (k*c) ≤ 2 * total k cost) :
    ∃ s, s < k ∧ w*c ≤ 2 * cost s := by
  by_cases h : ∃ s, s < k ∧ w*c ≤ 2 * cost s
  · exact h
  exfalso
  have bound : total k (fun s => 2 * cost s + 1) ≤ total k (fun _ => w*c) := by
    apply mono
    intro s hs
    have : ¬w*c ≤ 2*cost s := fun e => h ⟨s,hs,e⟩
    omega
  rw [plus, scale, constant, constant, Nat.mul_one,
      show k*(w*c) = w*(k*c) by ac_rfl] at bound
  omega

#print axioms intact_sum
#print axioms charge_once
#print axioms aggregate
#print axioms one_run

end LateShift
